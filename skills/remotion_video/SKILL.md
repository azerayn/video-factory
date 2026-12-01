---
name: remotion-video
description: Zamanlı storyboard ve son ses kaydıyla Remotion sahnesi kurar, önizleme ve MP4 üretir.
---

# Remotion ile video üretimi

1. `03_storyboard/cues.md`, `02_transcript/words.json` ve son ses kaydını oku.
   Çözünürlük, FPS ve görsel dili brief’ten al. Motoru ve kurulumunu doğrula.
2. Projeyi `04_scene/remotion/` altında kur. Ses süresini ölç. Kompozisyon
   süresini saniye × FPS değerini yukarı yuvarlayarak belirle. Cues aralıklarını
   tek bir zaman çizelgesinde kareye çevir ve komşu sahnelerin sınırlarını eşleştir.
3. Ses ve altyazıyı aynı zaman çizelgesine bağla. Animasyonları kare numarasına
   göre hesapla. Projeye özgü görsel kararları ortak tema dosyasında tut.
4. Sahne geçişlerinden ve altyazı yoğun bölümlerden kareler al. Ardından kısa
   sesli bir önizleme ile kadrajı, okunabilirliği ve senkronu kontrol et.
5. MP4’ü `05_render/` altında üret. SRT ve QA notunu aynı klasöre koy.
   Render’ın süresini, başlangıcını, geçişlerini ve sonunu kaynak sesle karşılaştır.

Remotion kurulumu ve API ayrıntıları için kullandığın sürümün belgelerine bak.
