# MROS SMS — iOS 27 uslubidagi SMS ilova (Android)

Kotlin + Jetpack Compose. Haqiqiy Liquid Glass (Android 13+, AGSL shader):
- shaffof ("clear") shisha — o'rtasi tiniq linza, orqadagi kontent aniq ko'rinadi
- faqat chetdagi tor zonada gumbaz shaklidagi linza: orqa fon sinib, kattalashib ko'rinadi
- rang ajralishi (chromatic aberration) — chetda R/G/B biroz siljiydi
- yorug'lik nuri (specular): yuqori-chap chetda yorqin chiziq, pastki-o'ngda kuchsiz aks
- "suyuq" tugmalar: bosganda kattalashadi, barmoq tomonga egiladi, barmoq ostida yorishadi,
  qo'yib yuborganda bitta yumshoq "suv" harakati bilan qaytadi
- Android 12 da: xiralik + yarim shaffof rang; undan pastda oddiy shaffof fon

## Versiya 17.0.4
Samsung'da orolcha hali ham yashirin turardi ("Holat: Yashirin"):
- **Sabab:** Android 16 (One UI 8) da ilova Samsung'ni ham "kamera yonida tizim orolchasi bor" deb hisoblardi va musiqa,
  VPN taymeri, Live bildirishnoma yoki ovoz paytida orolchani yashirib qo'yardi. Samsung va Pixel'da bular status bar
  chap tomonida chiqadi — endi ular uchun orolcha yashirinmaydi.
- **Yangi kalit "Tizim orolchasiga joy berish":** Xiaomi, Oppo, Vivo, Honor, Huawei'da odatda yoqiq, Samsung, Pixel va
  boshqalarda o'chiq. O'chiq bo'lsa orolcha faqat panel tortilganda va telefon yotiq turganda yashirinadi.
