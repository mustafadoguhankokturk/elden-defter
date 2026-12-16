# Elden defter — Claude için çalışma notu

Bu repo ile çalışmaya başlamadan önce **docs/DEVIR.md** dosyasını baştan sona oku. Mimari, veri modeli, şifreleme, Firebase kuralları, testler ve bilinen sorunlar orada.

## Kısaca

- Tek dosyalık PWA: bütün uygulama `index.html` içinde (HTML + CSS + JS, framework yok, build adımı yok).
- Barındırma: GitHub Pages (repo kökü yayınlanır). Push = yayın.
- Eşitleme: Firebase Realtime Database (ücretsiz Spark planı), SDK yok, REST + EventSource.
- Her şey uçtan uca şifreli: sunucu sahibi bile kayıtları okuyamaz. Bu bilinçli bir tasarım; bozma.
- Kullanıcılar teknolojiyle arası iyi olmayan müteahhitler. Arayüz Türkçe, sade, büyük yazılı. "En az bilen kişi bile anlasın" ilkesi.

## Kurallar

1. **Her yayında `sw.js` ilk satırındaki `C` sabitini bir artır** (`elden-defter-vNN`). Artırmazsan telefonlar eski sürümde kalabilir.
2. Değişiklikten sonra `tests/run.sh` çalıştır, hepsi geçmeden push etme. Testler sahte Firebase (tests/mock-rtdb.js) kullanır; gerçek veritabanına dokunmaz.
3. Gerçek banka ekstresi, gerçek kişi verisi, gerçek şifre asla repoya girmez. `tests/fixtures/` içindekiler uydurma verilerdir.
4. Şifreleme ve erişim mantığını (deriveAcc, makeAccess, changePw, login, Firebase kuralları) değiştirirsen eski şifrelerin çalışmaya devam ettiğini test et; aksi halde kullanıcıların kayıtlarına erişim kalıcı olarak kaybolur.
5. Arayüz metinleri Türkçe, emoji yok, teknik terim yok.
6. Doğal dil ayrıştırıcıyı (`parse`) değiştirdikten sonra docs/DEVIR.md'deki örnek cümle listesini tarayıcıda `parse(...)` ile tekrar dene.
