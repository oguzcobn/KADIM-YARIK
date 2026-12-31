# Kadim Yarık

Ana kaynak `public/kadim-yarik.html`. BABA v4 geçmişi a285f4d0f4d1804bb6855bed3428f38eaa61994e commitinde saklanır. Güncel savaş ve animasyon kodu ana sürümden gelir.

`npm run build:baba` komutu BABA için oyun, video ve test SDK dosyalarını dist-baba/games altında oluşturur. Yalnız kadim-yarik klasörünü yayınla. BABA ortak SDK dosyasını değiştirme. Yayın otomatik değildir.

## Durum (2026-12-29)

Kaynak, BABA'daki yayınla (oguzcobn/baba. 09ded76) eşitlendi: V7 kahraman seçim ekranı ve Karşılaştır sekmesi, yenilenen 8 tanıtım videosu, 20. kahraman HUMAN.

HUMAN kodu: `RIGS.human`, `humanTick`, `humanSkill`, `huSezgi`, `hu*` efektleri, `assets/char-videos/human.mp4`.

Yayından önce BABA'daki `games/kadim-yarik` ile karşılaştırın; orada bu depoda olmayan bir değişiklik varsa önce buraya taşıyın.

## 29 Aralık 2026 durumu
- 23 kahraman. Yeni: CARMINA, BARUT, BÖRÜ. Net görseller `assets/hd/<id>.webp` (dosyadan açınca yalnız gömülü olanlar).
- Hareket ve güçleri baştan yazılanlar: Yeniçeri, Wallace, Kedi Kral (tümü); Valkyrie Q/R, İblis Lordu kombo/Q/R, Buz Rahibesi Q ve R pozu, Kronomaj R pozu, Tulga'nın üç dönüşüm pozu.
- İlk altı kahramanın pasifi: Göğün Kızı, Köz, Buz Kabuğu, Sırttan Vuruş, Taş Kabuk, Geri Sarma (`ikTick`, `ikVurus`, `ikHasar`, `ikSkill`).
- 1080p video: carmina, human, yeniceri, valkyrie, chronowarlock. Diğer 18 video 720p.
- BABA.'da yayın yalnız açık onayla.

## Canlı Sahne (bölüm sanatı)
- `SD` modülü: boyanmış zeminler (orman/buz/evren), resmin içinde canlanan tablolar (`c_castle`, `c_forest`, `c_glacier`, `c_multiverse`), tepki veren bitki/kristal/fener, dev yaratıklar.
- Her hikâye bölümünde 3 anıt (`SD.AN`): vurunca uyanır; üçü uyanınca bölüm değişir, tam can ve 15 sn güç verir.
- Dokular kodla üretildi, dosyaya gömülü.
- Boss zorluğu: ana boss canı ×4, mini ×2,2; vuruş tavanı ve patlama direnci (`bossDiren`), sersemletme direnci (`bossTik`), faz geçişinde hasar almaz, faz 2-3te art arda saldırı; ters çalışan `bossTempo` düzeltildi.

## v706 — dört yeni kahraman (29.12.2026)
- SİDRA KORS (pergel, çentik), YANKI (rezonans, ritim), GPT (körük, basınç), CLAUDE (kantar, borç). İki Yankı paketi tek karakterde birleşti.
- Kaynak: ky/{sidra,yanki,gpt,claude,ortak}.js, ky/yeni_*.js, ky7/yk (parça kesiciler), ky7/vid (video üretimi).
- Videolar kapak resimlerinden/önizleme sahnesinden üretildi; gerçek fragman gelirse assets/char-videos içinde değiştir.
- Kale ay ışığı yıkaması %26 -> %11 (bütün figürler netleşti), konuşma balonu başın üstüne alındı.

## v707 (canlıda) — mobil sol çubuk hareketleri
- Yukarı it zıpla (kısa=alçak, tut=yüksek), merkeze dönmeden tekrar it çift zıpla; aşağı eğil / havada hızlı in; iki kez aşağı ya da 0,5 sn tut: platformdan in; yana iki kez atıl. Kod: Dokun.jest / adim.
- Zıplama düğmesi varsayılan gizli; Duraklat menüsünden açılır (localStorage kadim_zip_dugme). Test: ky7/cb3.py (sabit saatli), cb4.py (düzen).

## v708 (canlıda) — ALAZ (28. kahraman)
- Uçan ateş kahramanı. Kaynak: ky/alaz*.js|txt, beden ky7/yk/alaz.py (Gemini görselleri gelince parçalar buradan değişir), video ky7/vid/alaz_*.py.
- kyAlev: gürültüyle üretilen döngülü alev kareleri (dil/top, turuncu/beyaz). Uçuş: p.alUc, ısı p.alIsi, klip ucus/glide.
- Beden, 4 yüz ifadesi, portre ve video kullanıcının Gemini görsellerinden (29.12.2026); kesici ky7/yk/alaz.py, eski çizilmiş beden alaz_eski.py.

