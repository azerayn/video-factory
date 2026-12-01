# Zamanlı kelimeler

**Girdi:** Son haliyle ses kaydı; tekrar oluşturulan kayıt eski zamanları geçersiz kılar.

**Çıktı:** videos/<video>/02_transcript/ altında transcript.md ve words.json (start/end/word).

**Kontrol:** Kelime yazımı ve zaman eşleşmesi. Transcription aracını önce yerelde doğrula; kurulu varsayma.

Çıktıları video klasörüne yaz ve sonraki aşamaya devret.

`words.json`, kronolojik sırada nesnelerden oluşan bir JSON dizisidir.
`start` ve `end`, kaydın başından itibaren saniye cinsindendir.

```json
[
  {"word": "Merhaba", "start": 0.14, "end": 0.61},
  {"word": "dünya.", "start": 0.65, "end": 1.04}
]
```

Kendi kaydında kelime zamanlarını destekleyen bir araç kullan (ör. yerel
Whisper). Otomatik çıktıyı son kayıtla karşılaştır. Özellikle özel adları,
sayıları ve kısaltmaları kontrol et. ElevenLabs zamanları varsa son sesle
eşleştiğini doğrulayıp onları kullanabilirsin.
