<picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/hero-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="art/hero-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="art/hero-dark.svg">
    <img src="art/hero-light.svg" width="860" alt="Unuttuğum Screenshotlar. Kaydedip unuttuğun ekran görüntülerini bulur, okur, listeye çevirir. Kayıtların telefonunda kalır. Noktalardan bir telefon; köşeleri ekran görüntüsü gibi kapanıyor ve yanında bir onay işareti beliriyor.">
</picture>

# Unuttuğum Screenshotlar

Tarif, kitap, film, ders notu: ekran görüntüsünü alıyorsun ve bir daha açmıyorsun. Bu iOS uygulaması onları bulur, içindeki yazıyı telefonunda okur ve yapılacaklar listesine çevirir.

*A local-first Flutter app for iOS that finds your forgotten screenshots, reads them on-device and sorts them into things you want to do.*

<img src="docs/images/library-light.png" width="32%" alt="Tüm kayıtlar: arama, filtreler ve koleksiyonlara ayrılmış üç kayıt"> <img src="docs/images/details-light.png" width="32%" alt="Bir kaydın ayrıntısı: koleksiyonu, tarihi ve durumu"> <img src="docs/images/review-dark.png" width="32%" alt="Günlük bakış, koyu tema: bekleyen kayıtlar ve küçük bir öneri">

*Arşiv, bir kaydın ayrıntısı ve koyu temada günlük bakış; örnek kayıtlarla.*

## Neler yapabiliyorsun?

- Ekran görüntülerin 8 koleksiyondan birine kendiliğinden yerleşir (izin verirsen, uygulama açıkken).
- Ara, süz, sırala.
- Kartı kaydırıp tamamla ya da sil; geri alabilirsin.
- Günlük bakış, hâlâ yapmadıklarını hatırlatır.
- Türkçe ve İngilizce, açık ve koyu tema.
- İsteğe bağlı: Google veya Apple ile giriş, Pro abonelik.

## Çalıştır

Flutter 3.47 gerekir; metin tanıma için iPhone ya da iOS simülatörü ve Xcode.

1. Bağımlılıkları ve yerelleştirme dosyalarını hazırla:

   ```bash
   git clone https://github.com/cigdem-gokdas/Screenshots.git
   cd Screenshots
   flutter pub get
   flutter gen-l10n
   ```

2. Drift kodunu yalnızca şema değiştiyse yeniden üret (üretilmiş dosyalar repoda var):

   ```bash
   dart run build_runner build
   ```

3. Yapılandırma dosyasını oluştur ve yalnızca herkese açık değerleri doldur:

   ```bash
   cp config/release.public.example.json config/release.public.json
   ```

4. Çalıştır:

   ```bash
   flutter run --dart-define-from-file=config/release.public.json
   ```

   Yapılandırma olmadan da uygulama açılır; giriş ve Pro kapalı kalır.

5. Sır taramasını commit öncesi çalıştıran hook'u kur:

   ```bash
   sh tool/install_hooks.sh
   ```

Servis kurulumu için: [docs/MANUAL_AUTH_AND_SERVICE_SETUP.md](docs/MANUAL_AUTH_AND_SERVICE_SETUP.md)

## Mimari

<picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/mimari-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="art/mimari-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="art/mimari-dark.svg">
    <img src="art/mimari-light.svg" width="860" alt="Ekranlar AppController&#x27;a bağlıdır. Controller fotoğraflardaki ekran görüntülerini eşitler ve metnini Apple Vision ile cihazda okutur, kayıtları EntryRepository üzerinden Drift ve SQLite&#x27;ta saklar. Hesap ve Pro isteğe bağlıdır, Firebase ve RevenueCat ile çalışır.">
</picture>

## Gizlilik ve güvenlik

- Veriler cihazdaki SQLite (Drift) veritabanında kalır.
- Metin tanıma cihazda çalışır; bulut yapay zekâ yoktur.
- Uygulama fotoğraflarını hiçbir zaman silmez veya değiştirmez.
- Yalnızca ekran görüntüleri okunur.
- Kopyalanan görseller EXIF ve konum bilgisinden arındırılıp uygulama alanında saklanır.
- Dosya koruması açıktır ve dosyalar yedekten hariç tutulur.
- Repoda sır yoktur: yapılandırma `--dart-define` ile verilir; CI'da gitleaks, yerelde pre-commit hook çalışır.

## Teknolojiler

| Bölüm | Teknoloji | Burada ne yapıyor? |
|---|---|---|
| Uygulama | Flutter 3.47, Dart 3.13 | ekranlar ve durum |
| Veri | Drift, SQLite | kayıtlar, yalnızca cihazda |
| Fotoğraflar | photo_manager, PHPicker | ekran görüntülerini okur, değiştirmez |
| Metin tanıma | Apple Vision, Swift | görüntüdeki yazıyı cihazda okur |
| Giriş | Firebase Auth | Google ve Apple, isteğe bağlı |
| Abonelik | RevenueCat | Pro, isteğe bağlı |
| Kalite | GitHub Actions, gitleaks | test ve sır taraması |

## Testler

```bash
flutter analyze
flutter test
```

İsteğe bağlı: iOS yerel testleri, yeni bir simülatör oluşturup kullanıcı verisine dokunmadan çalışır.

```bash
./tool/test_ios_safely.sh
```

## Proje yapısı

```
lib/
├── application/   AppController, uygulama durumu
├── auth/          Firebase ile Google ve Apple girişi
├── billing/       RevenueCat, abonelik ve onay
├── config/        dart-define ile gelen yapılandırma
├── data/          Drift veritabanı, repository, fotoğraf ve OCR köprüleri
├── domain/        Kayıt, inceleme ve bağlantı modelleri
├── importing/     Elle seçilen görsellerin içe aktarımı
├── l10n/          Türkçe ve İngilizce metinler (.arb)
├── onboarding/    İlk açılış akışı
├── sync/          Ekran görüntüsü eşitleme ve sınıflandırma
└── ui/            Ekranlar, bileşenler, tasarım sistemi
```

Eski raporlar ve tasarım notları: [docs/history/](docs/history/)

Lisans: Tüm hakları saklıdır.