## v709 (canlıda) — ALAZ ateş topu onarımı
- v708'de ALAZ'ın dokunuşluk K ateş topu doğduğu karede siliniyordu (mermide `grav` tanımsız → y = NaN). `grav: 0` verildi. Yeni mermi eklerken `grav` mutlaka yazılmalı.

## v710 (canlıda) — ZEMHERİ (29. kahraman)
- Buz postacısı: patenle kayar, hız biriktirir. Beden Gemini görsellerinden hazirlik/zemheri_kesici.py ile kesildi.
- Kaynakları: hazirlik/ klasörü (yama betiği dahil).

## v711 (v712 ile canlıda) — KAPTAN POYRAZ (30. kahraman) + yıldızsız videolar
- Gök korsanı: şimşekli pala, çakmaklı tabanca (K / basılı Dolu Namlu), YÜK 0-5, Q kanca, F çember, R hayalet gemi. Kaynaklar hazirlik/poyraz*.
- 23 karakter videosu ve kapak karesinden Gemini'nin küçük yıldızı kaldırıldı (hazirlik/yildiz_sil.py, ters saydamlık).

## v712 (canlıda) — TULPAR (31. kahraman)
- Kanatlı alp: buz kılıcı, iki eklemli mekanik kanat (3 zıplama + süzülme), K yılan rünü / basılı rün tuzağı, Q bozkır kurdu, F kanat fırtınası, R üç ata. Üç Emanet nişanları. Kurt ve at ruhları videosundan maskelendi (hazirlik/tulpar_kesici.py).

- 2026-12-30: 32. kahraman EVREN (kod kimligi: ebren), billur ejder. Kaynaklar hazirlik/ebren*. v714 ile yayinda.

- 2026-12-30: 33. kahraman MUVAKKİT (kod kimligi: vakit), zaman bükücü. v714 ile EVREN ve yeni SİDRA/YANKI videolariyla birlikte yayinlandi.

- 2026-12-30: 34. kahraman SAMYELİ (col gezgini) ve yeni CLAUDE/GPT videolari kaynakta. Site: v715.
- 2026-12-30: ZİGANA (35. kahraman, orman kaplanı): Sürmene palası, Hamsi Akını / Kükreme, Kaplan Sıçrayışı, Zigana Sisi, Karadeniz Dalgası, Kan İzi. Omuzluktaki kulüp arması oyun modelinde ve kapakta kaldırıldı (hamsi nişanı); videoda duruyor. Site: v715.
- 2026-12-30: 36. kahraman STUDIO-01 (koruma robotu, plazma tufegi) kaynakta. Site: v716.
- 2026-12-30: Secim ekranindaki 36 mini gorsel tek stile gecti (hazirlik/mini_gorsel.py). Yeni kahraman eklenince bu betige bir satir ekle. Site: v717.
- 2026-12-30: Yeni vektor logo (public/assets/logo, hazirlik/logo.py) ana menude; yeni BABA kapagi (hazirlik/kapak.py). Site: v718.
- 2026-12-30: Acilis animasyonu (hazirlik/acilis.js, katmanlar: katman.py). Oturumda bir kez oynar, menudeki logoya tiklayinca tekrar. Site: v719. BABA'da js/oyunlar.js degisirse js/loader.js icindeki ?v= de artirilmali.
- 2026-12-30: 10 yeni dusman tasarlandi (hazirlik/dusman10/veri.py: hikaye, ozellik, promptlar). Gorseller kullanicidan bekleniyor: her dusman icin 3 gorsel (tam boy, govde+silah 4x2, kol-bacak tek sira).
- v720: ANKA (37. kahraman) — ateş kuşu motoru kyAnka, alev kurdelesi, anka inişi/köz ağı, yeniden doğuş, küllerinden dirilme (60 sn).
- (yayında değil) Yeni düşman motoru YD: ZANGOÇ, VİTRAY, KUKLACI (Gotik Kale), ARICI, SÜLÜK HEKİMİ (Zehirli Orman). Yeni düşman eklemek: yeni_dusman_kes.py'ye kesim, yeni_dusman.js'te T/IS/TB/POZ/ai/liste.
- (yayında değil) 10 yeni düşmanın tamamı YD motorunda: + Heykeltıraş, Zıpkıncı (Buzul), Kâtip, Mıknatıs, Hokkabaz (Çoklu Evren).
- 5 yeni boss tasarımı ve görsel promptları: hazirlik/boss5 (URAZGAN, DERİN ECE, KERVANYUTAN, AKBOYNUZ, TERAZİ). Kullanıcıdan görsel bekleniyor.

## 31 Aralık 2026
Kaynak artık `kaynak/` klasöründe ve depo kendi başına derlenir (`python3 kaynak/derle.py`). Yeni kahraman/boss için `kaynak/YONERGE.md`.
