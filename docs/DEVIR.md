# Elden defter — devir notu

Bu belge, uygulamayı ilk kez görecek bir geliştiricinin (ya da Claude'un) hiçbir şey sormadan çalışmaya başlayabilmesi için yazıldı. Önce "Kendi kopyanı kur" bölümünü uygula, sonra mimariye geç.

---

## 1. Uygulama ne yapıyor

Şantiyede elden verilen ve alınan parayı WhatsApp'a mesaj yazar gibi tek cümleyle kaydeden bir telefon uygulaması. Kullanıcılar müteahhit ve inşaat mühendisleri.

- **Kayıt:** "Ahmet ustaya 15 bin verdim Kartal şantiye" yazılır ya da "Söyle" düğmesiyle söylenir. Uygulama kişiyi, tutarı, yönü (verildi/alındı), şantiyeyi, ödeme şeklini çıkarır, kart halinde gösterir, tek dokunuşla kaydedilir. Kaydettikten sonra 7 saniye "Geri al" çıkar.
- **İş anlaşmaları:** "Ahmet ustaya tuğla işi için 300 bin vereceğim" (gelecek zaman) bir iş açar. Sonraki ödemeler işe bağlanır, kalan tutar düşer.
- **Çek / senet:** "betoncuya 200 bin çek verdim vadesi 15 şubat". Vadesi yaklaşanlar ana ekranda çıkar, "ödendi/tahsil edildi" işaretlenir.
- **Kasa sayımı:** "kasada 87 bin var". Nakit giriş-çıkışlar kasaya eklenir, sayımla fark gösterilir.
- **Kart / banka:** "İş Bankası kartından 5 bin çektim". Kredi kartı ekstresi ve banka hesap dökümü (PDF, Excel, CSV) yüklenince satırlar okunur, elle girilmiş kayıtlarla eşleştirilir, eksikler eklenir.
- **Raporlar:** Bugün / bu hafta / bu ay / geçen ay / bu yıl / tüm zamanlar / tarih aralığı. Kişi ve şantiye bazında toplamlar. Excel dosyası (kütüphanesiz üretilen .xlsx) ya da WhatsApp'a yazılı özet. Dosya paylaşamayan Android telefonlarda şifreli rapor linki.
- **İsim hatası toleransı:** "ahmt abi" → "Ahmet Abi", "kartl" → "Kartal".
- **Şifre ve cihazlar:** Her kişinin ayrı defteri ve kendi şifresi var. Bir şifre en fazla 3 cihazda çalışır. Şifre değiştirilebilir, "Şifremi göster", "Kendime mail at".
- **Menü:** ekstre yükleme, telefona ekleme tarifi, nasıl kullanılır, şifre ve cihazlar, yedek al / geri yükle, çıkış.

## 2. Dosyalar

| Dosya | Ne |
|---|---|
| `index.html` | Bütün uygulama (≈1900 satır). HTML iskeleti, CSS, tek bir `<script>` bloğu. |
| `sw.js` | Service worker. Önce ağdan (`cache:'no-store'`), olmazsa önbellekten. İlk satırdaki `C` sabiti önbellek adı: **her yayında artır**. |
| `manifest.webmanifest` | PWA bilgileri (ad, ikonlar, renk). |
| `icon-*.png`, `apple-touch-icon.png` | İkonlar. |
| `lib/pdf.min.mjs`, `lib/pdf.worker.min.mjs` | pdf.js 6.2.108 legacy build (Apache 2.0, lisans `lib/LICENSE-pdfjs.txt`). Sadece ekstre yüklenince dinamik `import()` ile yüklenir. |
| `firebase.rules.json` | Firebase Realtime Database güvenlik kuralları. Konsola elle yapıştırılır. |
| `tests/` | Playwright testleri, sahte Firebase (`mock-rtdb.js`), uydurma ekstre dosyaları (`fixtures/`), `run.sh`. |
| `CLAUDE.md` | Claude için kısa kurallar. |

Build yok, paket yok. Dosyayı düzenle, push et, GitHub Pages yayınlar.

## 3. Kendi kopyanı kur (devralan kişi için)

Uygulamayı kendine ait yapmak için kendi GitHub'ın ve kendi Firebase'in olmalı. Böylece veriler ve kontrol tamamen sende olur.

### 3.1 GitHub Pages
1. Bu klasördeki her şeyi kendi GitHub hesabında yeni bir repoya koy (ya da repoyu fork'la). Repo **public** olmalı (ücretsiz Pages için).
2. Repo → Settings → Pages → Source: "Deploy from a branch", Branch: `main`, klasör `/ (root)`.
3. 1-2 dakika sonra adres: `https://KULLANICIADI.github.io/REPOADI/`

### 3.2 Firebase (ücretsiz, kredi kartı gerekmez)
1. https://console.firebase.google.com → Proje oluştur (Analytics gerekmez).
2. Build → Realtime Database → Create database. Konum: `europe-west1` (Belçika). "Locked mode" ile başla.
3. Rules sekmesine `firebase.rules.json` içeriğini yapıştır → Publish.
4. Veritabanı adresini kopyala (ör. `https://PROJE-default-rtdb.europe-west1.firebasedatabase.app`).
5. `index.html` içinde `const DB=` satırını bul (sync bölümünün başı), sondaki adresi kendi adresinle değiştir.
6. `sw.js` içindeki `C` sabitini artır, commit, push.

Spark planı ücret kesmez, limit dolarsa durur: 1 GB veri, ayda 10 GB indirme, 100 eşzamanlı bağlantı. Birkaç kişilik kullanım için fazlasıyla yeter.

### 3.3 Defter kur ve eski kayıtları taşı
1. `https://.../REPOADI/#kur` aç, her satıra bir kişi yaz, "Defterleri oluştur". Çıkan şifreler **sadece o an** görünür; "WhatsApp'tan gönder" ile sahibine gönder.
2. Eski uygulamadaki kayıtları taşımak için: eski uygulamada Menü → **Yedek al** (JSON dosyası iner/paylaşılır). Yeni uygulamada şifreyle gir → Menü → **Yedeği geri yükle** → dosyayı seç. Kayıtlar, işler ve kasa sayımları yeni deftere eklenir ve eşitlenir. Aynı kayıt iki kez eklenmez (id ile kontrol).
3. Yedek dosyası **şifresizdir** (düz JSON). Kimseyle paylaşma, işin bitince sil.

### 3.4 Kişiselleştirme
- Uygulama adı / renk: `manifest.webmanifest` (`name`, `short_name`, `theme_color`), `index.html` içindeki `<title>` ve başlıktaki "Elden defter" yazıları, CSS başındaki `:root` renk değişkenleri.
- İkonlar: aynı boyutlarda PNG ile değiştir.
- Şifre kelimeleri: `WORDS` dizisi (`genPw` fonksiyonunun üstü). Değiştirmek eski şifreleri bozmaz.

## 4. Mimari

### 4.1 Genel akış
```
boot()
 ├─ #rapor=<id>.<anahtar>  → showReport()   (paylaşılan şifreli rapor görüntüleyici)
 ├─ #kur                   → kurulum ekranı (defter + şifre üretir)
 ├─ #gir=<şifre>           → login(şifre)   (iPhone Safari'de önce "ana ekrana ekle" ekranı)
 ├─ kayıtlı oturum (localStorage) → start(oturum)
 └─ yoksa                  → şifre ekranı (gate)
start() → yerel kayıtları yükle → render() → connect() (EventSource) → flush() → checkAccess()
```

### 4.2 Durum (state)
`index.html` içinde global değişkenler (≈ satır 545–560):
- `S` — oturum: `{lid, raw, aid, ilk, pw, key}`. `lid` defter kimliği, `raw` defter anahtarı (base64), `aid` erişim kimliği, `key` AES-GCM CryptoKey, `pw` bu cihazda görünür şifre.
- `recs` (Map) kayıtlar, `isler` (Map) iş anlaşmaları, `kasalar` (Map) kasa sayımları, `uyeler` (eski sürümden kalma, kullanılmıyor).
- Görünüm bayrakları: `tab` ('bugun' | 'isler' | 'kisiler' | 'rapor'), `det`, `tablo`, `ekstre`, `yardim`, `menu`, `cihazlar`, `pwShow`, `jobDet`, `per` (rapor aralığı), `rmArm` (iki dokunuşlu onay), `mailAsk`.
- `render()` tek fonksiyon; bayraklara göre `#view` içine HTML string basar. Olaylar `#view` üzerinde tek click dinleyicisiyle `data-a="..."` eylemlerine dağıtılır (`/* events */` bölümü, `act==='...'` dalları).

### 4.3 Kayıt şekilleri
```js
// Kayıt (recs)
{id, tarih:'YYYY-MM-DD', kisi, tutar:Number, para:'TL'|'USD'|'EUR', yon:'o'(verildi)|'i'(alındı),
 odeme:'Nakit'|'Havale/EFT'|'Çek'|'Senet'|'Kart'|..., santiye, not, ham:(yazılan cümle),
 ts, guncel, isId:(bağlı iş id'si veya ''),
 vade?, durum?:'bekliyor'|'tamam',      // çek/senet
 kart?, ekstreKey?}                     // kart harcaması / ekstreden gelen
// İş (isler)
{id:'j…', ad, kisi, yon, toplam, para, santiye, tarih, ham, ts, kapali:Boolean}
// Kasa sayımı (kasalar)
{id:'k…', ts, tarih, tutar, para, defter:(sayım anındaki hesaplanan bakiye veya null)}
```

### 4.4 Doğal dil ayrıştırıcı
`parse(metin, bilinenler)` (≈ satır 426). Bilinenler: `{kisi:[...], santiye:[...]}` (daha önce kullanılan adlar). Döndürdüğü: `{tutar, para, yon, kisi, santiye, odeme, kart, tarih, vade, gelecek, kasa, not, ad}`.

Sıra: tarih/vade sözcükleri → etiket sayıları (`2970 parsel`, `3 numaralı daire` tutar sayılmaz, parsel/ada/blok şantiye olur) → tutar (`readAmount`: rakam, "15 bin", "1,5 milyon", "on beş bin"; birden çok sayı varsa yanında bin/milyon/TL olan seçilir) → banka/kart adı → ödeme şekli → fiil (`verbDir`, `futDir`: verdim/aldım/geldi/ödendi, -acağım/-eceğim = iş anlaşması) → kasa → şantiye → kişi (ek analizi: "-ya/-ye" verildi, "-dan/-den" alındı; unvanlar usta, abi, bey...).

`fillFromText()` sonucu forma doldurur, `fuzzyPick` ile bilinen adlara yakın yazımları düzeltir (Damerau-Levenshtein, kelime başına sınır: ≤3 harf 0, ≤6 harf 1, üstü 2).

Değişiklikten sonra tarayıcı konsolunda dene: `parse("2970 parsel 630 bin tl verdim",{kisi:[],santiye:[]})`. Kontrol listesi:
```
Ahmet ustaya 15 bin verdim Kartal şantiye   → 15000, o, Ahmet Usta, Kartal
Mehmet beyden 40 bin havale aldım           → 40000, i, Mehmet Bey, Havale/EFT
betoncuya 200 bin çek verdim vadesi 15 şubat→ 200000, o, Çek, vade 15 şubat
Ahmet ustaya tuğla işi için 300 bin vereceğim→ iş anlaşması
İş Bankası kartından 5 bin çektim           → Kart, İş Bankası
kasada 87 bin var                           → kasa sayımı
2970 parsel 630 bin tl verdim               → 630000, şantiye "2970 Parsel"
Ahmete 250 dolar verdim                     → 250 USD
on beş bin verdim Ahmete                    → 15000
```

### 4.5 Şifreleme ve erişim (dikkat: bozulursa veriler kaybolur)
- Şifre biçimi: `kelime-kelime-kelime-123456` (`genPw`). Girişte `normPw` (NFC, küçük harf tr, boşluk sadeleştirme).
- `deriveAcc(şifre)`: PBKDF2-SHA256, 200.000 tur, tuz `'elden-defter/erisim/v2'`, 512 bit. İlk 32 bayt → sarma anahtarı `w` (AES-GCM). Son 32 baytın SHA-256'sı (hex) → `aid` (erişim kimliği, 64 karakter).
- Defter anahtarı `raw` rastgele 32 bayt, defter kimliği `lid` rastgele 32 bayt (hex 64). `{lid, k:raw}` sarma anahtarıyla şifrelenip `/a/<aid>/w` altına yazılır.
- Her kayıt `{c, v}` (AES-GCM şifreli JSON + IV) olarak `/d/<lid>/r|j|k/<id>` altına yazılır, yanında sunucu zamanı `t`. Silme: `{del:true}`.
- Sunucuda düz metin hiçbir şey yok. Şifreyi bilmeyen (veritabanı sahibi dahil) `lid`'i de anahtarı da bulamaz.
- **Şifre kurtarma yok.** Bu bilinçli. Kurtarma için anahtarın sunucuda durması gerekir, o da sahibin verileri görebilmesi demek. Bunun yerine: "Şifremi göster" (şifre `localStorage`'da oturumla saklanır), "Kendime gönder", "Kendime mail at" (mailto ile kullanıcının kendi adresine), yedek dosyası.

### 4.6 Cihaz sınırı ve şifre değiştirme
- Her cihazın rastgele `devId`'si var (`localStorage`). Girişte `/a/<aid>/s1|s2|s3` boş olan ilk yuvaya yazılır. Kurallar bu alanları **bir kez yazılabilir** yapar; 3 yuva doluysa 4. cihaz giremez.
- `/a/<aid>/ilk = true`: şifre kurulum ekranında üretilmiş (kuran kişi de biliyor). Kullanıcıya "Yeni şifre al" önerilir (iki dokunuşla onay).
- `changePw()`: aynı `lid`/`raw` için yeni `aid` üretir, bu cihazı yeni şifrenin `s1`'ine yazar, eski `aid`'ye `x = true` yazar (iptal). Diğer cihazlar `checkAccess()` ile bunu görüp çıkış yapar. Kayıtlar kaybolmaz.
- `x` sadece `true` olarak yazılabilir; geri alınamaz.

### 4.7 Eşitleme
- `connect()`: `EventSource(DB/d/<lid>.json)`; `put` / `patch` olayları `onEv` → `applyItem` ile çözülüp Map'lere yazılır.
- Yazma: `push(tür, id)` bekleyen kuyruğa (`Q`, `localStorage`) ekler, `flush()` REST `PUT` ile gönderir. İnternet yoksa kuyrukta bekler, 15 sn'de bir dener; `online` olayında yeniden bağlanır.
- Çakışma: son yazan kazanır (kayıt düzeyinde).
- Önbellek: kayıtlar ayrıca `localStorage`'da (`ck('c')`, `ck('ci')`, `ck('ck')`), çevrimdışı açılış için.

### 4.8 Firebase yolları
```
/d/<lid>/m          şifreli defter bilgisi
/d/<lid>/r/<id>     kayıtlar          {c,v,t} veya {del:true,t}
/d/<lid>/j/<id>     iş anlaşmaları
/d/<lid>/k/<id>     kasa sayımları
/a/<aid>/w          sarılmış {lid,k}  (bir kez yazılır)
/a/<aid>/ilk        kurulumda üretildi (bir kez)
/a/<aid>/s1..s3     cihaz yuvaları    (bir kez)
/a/<aid>/x          iptal             (sadece true)
/p/<id32>           şifreli rapor anlık görüntüsü (bir kez yazılır); anahtar linkin #'den sonraki kısmında, sunucuya gitmez
```
Kurallar `firebase.rules.json` içinde. Yol uzunluk kontrolleri (64 / 32 karakter) rastgele tarama ve kök okumayı engeller.

### 4.9 Ekstre / hesap dökümü okuma
`/* ekstre */` bölümü.
- PDF: `readPdf` → pdf.js ile sayfa sayfa metin + koordinat (viewport dönüşümüyle; İş Bankası ters koordinat kullanıyor). Şifreli PDF'te şifre sorulur, saklanmaz.
- `parseDoc(pages)`: satırları y'ye göre gruplar, başlık satırını bulur (`findHeader`: TUTAR / BAKİYE / BORÇ / ALACAK sütun x konumları; başlık satırında tarih ya da tutar olmamalı), tutarı sütun konumuna göre seçer (`pickAmt`; MaxiPuan, taksit sütunları karışmasın), çok satırlı açıklamaları en yakın tarihli satıra bağlar.
- `docType`: kredi kartı ekstresi mi hesap dökümü mü. `finishEkstre` / `finishDokum`. Dökümde yön bakiye farkından çıkar; ATM, para yatırma, kendi hesaplar arası, faiz/masraf satırları ayrıca işaretlenir.
- `bankOf`: IBAN banka kodu (`IBANK` tablosu) ve işlem dışı satırlardaki banka adları.
- CSV: `parseCsvDoc`. Excel `.xlsx`: kütüphanesiz unzip (`DecompressionStream('deflate-raw')`) + XML. HTML kılığındaki `.xls`: tablo olarak okunur. Gerçek eski `.xls` (BIFF): desteklenmiyor, kullanıcıya "xlsx olarak kaydedin" denir.
- `matchEkstre`: aynı tutar + aynı yön + ödeme şekli (ekstrede Kart, dökümde Havale/EFT) + tarih farkı en çok 7 gün; birden çok aday varsa ismi tutan ve tarihi en yakın olan seçilir. Satırlar "eşleşti / eklenecek / atlanacak" olarak listelenir, kullanıcı yön/ekle/çıkar düzeltebilir. Aynı ekstre tekrar yüklenince `ekstreKey` sayesinde çift kayıt oluşmaz.
- Test edilen bankalar: İş Bankası (Maximum ekstre, hesap dökümü), Garanti BBVA (Bonus, döküm, şifreli PDF), VakıfBank, Enpara (kart, döküm), Akbank (CSV, xlsx), Yapı Kredi (xlsx). Yeni bir banka biçimi tutmazsa: önce `findHeader` ve `pickAmt`'a bak.

### 4.10 Raporlar ve dışa aktarma
- `reportText()` WhatsApp özeti; `makeXlsx()` kütüphanesiz .xlsx (kendi `zip` + `crc32`); `makeCsv()`.
- `sendExcel()`: Web Share API ile dosya paylaşımı. Samsung gibi dosya paylaşamayan Android'lerde `makeReportLink()` → rapor `/p/<id>` altına şifreli yazılır, link `#rapor=<id>.<anahtar>`; açan kişi tabloyu görür ve Excel indirir.

### 4.11 Telefona ekleme (PWA)
- Android Chrome: `beforeinstallprompt` ile "Ekle" düğmesi. Samsung Internet, WhatsApp içi tarayıcı (`; wv)`), iPhone Safari, iPhone'da Safari dışı tarayıcılar için ayrı tarif (`instText()`).
- iPhone (iOS 26 "Compact" Safari): Paylaş düğmesi ≡ / ••• menüsünün içinde. "Ana Ekrana Ekle" → aşağıdan açılan pencerede sağ üstteki "Ekle".
- **iPhone tuzağı:** ana ekrana eklenen uygulama Safari'den ayrı depolama kullanır. Safari'de girilen oturum simgede görünmez ve 3 cihaz hakkından ikisini yer. Kullanıcıya "önce ekle, şifreyi simgeden açılan uygulamada gir" denir (`#gir=` linki iPhone Safari'de önce bu ekranı gösterir).

## 5. Test

```bash
pip install playwright openpyxl
playwright install chromium
bash tests/run.sh
```
`run.sh` uygulamayı `localhost:8765`'ten, sahte Firebase'i `localhost:8790`'dan sunar. Testler `localStorage['eldenDefter.db']` ile uygulamayı sahte veritabanına yönlendirir. Ekran görüntüleri `tests/out/`'a düşer.

| Test | Kapsam |
|---|---|
| t10 | 3 cihaz girer, 4. reddedilir; başka defterin verisi görünmez; yeni şifre alınca eski şifre iptal, diğer cihaz çıkar |
| t11 | Çek vadesi, kasa sayımı ve fark, Excel indirme |
| t13, t14 | PDF ekstre okuma, eşleştirme, tekrar yüklemede çift kayıt olmaması |
| t16 | .xlsx, HTML .xls, eski .xls, CSV |
| t19 | İsim/şantiye yazım hatası toleransı |
| t20 | Şifremi göster, yeniden açılışta şifre |
| t21 | Mikrofon düğmesi, sık kişiler, geri al, Menü |
| t22 | Kendime mail at akışı |
| t23 | Tarayıcıya göre "telefona ekle" tarifi |

Sınır: WebKit (gerçek iPhone motoru) bu ortamda test edilmedi; iPhone değişikliklerini gerçek telefonda dene.

## 6. Yayın kontrol listesi
1. `bash tests/run.sh` → hata yok.
2. `sw.js` → `C` sabitini artır.
3. Commit + push. Pages 1-2 dakikada yayınlar. Açık uygulamalar bir sonraki açılışta kendiliğinden güncellenir (controllerchange ile yeniden yükleme; kullanıcı bir şey yazıyorsa beklenir).

## 7. Bilinen sınırlar ve fikirler
- Şifre kurtarma yok (bilinçli, bkz. 4.5).
- Aynı kaydı iki cihazda aynı anda düzenlemek: son yazan kazanır.
- Yedek dosyası şifresiz JSON.
- Gerçek eski `.xls` (BIFF) okunmuyor.
- `#kur` sayfası herkese açık: adresi bilen biri senin Firebase'inde boş defter açabilir (veri göremez, sadece yer kaplar). İstersen kurulumu ayrı bir gizli sayfaya taşı ya da bir kurulum parolası ekle.
- Fikirler: kişi/şantiye bazında bakiye ekranı, fotoğraflı fiş ekleme, ekip üyelerinin aynı deftere ayrı şifreyle yazması (eski sürümde `uyeler` yapısı vardı), App Store / Play Store'a koymak (Google 25 $ bir kez, Apple 99 $/yıl; PWA'yı sarmalayan TWA / Capacitor ile).
