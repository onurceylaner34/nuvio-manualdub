# Nuvio Dublaj

Nuvio TV 1.2.0-beta.10 tabanlı bağımsız Android TV sürümü. Uygulama kimliği `com.nuvio.tv.manualdub`.

İlk kurulum için [Releases](https://github.com/onurceylaner34/nuvio-manualdub/releases) sayfasından cihazın mimarisine uygun APK'yı indir. Ses menüsünden bir yayın kaynağı ve ardından istediğin ses dilini seç. Otomatik senkron, FPS düzeltmesi ve iki noktalı ayar ExoPlayer ve MPV'de kullanılabilir.

## Güncellemeler

Uygulama bu depodaki sürümleri kontrol eder. Android 12 ve üstünde yazılım yükleme izni verildiğinde boşta otomatik kurulumu deneyebilir. Cihazın izinlerine göre kurulum onayı gerekebilir. Yeni resmi Nuvio sürümleri önce bu yamayla birleştirilip test edilmeli, sonra aynı anahtarla imzalanıp burada yayımlanmalıdır. Her yeni yayında sürüm kodu artırılmalıdır.

## Kaynak kodu ve derleme

Özgün proje [NuvioTV](https://github.com/NuvioMedia/NuvioTV), GPL-3.0. Bu depodaki değişiklikler aynı lisansla sunulur. İlk sürümün temel commit'i `29184842c62eedffd60082ff250f060303b7492e`.

NuvioTV kaynaklarını bu commit'te açıp `git apply ManualDub.patch` çalıştır. Ardından `python verify-feature.py` ile kaynak kontrollerini yap. JDK 21, Android SDK ve projenin Gradle wrapper'ını kullan. `local.properties` içinde Nuvio sunucu adresi ve yayımlanabilir istemci anahtarı için `NUVIO_SUPABASE_URL` ve `NUVIO_SUPABASE_ANON_KEY` alanlarını yapılandır. İmzalama için kendi anahtarını ve `NUVIO_RELEASE_STORE_FILE`, `NUVIO_RELEASE_KEY_ALIAS`, `NUVIO_RELEASE_STORE_PASSWORD`, `NUVIO_RELEASE_KEY_PASSWORD` ortam değişkenlerini kullan. Derleme görevi `./gradlew :app:assembleFullRelease`. Kaynak kontrolü, cihazdaki ses ve senkron testlerinin yerine geçmez.
