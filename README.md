# Video Factory

Ses kaydını temel alan video üretim çalışma alanı. Akış **brief → ses → kelime
zamanları → storyboard → sahne → MP4**. Görüntü ve altyazı son kaydın zamanına oturur.

1. Repoyu klonla ve `video-factory/` klasörünü çalışma alanı olarak aç.
2. `videos/_template/` klasörünü `videos/<video-adı>/` adıyla kopyala. Brief’e
   hedef kitleyi, amacı ve ana mesajı yaz. Kaynakları video klasöründe adresle.
3. [Aşama haritasını](CONTEXT.md) izle. Bir agent ile çalışıyorsan video klasörünü
   ve başlamak istediğin aşamayı söyle. Örnek: “`videos/kisa-tanitim/brief.md`
   üzerinden anlatı akışını ve kayıt metnini hazırla.”
4. Sahneye geçerken görsel dilini, erişilebilir varlıklarını ve render motorunu
   brief’te belirt. Motor seçimini sahne ve çıktı gereksinimlerine göre yap.

Repodaki [skill’ler](skills/README.md) doğrudan kendi dosyalarından okunabilir.
Kendi kaydını kullanabilir veya [ElevenLabs adaptörünü](references/elevenlabs_setup.md)
bağlayabilirsin. Kendi kayıtların için kelime zamanı çıkarabilen bir transkripsiyon
aracı, sahne ve MP4 için seçtiğin motor gerekir.
