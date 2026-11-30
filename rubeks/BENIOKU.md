# Rubeks web sitesi: yayına alma rehberi

Site tamamen statik HTML'dir. Sunucu, veritabanı ya da ücretli hosting gerekmez.
Önerilen ücretsiz yayın yeri: **GitHub Pages** (ücretsiz, HTTPS dahil, süre sınırı yok).

---

## 1. Durum

Alan adı, telefon, WhatsApp, e-posta, adres ve harita bilgileri yerleştirildi. Site yayına hazırdır.
Eksik olan tek şey makine fotoğraflarıdır ("Fotoğraf eklenecek" kutuları).

Bilgi değiştirmek gerekirse: `build.py` en üstteki AYARLAR bölümünü düzenleyip
`python3 build.py` çalıştırın; Türkçe ve İngilizce bütün sayfalar yeniden üretilir.

**Fotoğraflar:** `img/` klasörüne `.jpg`/`.webp`, en fazla 1600 px genişlik, ~200 KB altı.
Dosya adı Türkçe karaktersiz ve anlamlı olsun (ör. `silikon-ekstruder-hatti.jpg`).

**İngilizce sürüm** `en/` klasöründedir (`rubeksmakina.com/en/`). Her sayfa diğer dildeki
karşılığına `hreflang` ile bağlıdır; Google yurt dışındaki kullanıcıya İngilizce sayfayı gösterir.

## 2. GitHub Pages'te yayınlama (komut satırı gerekmez)

1. https://github.com adresinden ücretsiz hesap açın.
2. Sağ üstte **+ → New repository**. Ad: `rubeks-web`. **Public** seçin, oluşturun.
3. Açılan sayfada **uploading an existing file** bağlantısına tıklayın.
   Bu klasörün **içindeki** tüm dosya ve klasörleri sürükleyip bırakın
   (`index.html` en üst seviyede olmalı). **Commit changes** deyin.
4. Repo içinde **Settings → Pages**: Source = *Deploy from a branch*, Branch = `main` / `(root)` → **Save**.
5. Aynı sayfada **Custom domain** alanına `www.rubeksmakina.com` yazın, kaydedin.
   (`CNAME` dosyası zaten hazır.)

## 3. GoDaddy DNS ayarı

GoDaddy → **Alan Adlarım → rubeksmakina.com → DNS**. Eski hosting kayıtlarını silip şunları ekleyin:

| Tür | Ad | Değer |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | `KULLANICIADINIZ.github.io` |

E-postanız GoDaddy/Google/Microsoft üzerindeyse **MX ve TXT kayıtlarına dokunmayın.**

DNS 1–24 saat içinde yayılır. Sonra GitHub **Settings → Pages**'te **Enforce HTTPS** kutusunu işaretleyin.

## 4. Teklif formunu etkinleştirme

Form ücretsiz FormSubmit hizmetiyle çalışır, hesap gerekmez. Site yayına girince formu
bir kez kendiniz doldurun; `info@rubeksmakina.com` adresinize gelen **onay e-postasındaki** bağlantıya tıklayın.
Bundan sonra tüm talepler e-postanıza tablo halinde gelir.

## 5. Google'da çıkmak için (yayından sonra mutlaka yapın)

1. **Google Search Console** (search.google.com/search-console): *Alan* mülkü olarak
   `rubeksmakina.com` ekleyin. Verdiği TXT kaydını GoDaddy DNS'e ekleyin → Doğrula.
2. Search Console → **Site haritaları** → `sitemap.xml` gönderin.
3. **URL denetimi** ile ana sayfa ve ürünler sayfası için "Dizine eklenmeyi iste".
4. **Google İşletme Profili**: İşletmeniz Haritalar'da zaten kayıtlı. business.google.com'a girip web sitesi alanını `https://www.rubeksmakina.com` olarak güncelleyin, adres ve telefonun sitedekiyle birebir aynı olduğundan emin olun. Ayrıca kontrol edin: adres, telefon, çalışma saatleri,
   fabrika ve makine fotoğrafları, web sitesi adresi. "Kauçuk makinesi" gibi yerel aramalarda
   ve Haritalar'da çıkmanın en etkili yolu budur.
5. **Bing Webmaster Tools**'a Search Console'dan içe aktararak ekleyin (2 dakika).
6. İleride sosyal medya hesabı açarsanız `build.py` içindeki `SAMEAS` listesine ekleyin.
7. Sektör rehberlerine (ör. ticaret odası, OSB, sektör dernekleri) aynı ad-adres-telefonla kayıt olun.

## Sitede hazır olan SEO altyapısı

- Her sayfada özgün `title`, `description`, `canonical`
- Open Graph / Twitter kartları (WhatsApp/LinkedIn paylaşım görseli: `img/og-gorsel.jpg`)
- Schema.org yapılandırılmış veri: Organization + LocalBusiness, WebSite, Product listesi,
  Service listesi, FAQPage, BreadcrumbList, ContactPage, AboutPage
- `sitemap.xml`, `robots.txt`, özel `404.html`, favicon ve uygulama simgeleri
- Anlamsal HTML (tek H1, sıralı başlıklar), alt metinler, mobil uyum, hızlı yükleme (çerçeve yok)
- Erişilebilirlik: klavye odak, "içeriğe geç" bağlantısı, azaltılmış hareket desteği

## Dosya yapısı

```
index.html          Ana sayfa (Türkçe)
en/                 İngilizce sürüm (index, products, services, about, contact, privacy, thank-you)
urunler.html        Makineler (her biri #bağlantı ile)
hizmetler.html      Kurulum, servis, yedek parça, revizyon
hakkimizda.html     Firma
iletisim.html       İletişim + teklif formu + harita
kvkk.html           KVKK aydınlatma metni (taslak, hukukçuya kontrol ettirin)
tesekkurler.html    Form sonrası sayfa (dizine kapalı)
404.html            Bulunamayan sayfa
css/style.css       Tüm stil
js/main.js          Mobil menü, form ön seçimi
img/                Logo (siyah/beyaz), simgeler, sosyal paylaşım görseli
sitemap.xml, robots.txt, site.webmanifest, CNAME, favicon.ico
build.py            Sayfaları yeniden üreten betik (isteğe bağlı)
```
