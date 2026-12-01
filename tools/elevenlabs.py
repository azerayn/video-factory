#!/usr/bin/env python3
"""ElevenLabs TTS adapter. No SDK, key persistence, upload or voice cloning."""
import argparse
import base64
import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = 'https://api.elevenlabs.io'


def request(path, key, payload=None):
    body = None if payload is None else json.dumps(payload).encode('utf-8')
    req = Request(BASE + path, data=body, headers={
        'xi-api-key': key, 'Content-Type': 'application/json',
        'Accept': 'application/json'}, method='GET' if body is None else 'POST')
    try:
        with urlopen(req, timeout=60) as response:
            return json.load(response)
    except HTTPError as exc:
        # Never print request headers, the API key, or raw response bodies.
        raise RuntimeError('ElevenLabs HTTP %s. Anahtar izinlerini ve hesabın kredi durumunu kontrol edin.' % exc.code)
    except URLError:
        raise RuntimeError('ElevenLabs ağına erişilemedi. Bağlantı ve DNS kontrol edilmeli.')


def sections_from_markdown(text):
    # Only narration after level-two section headings; no metadata or file links.
    sections = re.findall(r'^## [^\n]+\n([\s\S]*?)(?=^## |\Z)', text, re.M)
    if not sections:
        raise ValueError('Senaryoda seslendirilecek bölüm bulunamadı.')
    return [' '.join(s.split()) for s in sections if s.strip()]


def aligned_words(alignment):
    chars = alignment['characters']
    starts = alignment['character_start_times_seconds']
    ends = alignment['character_end_times_seconds']
    if not chars or not (len(chars) == len(starts) == len(ends)):
        raise ValueError('Eksik veya uyumsuz karakter zamanları.')
    if any(s < 0 or e < s for s, e in zip(starts, ends)):
        raise ValueError('Geçersiz karakter zamanları.')
    if any(starts[i] < starts[i-1] for i in range(1, len(starts))):
        raise ValueError('Karakter zamanları sırayla ilerlemiyor.')
    words, current = [], []
    def flush():
        if current:
            words.append({'word': ''.join(c for c, _, _ in current),
                          'start': current[0][1], 'end': current[-1][2]})
            current.clear()
    for char, start, end in zip(chars, starts, ends):
        if char.isspace():
            flush()
        else:
            current.append((char, start, end))
    flush()
    return words


def main():
    parser = argparse.ArgumentParser(description='Video metnini ElevenLabs ile seslendir.')
    parser.add_argument('command', choices=['check', 'preview', 'generate'])
    parser.add_argument('--voice-id', default=os.environ.get('ELEVENLABS_VOICE_ID'))
    parser.add_argument('--script', type=Path, help="videos/<video>/01_voice/script.md yolu")
    parser.add_argument('--model', default='eleven_multilingual_v2')
    args = parser.parse_args()
    if args.command != 'check' and args.script is None:
        parser.error('preview ve generate için --script gerekli.')
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key:
        parser.exit(2, 'Eksik: ELEVENLABS_API_KEY yerel ortam değişkeni. Anahtarı proje dosyasına yazmayın.\n')
    if args.command == 'check':
        data = request('/v2/voices?page_size=100', key)
        voices = data.get('voices', [])
        print('ElevenLabs bağlantısı doğrulandı. Erişilebilir sesler:')
        for voice in voices:
            print('%s | %s | %s' % (voice['voice_id'], voice.get('name', ''), voice.get('category', '')))
        if data.get('has_more'):
            print('İlk 100 ses gösterildi; diğer sesler ElevenLabs hesabında görülebilir.')
        return
    if not args.voice_id or not re.fullmatch(r'[A-Za-z0-9_-]+', args.voice_id):
        parser.exit(2, 'Eksik/geçersiz: ELEVENLABS_VOICE_ID veya --voice-id. Hesabınızdaki kullanacağınız sesi seçin.\n')
    script = args.script.resolve()
    if script.parent.name != '01_voice':
        parser.exit(2, 'Senaryo videos/<video>/01_voice/ altında olmalı.\n')
    parts = sections_from_markdown(script.read_text(encoding='utf-8'))
    text = parts[0] if args.command == 'preview' else '\n\n'.join(parts)
    prefix = 'preview' if args.command == 'preview' else 'narration'
    audio_path = script.parent/(prefix+'.mp3')
    transcript_dir = script.parent.parent/'02_transcript'
    targets = [audio_path, transcript_dir/(prefix+'_alignment.json'),
               transcript_dir/(prefix+'_words.json'), transcript_dir/(prefix+'_transcript.md')]
    if any(p.exists() for p in targets):
        parser.exit(2, 'Bu çıktılardan biri zaten var. Üzerine yazılmadı; yeniden üretimden önce mevcut kaydı kontrol edin.\n')
    print('%s: %s karakter ElevenLabs’a gönderiliyor. Mevcut hesap kredisi kullanılır.' % (args.command, len(text)))
    data = request('/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_128' % args.voice_id, key, {
        'text': text, 'model_id': args.model,
        'voice_settings': {'stability': 0.65, 'similarity_boost': 0.8,
                           'style': 0.1, 'use_speaker_boost': True}})
    alignment = data.get('normalized_alignment') or data.get('alignment')
    if not alignment:
        raise ValueError('Ses yanıtında zaman bilgisi yok. Çıktı tamamlandı sayılmadı.')
    words = aligned_words(alignment)
    if not words:
        raise ValueError('Ses yanıtında zamanlanmış kelime yok.')
    audio = base64.b64decode(data['audio_base64'], validate=True)
    if len(audio) < 100:
        raise ValueError('Ses yanıtı boş veya geçersiz.')
    transcript_dir.mkdir(parents=True, exist_ok=True)
    audio_path.write_bytes(audio)
    metadata = {'provider': 'ElevenLabs', 'voice_id': args.voice_id,
                'model_id': args.model, 'alignment': alignment}
    targets[1].write_text(json.dumps(metadata, ensure_ascii=False, indent=2))
    targets[2].write_text(json.dumps(words, ensure_ascii=False, indent=2))
    targets[3].write_text('# Gerçek TTS çıktısının metni\n\n'+''.join(alignment['characters'])+'\n')
    print('MP3: %s\nZamanlanan son kelime: %.2f saniye' % (audio_path, words[-1]['end']))
    print('Kayıt teknik olarak üretildi; telaffuz ve anlam için tamamı dinlenmeli.')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, ValueError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