- **Bildirishnoma banneri** faqat yangi bildirishnoma kelganda orolchani qisqa yashiradi (tez-tez yangilanadigan
  bildirishnomalar uni doim yashirib qo'ymaydi).
- **"Holat"** qatori ostida yashirinish sababi to'liq yoziladi.

## Versiya 17.0.3
Doimiy orolcha hamma telefonlarda (Samsung, Pixel, Oppo, Vivo, Honor, Tecno...):
- **Samsung'da chiqmasligi tuzatildi:** One UI panel yopiq paytda ham ekranda turadigan to'liq ekranli tizim qatlamini
  "panel ochiq" deb o'ylab, orolchani doim yashirib qo'yardi. Endi faqat haqiqatan ochilgan (faol) panel hisoblanadi.
- **Tizim orolchasi yo'q telefonlar** (Samsung, Pixel va b.): musiqa, taymer yoki VPN bildirishnomasi paytida orolcha
  yashirinmaydi — u faqat o'z tizim orolchasi bor telefonlarda (Xiaomi, Oppo, Vivo, Honor, Android 16+) joy bo'shatadi.
- **Oyna chizilmasa** — soddaroq oyna bilan 5 martagacha qayta urinadi.
- **Sozlamalar → Doimiy orolcha:** jonli "Holat" qatori (ekranda / yashirin va sababi / xizmat ishlamayapti), yoqishda
  qadamma-qadam yo'riqnoma, Android 13+ "Cheklangan sozlamalar" tugmasi va har bir brendning fonda ishlash sozlamasi
  (Samsung — "Uxlamaydigan ilovalar", Xiaomi — avtomatik ishga tushirish, Oppo/Vivo/Huawei/Tecno...).

## Versiya 8.6.2
Tuzatishlar:
- **Shisha qorayishi:** oyna kattalashib/sirpanib chiqqanda yoki kontakt oynasi aylantirilganda shisha eski joydagi
  fonni ko'rsatib qolardi (fon chegarasidan tashqarisi qora bo'lib chiqardi — o'chirish oynasi, "Bloklash" kartasi).
  Endi shisha o'z joyini kuzatadi va fonni qayta oladi; chegaradan tashqarisi sahifa rangida.
- **Bosib turish oynasi:** menyu doim to'liq ko'rinadi (pastdan kesilmaydi), suhbat kartasi qolgan joyga sig'adi,
  oxirgi xabarlar pastda turadi; menyu kengroq, "Ovozsiz qilish" qisqa yozuvi.

## Versiya 8.6.1
iOS 26 skrinshotlari bilan bir xil qilindi:
- **Yonga surish:** o'ngga — bitta ko'k tugma (o'qilgan/o'qilmagan), chapga — binafsha (ovozsiz) va qizil (o'chirish).
  Surilgan qator yumaloq kulrang kartaga aylanadi, balandligi o'zgarmaydi; oxirigacha surish amalni bajaradi.
- **O'chirish oynasi:** chapga tekislangan matn va kulrang kapsula ichida qizil "O'chirish", tugma yonida chiqadi.
- **Ro'yxat paneli:** tepada "Tahrirlash" kapsulasi (tanlash / sozlamalar / o'chirilganlar; bosib turish — yashirin
  suhbatlar), o'rtada sarlavha, o'ngda filtr (yoqilganda to'liq ko'k). Pastda doimiy "Qidirish" kapsulasi va ✎
  (qidiruvda — ✕). Tanlash rejimi: tanlangan qator chetdan-chetgacha kulrang, pastda "O'qilgan/O'qilmagan" va 🗑.
- **Bo'sh holatlar:** har bir filtrda kulrang pufak + "Xabarlar yo'q" + izoh. Yaqinda o'chirilganlar — oq fon,
  pastda "Hammasini tiklash" va 🗑.
- **Bosib turish:** suhbatning qisqa ko'rinishi (foni bilan) va ostida menyu.
- **Qidiruv:** xabarlar haqiqiy pufak ko'rinishida, "Xabarlar"/"Rasmlar" sarlavhalari "Hammasi" bilan, rasmda avatar.
- **Chat:** tahrirlash o'z joyida (xiralik, ✕ | matn | ✓); rasmlar paneli yozish maydoni ostida, tartib raqamlari
  bilan; "+" menyusi katta qatorlar bilan (Chizma — oq doira); rasm ko'rish qora fonda, "Rasm ⌄" kartasi,
  pastda kattalashtirish + javob kapsulasi va ulashish.

## Versiya 8.6.0
iOS 26 Xabarlar ilovasidagi funksiyalar:
- **Rasm yuborish (MMS):** "+" menyusi (Kamera, Rasmlar, Chizma, Joylashuv, Tezkor javoblar, Keyinroq yuborish — rangli
  dumaloq ikonkalar). Rasmlar paneli (so'nggi rasmlar katakchada, birinchi katak — kamera, "Hammasi" — tizim galereyasi).
  Tanlangan rasmlar yozish maydoni ichida, har birida ✕; matn joyida "Izoh qo'shing yoki yuboring". Rasm operator
  chegarasiga (odatda 300 KB) siqiladi, m-send-req PDU qo'lda yig'iladi va `SmsManager.sendMultimediaMessage` bilan
  yuboriladi; asosiy SMS ilova bo'lsa `content://mms` ga yoziladi (Yuborilmoqda → Yuborildi/Xato, qayta yuborish).
- **MMS qabul qilish:** WAP push → m-notification-ind → `downloadMultimediaMessage` → m-retrieve-conf ochiladi va
  Kiruvchilarga yoziladi, bildirishnoma "📷 Rasm". Mobil internet yoqilgan bo'lishi kerak.
- **Chizma:** oq qog'oz, qalam / ingichka qalam / marker (80% shaffof) / o'chirg'ich, orqaga-oldinga, rang tanlash
  (Katakcha, Spektr, Slayderlar + shaffoflik, saqlangan ranglar). ✓ — rasm bo'lib maydonga qo'shiladi.
- **Rasm ko'rish oynasi:** to'liq ekran, chimchilab / ikki marta bosib kattalashtirish, pastga tortib yopish, yonga surib
  keyingi rasm. "Rasm ⌄" menyusi: "Rasm · JPEG · 33 KB", Rasmlar'ga saqlash, Ulashish, Chop etish.
- **Joylashuv yuborish:** ruxsat so'raladi; joylashuv o'chiq bo'lsa — "Sozlamalar / Bekor qilish" oynasi. Matnga Google
  Maps havolasi qo'shiladi.
- **Effekt bilan yuborish:** yuborish tugmasini bosib turing → Pufak (Zarb, Baland, Yumshoq, Ko'rinmas siyoh) yoki Ekran
  (konfetti, sharlar, yuraklar, mushaklar, qor). Ko'rinmas siyoh — bosilguncha matn zarrachalar ostida. Effektlar faqat shu
  telefonda ko'rinadi (SMS'da bunday maydon yo'q).
- **Javob berish:** xabarni bosib turing → "Javob berish". Javob pufagi ustida iqtibos, asosiy xabar ostida "N ta javob ›" —
  bosilsa zanjir oynasi (orqa fon xira, pastda javob yozish).
- **Tahrirlash:** "Yuborilmoqda…" kapsulasida "Tahrirlash" — matn maydonga qaytadi, ✕ — asl holicha, ✓ — tahrirlangani ketadi.
- **Ovoz bilan yozish:** maydon bo'sh bo'lsa o'ngda to'lqin tugmasi (tizim nutqni aniqlash oynasi).
- **Kontakt oynasi:** "Ma'lumot | Fonlar" — fonlar shu oynaning o'zida (umumiy, fonsiz, rasm, gradientlar, ranglar).
- **Ro'yxat:** filtr menyusida Xabarlarni tanlash, Xabarlar, Ma'lum/Noma'lum, Tranzaksiyalar, Reklama, Spam (qo'lda belgilash
  + kalit so'zlar), Yaqinda o'chirilganlar, O'qilmaganlar. Tanlash rejimi: doirachalar, ko'k ✓, pastda "Hammasini o'qish" va
  savat. O'chirish — tugma yonida kichik shisha tasdiq oynasi. iOS kabi bo'sh holatlar.
- **Qidiruv:** mos suhbatlardagi rasmlar ("Rasmlar — Hammasi"), topilgan so'z sariq bilan belgilanadi.
- Yangi ruxsatlar: rasmlar (`READ_MEDIA_IMAGES` / `READ_MEDIA_VISUAL_USER_SELECTED`, eski Android'da xotira) va joylashuv.
  Kamera ruxsati kerak emas (tizim kamera ilovasi ishlatiladi).

## Versiya 8.5.2
- **Qulf ochilish usuli aniqroq:** endi qulf ekranda ekranga necha marta tegilgani sanaladi (1x1 piksellik oyna
  `FLAG_WATCH_OUTSIDE_TOUCH` bilan "tashqaridagi tegish" xabarini oladi — joyi va nima bosilgani noma'lum, faqat soni):
  - **kod** — PIN oynasi ketma-ket 2 marta ko'ringan va undan keyin kamida 3 ta tegish (naqshda — 1 ta);
    shaffof yashirin turgan PIN tugmalari endi adashtirmaydi (faqat bosiladigan raqam tugmalari hisoblanadi);
  - **barmoq izi** — qulf ekrani umuman ko'rinmay ochildi (o'chiq ekrandan), yoki ochilishdan ≤1.5 s oldin tegish bo'ldi
    (ekrandagi skaner); tugmadagi skaner — ekran yonishi bilan (<0.5 s) ochildi;
  - **yuz** — tegishsiz ochildi (ekrandagi skaner bor ekani avval ko'rilgan bo'lsa), PIN oynasini ochgan surishdan keyin
    tegishsiz ochildi, yoki qulf ekran turganda qurilma tegishsiz ochiq bo'lib qoldi (endi 3 marta tekshiriladi —
    barmoq izining qulf ekrani yopilish animatsiyasi yuz deb o'qilmasin).
  - Avvalgi taxmin bilan yozilgan "yuz ishlatilgan" belgisi tashlandi (o'z-o'zini kuchaytirib adashtirardi) — endi faqat
    aniq dalil bilan eslab qolinadi.

## Versiya 8.5.1
- **Orolcha yonib-o'chishi tuzatildi:** status bar bo'yicha tizim orolchasini aniqlash endi ehtiyotkor — element ketma-ket
  2 marta topilsa yashiradi, ~0.6 s yo'q bo'lsa qaytadi; kameradan ancha keng bo'lishi kerak. Bir xil element 30 s dan ko'p
  tursa yoki daqiqasiga 4 marta yashirsa — status barning oddiy qismi deb hisoblanib, bundan buyon e'tiborga olinmaydi
  (eslab qolinadi). Hotspot bildirishnomasi faqat birinchi chiqqanda, hotspot esa faqat yoqilish/o'chishda yashiradi
  (ulangan qurilmalar soni yangilanganda emas). Sozlamalarda “Tizim orolchasini ekrandan bilish” — o'chirsa bo'ladi.
- **Orolcha tekshiruvi** (Sozlamalar): orolcha oxirgi 6 marta nega yashiringani (vaqt va sabab, masalan
  “tizim orolchasi ekranda (… 120x32)”) va oxirgi aniqlangan jarayon — muammoni topish uchun.
- **Yuklash / yuborish — har qanday ilovada:** ilova bildirishnomada jarayon ko'rsatmasa ham (Telegram rasm/fayl yuborish,
  ko'p brauzerlar) telefonning umumiy trafigi (`TrafficStats`, ruxsatsiz) kuzatiladi: ~1.6 s davomida ≥96 KB/s yuborilsa —
  yuborish, ~3.2 s davomida ≥600 KB/s yuklansa — yuklab olish (video oqimidan ajratish uchun). Orolchada shu paytdagi ilova
  ikonkasi (bosh ekranda bo'lsa — globus), strelka va aylanuvchi halqa; bosilsa — hajm ("Yuborilmoqda · 12.4 MB") va tezlik
  ("1.3 MB/s"). Tezlik tushsa — tugadi (≥1 MB bo'lsa yashil belgi). Musiqa/qo'ng'iroq, hotspot yoqiq, qulf ekranda ishlamaydi;
  “Ilovalar”da o'chirilgan ilova uchun ko'rsatilmaydi. Bildirishnomada foiz bo'lsa — o'sha ustun.
- **“Yuklashni sinab ko'rish”** — orolchada 6 soniyalik namunaviy yuklab olish (ko'rinishini tekshirish uchun).

## Versiya 8.5.0
- **Tizim orolchasi ustiga chiqmaydi (hotspot va boshqalar):** ba'zi tizim orolchalari bildirishnoma emas (HyperOS'da
  hotspotga qurilma ulanganda, Bluetooth, zaryad...). Endi "Maxsus imkoniyatlar" xizmati status bar oynasiga qaraydi:
  kamera teshigini yopib turgan, unga nisbatan markazlashgan tizim elementi yoki kichik tizim oynasi chiqsa — orolchamiz
  kameraga kirib yashirinadi, yo'qolgach qaytadi. Faqat kamera atrofidagi elementlar tekshiriladi (≤3 marta/s, faqat
  status bar o'zgarganda), matn o'qilmaydi. Hotspot yoqilganda/o'chganda va hotspot bildirishnomasida ham qisqa yashirinadi.
  Xizmatga `typeWindowContentChanged` va `flagIncludeNotImportantViews` qo'shildi.
- **Yuklash / yuborish orolchada:** boshqa ilova progress bildirishnomasi ko'rsatsa (Telegram'da video yuborish,
  brauzer/Play yuklab olishi...) — orolchada chapda ilova ikonkasi, o'ngda halqa (foiz bo'yicha to'ladi) va strelka:
  pastga — yuklab olish (ko'k), tepaga — yuborish (yashil). Noaniq jarayonda halqa aylanadi (~30 kadr/s).
  **Bir marta bosish** — orolcha kengayadi: "Yuklab olinmoqda / Yuborilmoqda" (bir nechta bo'lsa "· 2 ta"), foiz va
  chiziq; yana bosish yoki 6 s — yig'iladi; pastga surish — bildirishnomalar paneli ochiladi. Tugaganda — halqa to'lib
  yashil belgi (xato bo'lsa — qizil). Bildirishnomalar yoki ovoz rejimi chiqsa — ular tugagach jarayon qaytadi;
  qulf ekranda — qulf belgisi ustun. Sozlamalar → Doimiy orolcha → “Yuklashlar orolchada”; “Ilovalar” ro'yxati bunga ham
  tegishli. Yo'nalish tizim ikonkasidan (`stat_sys_upload/download`) yoki matndan (faqat telefonda) aniqlanadi.
  Bosiladigan kichik oyna faqat jarayon ko'rinib turganda orolcha ustida turadi.

## Versiya 8.4.1
- **Bildirishnoma orolchada — ixcham:** endi orolcha kengaymaydi va tizim bildirishnomasi ustiga chiqmaydi. Bildirishnomaning
  o'zi odatdagidek chiqadi, orolcha esa ovoz rejimi / qulf ochilishidagidek qisqa (~2.6 s) 3 kamera bo'yiga kattalashib,
  chapda (soat tomonda) ilova ikonkasini, o'ngda shu ilovaning paneldagi bildirishnomalari sonini ko'rsatadi (1–99).
- Bildirishnoma matni, sarlavhasi va yuboruvchi rasmi endi umuman o'qilmaydi — faqat qaysi ilovadan kelgani va soni.
- Orolcha ustidagi bosish oynasi olib tashlandi; orolcha oynasi yana kamera atrofidagi kichik joyni egallaydi.

## Versiya 8.4.0
- **Bildirishnomalar orolchada:** boshqa ilovalardan kelgan bildirishnoma (va ilova yopiq paytdagi SMS) orolchada
  kengayib ko'rsatiladi — yuboruvchi rasmi (ilova belgisi bilan) yoki ilova ikonkasi, sarlavha, 2 qator matn, ~5.5 s.
  Bosish — bildirishnoma ochiladi (avto-yopiladiganlari paneldan ham olinadi), tepaga surish — yopiladi.
  Faqat ochiq orolcha ustida kichik "bosish" oynasi turadi — qolgan ekran bosishlarni odatdagidek oladi.
  Sozlamalar → Doimiy orolcha → “Bildirishnomalar orolchada” (yoqish/o'chirish) va “Ilovalar” — har bir ilova uchun alohida.
  Tizim orolchasi ishlayotganda (qo'ng'iroq, musiqa, taymer, Live Update) yoki panel ochiq bo'lsa — orolcha ishlamaydi,
  bildirishnomani tizim o'zi ko'rsatadi. Qulf ekranda bildirishnomalar orolchaga chiqmaydi. “Bildirishnomalarga kirish” kerak.
- **Qulf ochilish usuli:** chapda ochilayotgan qulf, o'ngda usul ikonkasi — yuz (Face ID uslubi), barmoq izi yoki kod
  (3x3 tugma). Tekshiruvda oq (yuz skanerlanayotganda "nafas oladi"), to'g'ri — oqdan yashilga o'tib sakraydi,
  xato — qizil va silkinadi (yuz xatosida og'iz xafa). Yuz tanilib, qulf ekrani hali turgan bo'lsa — darhol yashil yuz,
  keyin ochiq qulf turadi. “Ochildi” yozuvi olib tashlandi — orolchada yozuv yo'q.
  Android usulni aytmaydi, shuning uchun: PIN/naqsh/parol oynasi ko'rinsa — kod; `isDeviceLocked` qulf ekran turganda
  false bo'lsa — yuz; qulf ekranidagi tizim xabarlari (uz/ru/en: "tanilmadi", "noto'g'ri", "не распознано", "wrong"...) —
  tegishli usul xatosi; to'lgan PIN birdan tozalansa — kod xato; qolgani vaqtga qarab (ekran yonishi bilan — barmoq izi).
  Tekshiruv faqat qulf ekrani ko'rinib turganda (~5 marta/s, ko'pi bilan 1 daqiqa), bildirishnomalar hisobga olinmaydi.
- `USE_FINGERPRINT` (faqat barmoq izi qo'yilganmi — ha/yo'q) va ishga tushiriladigan ilovalar ro'yxati (`<queries>`) qo'shildi.

## Versiya 8.3.0
- **Orolcha bo'yi millimetrda:** oddiy holatdagi bo'yi endi ekranning haqiqiy zichligi (ydpi) bo'yicha millimetrda —
  odatiy **3.8 mm** (avval ~3.2 mm edi, kichik ko'rinardi). Sozlamalar → Doimiy orolcha → “Orolcha bo'yi” surgichi
  (2.5–6 mm, 0.1 mm qadam) — surilganda orolcha darhol o'zgaradi. Eni avvalgidek kameraga qarab (o'zgarmadi).
- **Ishlayotgan holat** (ovoz rejimi, qulf ochilishi, SMS) — avvalgidek 3 ta kamera bo'yi, oddiy bo'yidan albatta kattaroq.
- **Ovoz rejimi (ovozli / ovozsiz / tebranish):** orolchada faqat animatsiyali ikonka, yonida yozuv chiqmaydi — yozuv orolchani
  kengaytirib, status bardagi tarmoq tezligi belgisini to'sardi. “Ochildi” yozuvi qoladi.

## Versiya 8.2.9
- **Orolcha o'lchami:** "bir kamera" ≈ ko'rinadigan linza (~7.5..9.5dp, kesik yo'lidan biroz kichraytirib olinadi).
  Oddiy holatda bo'yi — 2 ta kamera (status bar ikonkalaridan sal kattaroq), ishlayotganda (ovoz rejimi, qulf ochilishi,
  SMS) — 3 ta kamera; bo'y o'zgarishi prujina animatsiyasi bilan. Orolcha aynan status bar o'rtasida turadi, eni kichikroq —
  tarmoq ikonkalarini to'smaydi. Qulf belgisi oddiy bo'yda ko'rsatiladi.
- **Tuzatish:** tebranish va qulf ochilish yozuvi noto'g'ri joyda chizilishi mumkin edi (ikonka chizish chegarani buzardi).
- **Yonga surish — yangi tugmalar:** to'liq rangli dumaloq tugma, oq ikonka, yozuvsiz (iOS 26 kabi). Diametri joy kengligidan
  hech qachon oshmaydi — doiralar yon tomondan kesilmaydi (qora chiziqlar yo'q), barmoq surilgan sari tekis kattalashib chiqadi
  (navbatma-navbat "pufaklanish" olib tashlandi). Oxirigacha surilsa asosiy tugma kapsulaga cho'ziladi, qolganlari ichiga kiradi.

## Versiya 8.2.8
- **Orolcha kamera o'lchamida:** o'lcham kamera teshigining haqiqiy shaklidan (Android 12+ cutout path) olinadi —
  ko'p telefonlar beradigan status bar balandligidagi katta to'rtburchak hisobga olinmaydi. Bo'yi — 3 ta kamera hajmi,
  eni — bo'yidan ~3.3 baravar. Ilova ichidagi SMS orolchasi ham shunday.
- **Qulf ekran:** qulf holati ekran signallaridan tashqari oynalar o'zgarishidan ham aniqlanadi; ekran o'chganda orolcha o'chirilmaydi.
- **Tizim orolchasi:** musiqa yoki qo'ng'iroq (oddiy, internet, jiringlash) tizim ovozidan ruxsatsiz aniqlanadi —
  shu paytda orolcha yashirinadi; zaryadlash boshlanganda/tugaganda ham bir necha soniya yashirinadi.
- **Ovoz rejimi animatsiyasi** orolcha yashirin paytda (masalan, boshqaruv markazi ochiq) kelsa — panel yopilgach ko'rsatiladi.

## Versiya 8.2.7
- **Doimiy orolcha (Dynamic Island):** Sozlamalar → Doimiy orolcha. Kamera teshigi atrofida doim qora orolcha —
  ilovada, boshqa ilovalarda va qulf ekranda ham (“Maxsus imkoniyatlar” xizmati orqali chiziladi; ekran matnini o'qimaydi).
  - Qulf ochilganda (yuz, barmoq izi, PIN): qulf ochilish animatsiyasi va “Ochildi”.
  - Ovoz rejimi o'zgarganda: karnay animatsiyasi va “Ovozli / Ovozsiz / Tebranish”.
  - Bildirishnoma kelganda, bildirishnoma paneli tortilganda yoki tizim orolchasi ishlaganda (qo'ng'iroq, musiqa,
    taymer, navigatsiya, Live Update, Xiaomi Super Island) kameraga kirib yashirinadi; tugagach qaytib chiqadi.
    Tizim orolchasini aniqlash uchun “Bildirishnomalarga kirish” (ixtiyoriy) — matn o'qilmaydi.
- **Batareya cheklovisiz:** ilova bir marta “Batareya: cheklovsiz” ruxsatini so'raydi; Xiaomi'da “Avtomatik ishga tushirish” qatori.
- **Tepada xiralik yo'q:** status bar ostidagi xiralashgan tasma butunlay olib tashlandi; sahifa sarlavhalari va
  “Nomli jo'natuvchilarga javob yozib bo'lmaydi” yozuvi kichik shisha kapsulada.

## Versiya 8.2.6
- **Status bar butunlay shaffof:** soat va batareya ortida xiralik ham, rangli tasma ham yo'q — kontent tepagacha tiniq.
  Yumshoq xiralik (scroll edge) faqat status bar ostidan, sarlavha tugmalari ortida boshlanadi va pastga qarab yo'qoladi.

## Versiya 8.2.5
- **Yonga surish — Liquid Glass:** suhbatni surganda har bir amal (O'qildi, Qadash, Ovozsiz, O'chirish) alohida suzib turgan
  shisha kapsula: o'z rangiga bo'yalgan shaffof shisha, yupqa yorug' qirra, ingichka ikonka va ostida yozuv.
  Tugmalar ekran chetidan navbat bilan pufaklanib chiqadi; oxirigacha surilsa asosiy tugma kapsulaga cho'zilib, to'q rangga to'ladi.
  Offscreen qatlam va soya yo'q — surish yengil.

## Versiya 8.2.4
- **Toza iOS dizayn:** 3D/“gem” effektlari olib tashlandi — ikonkalar tekis, sozlamalardagi rangli kvadratlar oddiy rangli fon,
  tugmalardagi rangli yorug'lik soyasi yo'q.
- **Yonga surish tugmalari:** iOS kabi qator balandligidagi tekis rangli bloklar (ikonka + yozuv), qatorga yopishib turadi.
- **Tezlik:** har bir ikonka uchun alohida offscreen qatlam va ikki qavat soya chizilmaydi — ro'yxat aylantirish va sahifalar yengilroq.

## Versiya 8.2.3
- **Yashirin suhbatlar — maxfiy kirish:** bosh sahifadagi ⚙ tugmasini bosib turing → barmoq izi / PIN → yashirin suhbatlar.
  Sozlamalardagi ko'rinadigan qator olib tashlandi.
- **Yaqinda o'chirilganlar:** o'chirilgan SMS'lar (bitta xabar yoki butun suhbat) ilova xotirasida 30 kun saqlanadi.
  Bosh sahifadagi ✎ tugmasini bosib turing → suhbatni bosing → “Tiklash” yoki “Butunlay o'chirish”; pastda — hammasini.
  MMS saqlanmaydi; eski kodlarni avtomatik tozalash savatga tushmaydi.

## Versiya 8.2.2
- Kontakt oynasi: dumaloq tugmalar ekran eniga teng bo'linadi — "Kontakt" tugmasi endi siqilib qolmaydi
  (katta shrift yoki kattalashtirilgan ekran o'lchamida ham). Kartochkalar xiralashgan fonning o'zini sindiradi —
  pastdagi kartochka kulrang bo'lib qolmaydi.

## Versiya 8.2.1
- **Kontakt oynasi — Liquid Glass:** chatda profil rasmi yoki ism bosilganda iOS 26 kabi oyna ochiladi:
  orqada chat kuchli xiralashadi, katta avatar, dumaloq shisha tugmalar (qo'ng'iroq, qidirish, fon, kontakt),
  shisha kartochkalarda raqam (bosib turing — nusxalanadi), kontaktga qo'shish, “Ogohlantirishlarni yashirish”,
  “Suhbatni yashirish” va bloklash.

## Versiya 8.2.0
- **Asosiy rang:** Sozlamalar → Asosiy rang — 8 ta rang; tugmalar, havolalar va yuborilgan pufak shu rangda.
- **Ilova ikonkasi:** 6 xil 3D shisha ikonka (Yashil, Ko'k, Binafsha, Shafaq, Grafit, Firuza) — `activity-alias` orqali.
  Asosiy alias nomi `.MainActivity` saqlangan, shuning uchun yangilanganda bosh ekrandagi ikonka joyida qoladi.
- **Bosh ekran vidjeti:** oxirgi suhbatlar iOS uslubidagi shisha kartochkada (tungi rejimga mos), o'qilmaganlar nuqtasi,
  bosilsa — chat, ✎ — yangi xabar. Ilova qulflangan bo'lsa, xabar matni ko'rinmaydi.
- **Yashirin suhbatlar:** suhbatni bosib turing → “Yashirish”. Ro'yxat, qidiruv va vidjetda ko'rinmaydi,
  bildirishnomada faqat “Yangi xabar”. Sozlamalar → Maxfiylik → Yashirin suhbatlar (barmoq izi / PIN).
- **Ovoz chiqarib o'qish:** xabar menyusida; kelgan SMS'ni avtomatik o'qish — Sozlamalar → Bildirishnomalar.
- **Tarjima:** xabar menyusida — Google Tarjimon (o'zbek paketini yuklasangiz internetsiz), bo'lmasa translate.google.com.
- **Eski kodlarni o'chirish:** tasdiqlash kodli SMS'lar 7 yoki 30 kundan keyin o'zi o'chadi (kuniga bir marta tekshiriladi).

## Versiya 8.1.1
- **3D ikonkalar:** barcha ikonkalar hajmli — tepasi yorug', pasti to'q, shisha yaltirog'i va yumshoq soya.
  Sozlamalar va "Yangi nima bor" dagi rangli kvadratlar — 3D rangli shisha.
- **Suyuq morf qidiruv:** pastda dumaloq shisha 🔍; bosilganda kalit kadrli morf bilan keng panelga aylanadi
  (nur chaqnaydi, 🔍 xiralashib yo'qoladi, matn chapdan chiqadi), × yoki "orqaga" — doiraga qaytadi.
- Chat menyusida "Ovozsiz qilish" yozuvi endi kesilmaydi.

## Versiya 8.1.0
- **Suyuq SMS paneli:** pastdagi "SMS" yozish paneli (chatda va "Yangi xabar"da) bosilganda kengayadi,
  tepaga/pastga tortilsa suvdek cho'zilib tebranib qaytadi. Ichidagi ↑ va SIM tugmalari klaviaturani ochib yubormaydi.
- **Yangi xabar oynasi:** tungi rejimda sof qora emas — iOS kabi to'q kulrang (#1C1C1E), orqa fondan ajralib turadi.
- **Versiya:** har yangilanishda `gradle.properties` dagi `appVersion` oshiriladi.

## Versiya 8.0.9
- **Yuborishni bekor qilish:** xabar 5 soniyadan keyin ketadi, shu orada “Bekor qilish” — matn qaytadi.
  Sozlamalar → SMS → Yuborishni bekor qilish (o'chiq / 5 / 10 soniya).
- **Havolalar to'g'ridan-to'g'ri ilovada:** t.me → Telegram, instagram.com → Instagram, TikTok, YouTube, WhatsApp, Facebook,
  X, Spotify, Google/Yandex xarita, Payme, Click, Uzum va boshqalar (ilova bo'lmasa — brauzer).
  Telefon → qo'ng'iroq, USSD (*100#) → terish, karta raqami → nusxalash, sana → kalendar.
- **Chatda qidirish:** ism ustiga bosing → “Chatda qidirish”, topilganlar sariq, ⌃ ⌄ bilan o'tish.
- **Butun ekran:** kontent soat/batareya orqasigacha, tepada qora chiziq yo'q (yumshoq xiralashish).
- **Dynamic Island:** ilova ochiq bo'lsa — kamera teshigidan chiqadigan qora orolcha (barcha telefonlarda).
  Android 16 da tizim orolchasi / Now Bar / Live Updates (Samsung One UI 8, HyperOS 3, OriginOS, ColorOS, Pixel) —
  bu ishlab chiqaruvchiga bog'liq. Sozlamalar → Bildirishnomalar → Dynamic Island.
- **Suyuq qidiruv paneli:** bosilganda kengayadi, tepaga/pastga tortilsa suvdek cho'zilib tebranib qaytadi.
- **Tezlik:** shisha shaderi bitta umumiy nusxa va ilova ochilishida fonda tayyorlanadi (menyular darhol ochiladi),
  menyu animatsiyasi har kadrda qayta kompozitsiyasiz, havolalar keshlanadi, ro'yxatlarda contentType.
- **Animatsiyalar:** menyu avval eniga, keyin bo'yiga suv tomchisidek yoyiladi, qatorlar ketma-ket chiqadi;
  yopilishda tugmaga qaytib kiradi. Sahifadan chiqish tez boshlanib yumshoq tugaydi.

## Versiya 7.0.9
- **Liquid Glass 7.0:** tugmalar, menyular va panellar — tiniq linza: o'rtasi toza, sinish faqat chetda,
  o'rtasi 1:1 tiniq, chetdagi zonada fon cho'zilib sinadi, kamalak tovlanish va yorqin qirra (iOS 26 dagidek). Menyular yengil muzli.
- **3D shisha tugmalar:** chatni yonga surganda chiqadigan tugmalar, yuborish ↑ va rangli tugmalar — 3D rangli shisha
  (qalin chetlar, tepada aks, pastda ichki nur, yorqin qirra va bevel).
- **Qaltirash tuzatildi:** Filtr tugmasi menyusi va chatdagi ism/raqam menyusi endi silliq, oshib ketmasdan ochiladi.
- **Telegram:** Sozlamalardagi kanal va muallif havolasi brauzer emas, to'g'ridan-to'g'ri Telegram ilovasini ochadi.
- **Versiya nomi:** `gradle.properties` dagi `appVersion=7.0.9`. Release tegi: `v7.0.9-b<run raqami>`.

## Yangi (5-reviziya)
- **Rejalashtirilgan SMS:** yuborish ↑ ni bosib turing → “Keyinroq yuborish” (15 daqiqa, 1 soat, bugun 21:00, ertaga 09:00, istalgan vaqt).
  Telefon o'chib-yonsa ham yuboriladi. Ro'yxat: Sozlamalar → Rejalashtirilgan xabarlar.
- **Ilova qulfi:** Sozlamalar → Maxfiylik — barmoq izi / yuz / PIN.
- **Matn o'lchami:** Sozlamalar → Matn o'lchami.
- **Tiniq shisha:** tugmalar va menyular orqasidagi kontent ko'rinadi (kamroq xiralik va oq rang).
- **Yangi ikonka:** yashil shisha, muzli yarim shaffof pufak.
- Ilova ichidan yangilanish GitHub API cheklovi (403) bo'lsa ham ishlaydi.

## Yangi (4-reviziya)
- **Chat foni:** Sozlamalar → Chat foni — galereyadan rasm, 12 ta gradient (Okean, Shafaq, Aurora…), 8 ta rang,
  xiralik slayderi, jonli ko'rinish. Har bir suhbatga alohida fon (ism ustiga bosing → “Chat foni”).
  Fon ustida vaqt va holat yozuvlari shisha kapsulada — yaxshi o'qiladi.
- **Xabar ovozlari:** 7 ta original ovoz (Kristall, Shisha, Tomchi, Nota, Aurora, Puls, Qo'ng'iroqcha), tizim ovozi,
  telefondagi ovozlar yoki o'z faylingiz (masalan iPhone SMS ovozi) — Sozlamalar → Bildirishnomalar → Xabar ovozi.
- **Premium ikonka:** realistik Liquid Glass — shaffof pufak, Fresnel chet, rang ajralishi, kaustika, 3D nuqtalar.
- **Tezlik:** R8 optimizatsiya + baseline profile (tezroq ochilish va silliq scroll), ilovaga qaytganda butun ro'yxat
  qayta yuklanmaydi, avatarlar keshdan darhol chiqadi.
- **Termux'dan yangilash:** `bash smsyangilash.sh` (pastda).

## Yangi (3-reviziya)
- **Bildirishnomalar:** iOS kabi dumaloq avatar, Android "Suhbatlar" bo'limida chiqadi (suhbat yorlig'i),
  bir nechta suhbat bitta guruhga yig'iladi, kod bo'lsa "Nusxalash" birinchi tugma, nomli jo'natuvchiga "Javob" chiqmaydi,
  qulflangan ekranda matn yashirinadi, qisqa qo'sh titrash, yashil chiroq.
  Ilova ochiq bo'lsa — tepadan **shisha banner** tushadi (bosish — ochish, yuqoriga surish — yopish).
  Sozlamalar → Bildirishnomalar: matnni yashirish, ovoz va titrash, sinab ko'rish. Yangi versiya chiqsa ham xabar beradi.
- **Suvdek shisha (oq va qora fonda ham):** markazi lupa kabi kattalashtiradi, yuqori-chapda yaltiroq dog',
  pastda yorug'lik to'planishi (kaustika), oq fonda chetlari to'qroq, qora fonda yorqinroq (Fresnel).
  Rangli tugmalar (Davom etish, O'chirish, Creator, yuborish) ham suv tomchisi kabi.
- **Animatsiyalar:** kalit (switch) tugmachasi bosilganda shishaga aylanib cho'ziladi, ogohlantirish oynasi tomchidek "tushadi",
  yuborish strelkasi uchib ketadi, suhbatlar ochilganda ketma-ket suzib chiqadi, o'qilmagan nuqta "pop" bo'ladi,
  tugmalar bosilganda titraydi (haptic), bosib turish — titrash bilan.

## Yangi (2-reviziya)
- **Suyuq tugmalar:** bosganda suv tomchisidek kengayadi, barmoq tomonga cho'ziladi, bosilgan joydan to'lqin tarqaladi;
  menyular tugmaning o'zidan "morf" bo'lib ochiladi (filtr, "+", ism ustidagi menyu, effektlar)
- **Ekran effektlari:** Konfetti, Sharlar, Yuraklar, Mushaklar, Qor — yuborish tugmasini bosib turing;
  "Tabriklayman", "Tug'ilgan kuning bilan", "Yangi yil", "Seni sevaman" so'zlari avtomatik yoqadi
- **Animatsiyalar:** yangi xabar pastdan suzib chiqadi, ro'yxat elementlari silliq joy almashadi
- **Xabarlar ichidan qidiruv** — natijani bossangiz o'sha xabarga o'tib, yoritib ko'rsatadi
- **Ovozsiz suhbatlar**, **raqamni bloklash**, **filtrlar** (Ma'lum / Noma'lum / O'qilmagan), **xabar tafsilotlari**
- **"Yangi nima bor"** — yangilangandan keyin ochilganda funksiyalardan qanday foydalanishni tushuntiradi
- **Sozlamalar → eng pastida:** Yangilanishlar 🔄 (ilova ichidan yuklab o'rnatish), Telegram kanal, Info (versiya, yaratuvchi)

## Ilova ichidan yangilanish
Versiya nomi `gradle.properties` dagi `appVersion` (hozir **8.6.2**), build raqami = GitHub Actions run raqami.
Release tegi `v8.6.2-b58` ko'rinishida: ilova `-b` dan keyingi raqamni o'zinikidan katta bo'lsa, yangilanish bor deb biladi.
Yangi versiya nomi kerak bo'lsa — `appVersion` ni o'zgartiring (masalan `7.1.0`).
Ilova GitHub Releases'dagi eng so'nggi APK'ni tekshiradi.
**Repo public (ochiq) bo'lishi kerak** — yopiq repo'dan ilova release'ni ko'ra olmaydi.
Birinchi o'rnatishda Android "noma'lum ilovalarni o'rnatish" ruxsatini so'raydi.

## Imkoniyatlar

**Suhbatlar ro'yxati**
- Katta "Xabarlar" sarlavhasi, aylantirganda kichrayadi
- Qadalgan suhbatlar (yuqorida katta avatarlar, 3 tadan)
- O'ngga surish → O'qildi / O'qilmagan, Qadash; chapga surish → O'chirish
- Bosib turish → kontekst menyusi (shisha panel)
- Pastda shisha qidiruv maydoni (ism, matn yoki raqam bo'yicha)
- "…" menyusi: Barcha xabarlar / O'qilmaganlar / Hammasini o'qilgan qilish / Sozlamalar

**Chat**
- iMessage pufaklari "dum" bilan, guruhlash, vaqt sarlavhalari (Bugun, Kecha, Dushanba…)
- Ko'k pufak rangi ekrandagi joyiga qarab gradient bo'lib o'zgaradi (iOS kabi)
- Faqat emoji bo'lsa (1–3 ta) — katta emoji, pufaksiz
- Chapga surish → har bir xabarning vaqti chiqadi
- O'ngga surish yoki tizim "orqaga" ishorasi → iOS kabi orqaga qaytish (predictive back)
- Bosib turish yoki ikki marta bosish → tapback (❤️ 👍 👎 😂 ‼️ ❓) + Nusxa olish / O'chirish / Qayta yuborish
- "Yuborilmoqda…" chizig'i, "Yuborildi", "Yetkazildi", "Yuborilmadi" (qizil ! — bosib qayta yuborish)
- Havolalar va telefon raqamlari bosiladigan
- Ikki SIM bo'lsa — maydon ichida "SIM 1 / SIM 2" tugmasi
- "+" → tezkor javoblar
- Tepada: avatar + ism (bosib kontaktni ochish), qo'ng'iroq tugmasi

**Bildirishnomalar**
- Bildirishnomaning o'zidan javob yozish, "O'qildi" tugmasi
- SMS tasdiqlash kodi bo'lsa — "Nusxalash: 123456" tugmasi

**Boshqa**
- Yangi xabar oynasi (iOS sheet kabi pastdan chiqadi), kontaktlardan tanlash yoki raqam yozish
- Sozlamalar: asosiy SMS ilova, yetkazilganlik hisoboti, SIM tanlash, mavzu (tizim/yorug'/qorong'i),
  pufak rangi (ko'k/yashil), Liquid Glass yoqish/o'chirish
- Qo'ng'iroqni rad etib "SMS bilan javob berish" ishlaydi

**Cheklovlar:** MMS yuklab olinmaydi va yuborilmaydi (eski MMS'lar matni va rasmi ko'rinadi).
Reaksiyalar faqat shu telefonda saqlanadi, qabul qiluvchiga yuborilmaydi.

## APK yig'ish (GitHub Actions)

### Telefondan (eng oson)
1. github.com da yangi repo oching (masalan `mros-xabarlar`).
2. **Add file → Upload files** → `MROS-Xabarlar.zip` faylini yuklang → **Commit**.
3. **Add file → Create new file** → nomiga aynan `.github/workflows/build.yml` deb yozing,
   ichiga shu loyihadagi `.github/workflows/build.yml` matnini qo'ying → **Commit**.
4. **Actions** bo'limiga o'ting → "APK yig'ish" ishini oching (5–8 daqiqa).
5. Tugagach pastdagi **Artifacts** dan `MROS-Xabarlar-APK` ni yuklab oling, ichida `MROS-Xabarlar.apk`.

Workflow repoda faqat zip bo'lsa uni o'zi ochadi.

### Kompyuterdan
Zip'ni ochib, barcha fayllarni (shu jumladan `.github` papkasini) repoga yuklang — Actions o'zi ishga tushadi.

## Termux'dan yangilash
1. Termux'da bir marta: `pkg install -y git curl unzip && termux-setup-storage`
2. Yangi `MROS-Xabarlar.zip` ni telefonning **Download** papkasiga yuklab oling.
3. `bash smsyangilash.sh` (skript repoda bor; birinchi marta: `curl -LO https://raw.githubusercontent.com/mvhammadiso-dotcom/sms/main/smsyangilash.sh`)
4. Birinchi marta GitHub token so'raydi (Settings → Developer settings → Tokens (classic), `repo` + `workflow` belgilari).
5. Skript zipni repoga yuklaydi → Actions APK yig'adi → ilovada Sozlamalar → Yangilanishlar.

## O'rnatish
1. APK'ni o'rnating (noma'lum manbalarga ruxsat bering).
2. Ilovani oching → **Davom etish** → "Xabarlar"ni **asosiy SMS ilova** qilib tanlang.
3. Kontaktlar, bildirishnoma va telefon ruxsatlarini bering.

Barcha versiyalar bitta kalit (`keystore/mros.jks`) bilan imzolanadi — yangi APK eskisining ustiga o'rnatiladi.
Bu kalit faqat shaxsiy foydalanish uchun; ilovani Play Market'ga chiqarmoqchi bo'lsangiz, yangi kalit yarating.

## Loyiha tuzilishi
```
app/src/main/java/uz/mros/messages/
  MainActivity.kt, MessagesApp.kt
  data/     SmsRepo (SMS/MMS bazasi), Contacts, Prefs, Photos, Models
  sms/      SmsSender, Receivers (kiruvchi SMS, hisobotlar, bildirishnoma tugmalari), Notifier, HeadlessSmsSendService
  ui/glass/ Glass.kt — Liquid Glass effekti
  ui/nav/   Nav.kt — iOS push/pop animatsiyalari, orqaga surish
  ui/screens/ Suhbatlar, Chat, Yangi xabar, Sozlamalar, Kirish
  ui/components/ ikonkalar, tugmalar, menyular, xabar maydoni
```

Talablar: Android 8.0+ (minSdk 26). Blur — Android 12+, refraction — Android 13+.
