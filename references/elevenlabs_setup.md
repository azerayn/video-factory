# İsteğe bağlı ElevenLabs bağlantısı

[Python adaptörü](../tools/elevenlabs.py) standart kütüphaneyle çalışır. Hesabındaki
mevcut sesi kullanır. Senaryo metni hizmete gönderilir ve üretim kredi kullanabilir.

`ELEVENLABS_API_KEY` değişkenini yerel kabuk oturumunda tanımla. Anahtarı çalışma
dosyasına veya ZIP’e yazma. Bağlantıyı ve erişilebilir sesleri kontrol et.

```sh
python3 tools/elevenlabs.py check
```

Seçtiğin ses kimliğini `ELEVENLABS_VOICE_ID` olarak tanımla veya `--voice-id`
ile ver. Senaryoda her seslendirilecek bölümü `##` başlığıyla aç. Bu başlıkların
altına yalnız seslendirilecek cümleleri yaz. Aşağıdaki örnekte `kisa-tanitim`
yerine kendi video klasörünü kullan.

```sh
python3 tools/elevenlabs.py preview --script videos/kisa-tanitim/01_voice/script.md
python3 tools/elevenlabs.py generate --script videos/kisa-tanitim/01_voice/script.md
```

`preview` ilk bölümü, `generate` tüm bölümleri işler. Tam üretim
`01_voice/narration.mp3` ve `02_transcript/narration_*` dosyalarını yazar.
Son kaydı dinleyip zamanları doğruladıktan sonra `narration_words.json` ve
`narration_transcript.md` dosyalarını sonraki aşama için sırasıyla
`words.json` ve `transcript.md` olarak kopyala.
