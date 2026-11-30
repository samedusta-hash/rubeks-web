# Rubeks sitesi üretici (Türkçe + İngilizce).
# Bilgileri değiştirmek için bu dosyanın üstündeki ayarları düzenleyip
#   python3 build.py
# komutunu çalıştırın; tüm sayfalar yeniden üretilir.
import json, os, datetime

OUT = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ AYARLAR
SITE = "https://www.rubeksmakina.com"
FIRMA = "Rubeks Kauçuk Makina Sanayi"
TEL_TR = "0533 318 29 11"
TEL_EN = "+90 533 318 29 11"
TEL_LINK = "+905333182911"
WA = "905333182911"
EPOSTA = "info@rubeksmakina.com"
ADRES_SATIR = "Yiğitler Mah., C4 Sk. No:128"
ILCE, IL = "Yıldırım", "Bursa"
POSTA = "16300"
HARITA_SORGU = "Rubeks+Makina,+Yi%C4%9Fitler,+C4+Sk.+No:128,+16300+Y%C4%B1ld%C4%B1r%C4%B1m%2FBursa"
HARITA_LINK = "https://maps.google.com/?cid=11530714521400809957"
SAMEAS = []   # ör. ["https://www.linkedin.com/company/...", "https://www.instagram.com/..."]
BUGUN = datetime.date.today().isoformat()

# Sayfa anahtarı -> (Türkçe dosya, İngilizce dosya)
SAYFA = {
    "home": ("index.html", "index.html"),
    "products": ("urunler.html", "products.html"),
    "services": ("hizmetler.html", "services.html"),
    "about": ("hakkimizda.html", "about.html"),
    "contact": ("iletisim.html", "contact.html"),
    "privacy": ("kvkk.html", "privacy.html"),
    "thanks": ("tesekkurler.html", "thank-you.html"),
}

def dosya(key, dil):
    return SAYFA[key][0 if dil == "tr" else 1]

def url(key, dil):
    f = dosya(key, dil)
    yol = "" if f == "index.html" else f
    return f"{SITE}/{yol}" if dil == "tr" else f"{SITE}/en/{yol}"

def rel(key, dil):
    f = dosya(key, dil)
    return "./" if f == "index.html" else f

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"

# ================================================================== ÜRÜNLER
URUNLER = [
    dict(ikon="ekstruder",
         tr=dict(id="kaucuk-ekstruder-hatti", ad="Kauçuk ekstrüder ve hattı",
                 kisa="Profil, hortum, fitil ve conta üretimi için soğuk beslemeli kauçuk ekstrüderleri ve komple hatlar.",
                 etiket=["Soğuk beslemeli ekstrüder", "Pin barrel seçeneği", "Anahtar teslim komple hat"],
                 uzun="Kauçuk ekstrüderlerimiz karışımı sürekli bir profil, hortum ya da fitil haline getirir. Vida geometrisi ve L/D oranı ürününüzün kesitine ve hat hızınıza göre belirlenir. İstenirse ekstrüderi kafa, pişirme fırını, soğutma, çekici ve otomatik kesme ile birlikte komple hat olarak teslim ederiz.",
                 ozellik=[("Vida çapı", "Ø 30 – 300 mm"),
                          ("Besleme", "Soğuk besleme, besleme merdanesi"), ("Isı kontrolü", "Bölgesel su termoregülatörü"),
                          ("Hat kapsamı", "Ekstrüder, kafa, fırın, soğutma, çekici, kesme")]),
         en=dict(id="rubber-extruder-line", ad="Rubber extruders and lines",
                 kisa="Cold-feed rubber extruders and complete lines for profiles, hoses, seals and gaskets.",
                 etiket=["Cold-feed extruder", "Pin barrel option", "Turnkey complete line"],
                 uzun="Our rubber extruders turn compound into a continuous profile, hose or seal. Screw geometry and L/D ratio are chosen for your cross-section and line speed. On request we deliver the extruder as a complete line with head, curing oven, cooling, haul-off and automatic cutter.",
                 ozellik=[("Screw diameter", "Ø 30 – 300 mm"),
                          ("Feeding", "Cold feed with feed roller"), ("Temperature control", "Zoned water temperature control units"),
                          ("Line scope", "Extruder, head, oven, cooling, haul-off, cutter")])),
    dict(ikon="silikon",
         tr=dict(id="silikon-ekstruder-hatti", ad="Silikon ekstrüder ve hattı",
                 kisa="Silikon hortum, profil, conta ve kablo için silikona özel ekstrüderler ve hatlar.",
                 etiket=["Silikona uygun vida tasarımı", "Su soğutmalı kovan", "Hortum ve profil hatları"],
                 uzun="Silikon, kauçuktan farklı bir işleme davranışına sahiptir: düşük sıcaklıkta, erken pişmeye karşı kontrollü işlenmesi gerekir. Silikon ekstrüderlerimiz bu nedenle silikona özel vida geometrisi ve su soğutmalı kovanla üretilir. Gıda, beyaz eşya, otomotiv ve teknik uygulamalar için komple hat kurulumu yapıyoruz.",
                 ozellik=[("Vida çapı", "Ø 30 – 300 mm"),
                          ("Soğutma", "Su soğutmalı vida ve kovan"), ("Uygulama", "Hortum, profil, conta, kablo"),
                          ("Hat kapsamı", "Ekstrüder, kafa, pişirme fırını, kesme / sarma")]),
         en=dict(id="silicone-extruder-line", ad="Silicone extruders and lines",
                 kisa="Extruders and lines designed for silicone hoses, profiles, gaskets and cables.",
                 etiket=["Silicone-specific screw design", "Water-cooled barrel", "Hose and profile lines"],
                 uzun="Silicone behaves differently from rubber: it must be processed at low temperature with tight control against scorch. Our silicone extruders therefore use a silicone-specific screw geometry and a water-cooled barrel. We install complete lines for food-grade, appliance, automotive and technical applications.",
                 ozellik=[("Screw diameter", "Ø 30 – 300 mm"),
                          ("Cooling", "Water-cooled screw and barrel"), ("Applications", "Hoses, profiles, gaskets, cables"),
                          ("Line scope", "Extruder, head, curing oven, cutting / winding")])),
    dict(ikon="kafa",
         tr=dict(id="t-kafa-duz-kafa", ad="T-kafa ve düz kafa",
                 kisa="Kaplama, hortum ve profil üretimi için ekstrüder kafaları; mevcut ekstrüderinize uyumlu üretim.",
                 etiket=["T-kafa (çapraz kafa)", "Düz kafa", "Farklı marka ekstrüderlere uyum"],
                 uzun="T-kafa, malzemeyi ekstrüder eksenine dik yönde çıkararak kablo, takviyeli hortum ve tel üzerine kaplama yapılmasını sağlar. Düz kafa ise profil, fitil ve düz hortum üretiminde kullanılır. Kafalarımızı yeni hatlar için ya da mevcut ekstrüderinizin bağlantı ölçülerine göre üretiyoruz.",
                 ozellik=[("Tipler", "T-kafa (çapraz), düz kafa"), ("Bağlantı", "Ekstrüderinizin flanş ölçüsüne göre"),
                          ("Isıtma / soğutma", "Su kanallı gövde"), ("Kalıp", "Kalıp ve memeye uygun yuva")]),
         en=dict(id="t-head-straight-head", ad="T-heads and straight heads",
                 kisa="Extruder heads for coating, hose and profile production, built to fit your existing extruder.",
                 etiket=["T-head (crosshead)", "Straight head", "Fits other extruder brands"],
                 uzun="A T-head (crosshead) delivers material at a right angle to the extruder axis, so it can coat cables, reinforced hoses and wire. A straight head is used for profiles, seals and plain hoses. We build heads for new lines or to the flange dimensions of your existing extruder.",
                 ozellik=[("Types", "T-head (crosshead), straight head"), ("Connection", "To your extruder's flange dimensions"),
                          ("Heating / cooling", "Water-channelled body"), ("Dies", "Seat for your die and mandrel")])),
    dict(ikon="vida",
         tr=dict(id="vida-kovan", ad="Vida ve kovan",
                 kisa="Kauçuk ve silikon ekstrüderleri için yeni vida ve kovan imalatı, aşınmış vida-kovan yenileme.",
                 etiket=["Ölçüye ya da numuneye göre imalat", "Nitrürlü yüzey", "Tüm ekstrüder markaları"],
                 uzun="Aşınmış vida ve kovan; düşen kapasite, artan ısı ve dalgalı ürün ölçüsü olarak geri döner. Teknik resminize ya da mevcut parçanızdan ölçü alarak yeni vida ve kovan üretiyoruz. Farklı marka ekstrüderler için de çalışıyoruz.",
                 ozellik=[("Çap aralığı", "Ø 30 – 300 mm"),
                          ("Yüzey", "Nitrürlü, taşlanmış"), ("Üretim", "Teknik resme ya da numuneye göre"),
                          ("Uyumluluk", "Tüm kauçuk ve silikon ekstrüderleri")]),
         en=dict(id="screw-barrel", ad="Screws and barrels",
                 kisa="New screws and barrels for rubber and silicone extruders, and replacement of worn sets.",
                 etiket=["Made to drawing or sample", "Nitrided surface", "All extruder brands"],
                 uzun="A worn screw and barrel shows up as lower output, higher melt temperature and unstable product dimensions. We manufacture new screws and barrels from your drawing or by measuring your existing parts, for extruders of any brand.",
                 ozellik=[("Diameter range", "Ø 30 – 300 mm"),
                          ("Surface", "Nitrided and ground"), ("Production", "To drawing or sample"),
                          ("Compatibility", "All rubber and silicone extruders")])),
    dict(ikon="kesme",
         tr=dict(id="otomatik-kesme-makinesi", ad="Otomatik kesme makinesi",
                 kisa="Hat hızına senkron çalışan, profil ve hortumu ayarlanan boyda kesen otomatik kesme makineleri.",
                 etiket=["Servo kontrollü boy ayarı", "Hat hızına senkron", "Adet sayacı"],
                 uzun="Otomatik kesme makinemiz, hattan gelen profil ya da hortumu operatörsüz olarak istediğiniz boyda keser. Kesim boyu ve adet dokunmatik ekrandan girilir; makine hat hızını takip ederek boy hassasiyetini korur. Hat sonuna ya da bağımsız olarak çalışabilir.",
                 ozellik=[("Boy ayarı", "Servo motor, dokunmatik ekran"),
                          ("Senkronizasyon", "Hat hızına göre otomatik"), ("Ürün", "Profil, fitil, hortum")]),
         en=dict(id="automatic-cutting-machine", ad="Automatic cutting machines",
                 kisa="Line-synchronised machines that cut profiles and hoses to a set length automatically.",
                 etiket=["Servo-controlled length setting", "Synchronised to line speed", "Piece counter"],
                 uzun="Our automatic cutter cuts the profile or hose coming off the line to the length you set, without an operator. Length and quantity are entered on the touchscreen, and the machine follows line speed to hold length accuracy. It can run at the end of a line or stand-alone.",
                 ozellik=[("Length setting", "Servo motor, touchscreen"),
                          ("Synchronisation", "Automatic, follows line speed"), ("Products", "Profiles, seals, hoses")])),
    dict(ikon="firin",
         tr=dict(id="pisirme-firini", ad="Pişirme fırını",
                 kisa="Ekstrüde kauçuk ve silikon ürünlerin hat üzerinde sürekli pişirilmesi (vulkanizasyonu) için tünel fırınlar.",
                 etiket=["Sıcak hava ve infrared ısıtma", "Bölgesel sıcaklık kontrolü", "Konveyör hız ayarı"],
                 uzun="Pişirme fırınlarımız, ekstrüderden çıkan profil ve hortumun hat üzerinde durmadan vulkanize edilmesini sağlar. Fırın boyu ve ısıtma gücü ürününüzün kesitine, karışımınıza ve hat hızınıza göre hesaplanır. Sıcaklık bölge bölge kontrol edilir.",
                 ozellik=[("Isıtma tipi", "Sıcak hava ve infrared"), ("Fırın boyu", "Ürüne ve hat hızına göre"),
                          ("Sıcaklık kontrolü", "Bölgesel"), ("Taşıma", "Hız ayarlı konveyör"),
                          ("Uygulama", "Kauçuk ve silikon profil, hortum")]),
         en=dict(id="curing-oven", ad="Curing ovens",
                 kisa="Tunnel ovens for continuous in-line curing (vulcanisation) of extruded rubber and silicone.",
                 etiket=["Hot air and infrared heating", "Zoned temperature control", "Adjustable conveyor speed"],
                 uzun="Our curing ovens vulcanise the profile or hose coming off the extruder without stopping the line. Oven length and heating power are calculated from your cross-section, compound and line speed, and temperature is controlled zone by zone.",
                 ozellik=[("Heating type", "Hot air and infrared"), ("Oven length", "Sized to product and line speed"),
                          ("Temperature control", "Zoned"), ("Conveying", "Variable-speed conveyor"),
                          ("Applications", "Rubber and silicone profiles, hoses")])),
]

# ================================================================== METİNLER
T = {
 "tr": dict(
    lang="tr", locale="tr_TR", P="", diger="en", diger_ad="EN", diger_aria="English version",
    atla="İçeriğe geç", menu_ac="Menüyü aç", menu_kapat="Menüyü kapat", anamenu="Ana menü",
    menu=[("products", "Ürünler"), ("services", "Hizmetler"), ("about", "Hakkımızda"), ("contact", "İletişim")],
    teklif="Teklif isteyin", anasayfa="Ana sayfa", sayfa_yolu="Sayfa yolu", tel=TEL_TR,
    logo_alt="Rubeks Kauçuk Makina Sanayi", logo_aria="Rubeks ana sayfa",
    alt_metin="Kauçuk ve silikon ekstrüder hatları, T-kafa ve düz kafa, vida ve kovan, otomatik kesme makinesi ve pişirme fırını. Tasarım, imalat, kurulum ve servis tek çatı altında.",
    alt_sayfalar="Sayfalar", alt_iletisim="İletişim", haklar="Tüm hakları saklıdır.", gizlilik="KVKK aydınlatma metni",
    wa_aria="WhatsApp ile yazın",
    # ana sayfa
    home_title="Rubeks Makina | Kauçuk ve Silikon Ekstrüder Hattı, T-Kafa, Vida Kovan",
    home_desc="Rubeks Makina; kauçuk ve silikon ekstrüder hatları, T-kafa ve düz kafa, vida-kovan, otomatik kesme makinesi ve pişirme fırını üretir. Teklif isteyin.",
    hero_h1="Kauçuk ve silikon ekstrüder hatları",
    hero_p="30 yıllık deneyimle; ekstrüderden kafaya, pişirme fırınından otomatik kesmeye kadar profil ve hortum hattınızın makinelerini tasarlıyor, kendi atölyemizde üretiyor ve tesisinizde kuruyoruz.",
    hero_ikinci="Makineleri inceleyin", cizim_not="Ekstrüzyon hattı, yandan görünüş. Çizim temsilidir.",
    cizim_baslik="Kauçuk ekstrüzyon hattının teknik çizimi",
    cizim=["Motor ve redüktör", "Ekstrüder", "T-kafa / düz kafa", "Pişirme fırını", "Otomatik kesme", "Ürün"],
    mak_h2="Ürettiğimiz makineler",
    mak_p="Bir ekstrüzyon hattının her parçasını üretiyoruz: ekstrüder, kafa, vida-kovan, pişirme fırını ve kesme. Tek makine olarak ya da komple hat olarak teslim ediyoruz.",
    neden_h2="Neden Rubeks",
    neden_p="Bir hat yıllarca çalışacak. Seçerken bakılması gerekenler: üretimi bilen bir ekip, teslimden sonra da ulaşılabilen bir üretici ve hızlı gelen parça.",
    nedenler=[("Kendi atölyemizde imalat", "Tasarım, talaşlı imalat, montaj ve test aynı çatı altında yapılır; teslim süresi ve kalite kontrolü bizdedir."),
              ("Ürününüze göre mühendislik", "Vida geometrisi, kafa ve fırın boyu katalogdan değil; profilinizin kesitinden, karışımınızdan ve hat hızınızdan yola çıkılarak belirlenir."),
              ("Komple hat, tek muhatap", "Ekstrüder, kafa, fırın ve kesme birbirine uyumlu tasarlanır. Hattın tamamından tek firma sorumludur."),
              ("Hızlı parça ve servis", "Vida, kovan ve kafa parçaları atölyemizde üretilir; arıza durumunda muhatabınız doğrudan üreticidir.")],
    surec_h2="Bir projenin aşamaları", surec_p="İlk görüşmeden servise kadar her adımda aynı ekiple çalışırsınız.",
    surec=[("İhtiyaç analizi", "Profilinizi, karışımınızı ve hedef hat hızınızı birlikte inceleriz."),
           ("Tasarım", "Hat yerleşimi ve makine ölçüleri çizilir, teklifle birlikte sunulur."),
           ("İmalat ve test", "Makineler atölyemizde üretilir ve teslim öncesi çalıştırılarak test edilir."),
           ("Kurulum", "Tesisinizde montaj, devreye alma ve operatör eğitimi yapılır."),
           ("Servis", "Periyodik bakım, yedek parça ve teknik destek sağlanır.")],
    sektor_h2="Çalıştığımız sektörler", sektor_p="Hatlarımızda üretilen profil ve hortumlar pek çok sektörde kullanılıyor.",
    sektorler=[("Otomotiv", "Kapı ve cam fitili, hortum"), ("Beyaz eşya", "Kapı contası, silikon hortum"),
               ("İnşaat ve pencere", "PVC ve alüminyum doğrama contası"), ("Kablo", "Kauçuk ve silikon kaplama"),
               ("Gıda ve medikal", "Silikon hortum ve conta"), ("Teknik kauçuk", "Endüstriyel profil ve hortum")],
    sss_h2="Sık sorulan sorular", sss_p="Aradığınız cevap burada yoksa bize doğrudan yazın.",
    sss=[("Hangi makineleri üretiyorsunuz?", "Kauçuk ve silikon ekstrüderler ve komple hatlar, T-kafa ve düz kafa, vida ve kovan, otomatik kesme makinesi ve pişirme fırını üretiyoruz."),
         ("Kauçuk ve silikon ekstrüder arasındaki fark nedir?", "Silikon düşük sıcaklıkta işlenmesi gereken bir malzemedir. Silikon ekstrüderlerinde vida geometrisi farklıdır ve vida ile kovan su ile soğutulur."),
         ("Başka marka ekstrüder için vida-kovan ya da kafa yapıyor musunuz?", "Evet. Teknik resminize ya da mevcut parçanızdan ölçü alarak farklı marka ekstrüderler için vida, kovan ve kafa üretiyoruz."),
         ("Komple hat kurulumu yapıyor musunuz?", "Evet. Ekstrüder, kafa, pişirme fırını, soğutma, çekici ve otomatik kesmeden oluşan hattı tesisinizde kurar, devreye alır ve operatör eğitimi veririz."),
         ("Yurt dışına makine gönderiyor musunuz?", "Evet, yurt dışı projeler için de teklif veriyoruz. Teslim şekli ve kurulum programı projeye göre planlanır.")],
    cagri_h2="Projenizi konuşalım", cagri_p="Ürününüzü ve hat hızınızı anlatın, size uygun makine ve fiyat teklifini hazırlayalım.",
    # ürünler
    urun_title="Kauçuk ve Silikon Ekstrüder, T-Kafa, Vida Kovan, Kesme, Fırın | Rubeks Makina",
    urun_desc="Kauçuk ve silikon ekstrüder hatları, T-kafa ve düz kafa, vida ve kovan, otomatik kesme makinesi ve pişirme fırını. Teknik özellikler ve teklif.",
    urun_h1="Makinelerimiz",
    urun_p="Ekstrüzyon hattınızın her parçası için ürettiğimiz makineler. Ölçüler ve kapasiteler projeye göre belirlenir; aşağıdaki değerler örnek aralıklardır.",
    foto="Fotoğraf eklenecek", ozellik_cap="teknik özellikleri", urun_teklif="Bu makine için teklif isteyin",
    # hizmetler
    hiz_title="Kurulum, Servis, Yedek Parça ve Revizyon | Rubeks Makina",
    hiz_desc="Ekstrüzyon hatları için kurulum ve eğitim, bakım ve teknik servis, yedek parça, vida-kovan ve kafa revizyonu.",
    hiz_h1="Kurulum, servis ve yedek parça",
    hiz_p="Makine teslim edildiğinde işimiz bitmiyor. Kurulumdan yıllar sonraki revizyona kadar hattınızın yanındayız.",
    hiz_teklif="Bu hizmet için bize yazın",
    hizmetler=[("kurulum", "kurulum-egitim", "Kurulum, devreye alma ve eğitim",
                "Hattı tesisinizde monte eder, elektrik ve su bağlantılarını yapar, deneme üretimiyle devreye alırız. Operatör ve bakım ekibinize kullanım, güvenlik ve günlük bakım eğitimi veririz.",
                ["Yerinde montaj ve hat hizalama", "Deneme üretimi ve performans kontrolü", "Operatör ve bakım eğitimi", "Kullanım ve bakım kılavuzu"]),
               ("servis", "bakim-servis", "Bakım ve teknik servis",
                "Periyodik bakım planı ile beklenmeyen duruşları azaltırız. Arıza durumunda telefonla ilk destek verir, gerekirse servis ekibimizi tesisinize yönlendiririz.",
                ["Periyodik bakım", "Arıza tespiti ve onarım", "Telefonla ve uzaktan teknik destek"]),
               ("parca", "yedek-parca", "Yedek parça",
                "Ürettiğimiz makinelerin yedek parçalarını kendi atölyemizde üretiriz. Vida, kovan, kafa parçaları, kesme bıçakları ve ısıtıcılar için teklif alabilirsiniz.",
                ["Vida ve kovan", "Kafa, kalıp yuvası ve meme parçaları", "Kesme bıçakları", "Isıtıcı ve sensörler"]),
               ("revizyon", "revizyon-modernizasyon", "Revizyon ve modernizasyon",
                "Eski ekstrüderinizi yenisini almadan verimli hale getiririz: aşınmış vida-kovanın yenilenmesi, kafa revizyonu, tahrik ve kontrol sisteminin güncellenmesi.",
                ["Vida-kovan yenileme", "Kafa revizyonu", "Motor, sürücü ve PLC yenileme", "Farklı marka makinelerin revizyonu"])],
    # hakkımızda
    hak_title="Hakkımızda | Rubeks Kauçuk Makina Sanayi",
    hak_desc="Rubeks Kauçuk Makina Sanayi: kauçuk ve silikon ekstrüzyon hatları tasarlayan ve üreten Türk makine firması.",
    hak_h1="Ekstrüzyon hatları üretiyoruz",
    hak_p="Sektörde 30 yıllık deneyime sahip ekibimizle 10 yıldır Rubeks Makina adı altında çalışıyoruz. Rubeks Kauçuk Makina Sanayi, kauçuk ve silikon profil, hortum ve conta üreticileri için ekstrüder, kafa, vida-kovan, pişirme fırını ve kesme makineleri tasarlar ve üretir.",
    hak_hikaye_h="Hikâyemiz",
    hak_hikaye=["Ekibimiz 30 yılı aşkın süredir kauçuk ve silikon ekstrüzyonunun içinde: makine tasarladı, üretti, kurdu ve sahada servis verdi. Bu birikimi 10 yıl önce Rubeks Makina adı altında bir araya getirdik.",
                "Bugün Bursa'daki atölyemizde kauçuk ve silikon ekstrüder hatları, T-kafa ve düz kafa, vida ve kovan, otomatik kesme makineleri ve pişirme fırınları üretiyor; Türkiye'de ve yurt dışında üreticilere teslim ediyoruz."],
    hak_tesis_h="Üretim tesisimiz",
    hak_tesis="Tasarım, talaşlı imalat, montaj ve test Bursa'daki atölyemizde yapılır. Böylece her makinenin kalitesini ve teslim süresini kendimiz kontrol ederiz.",
    hak_tesis_l=["Tasarım ve teknik çizim", "Talaşlı imalat: vida, kovan ve kafa parçaları", "Montaj ve teslim öncesi deneme çalıştırması"],
    hak_ilke_h="Çalışma ilkelerimiz", hak_ilke_p="Bir makineyi satarken yıllarca sürecek bir iş ilişkisine başladığımızı biliyoruz.",
    ilkeler=[("Açık iletişim", "Teklifte yazan teslim süresi ve özellikler, teslim edilen makinede de geçerlidir."),
             ("Dayanıklı tasarım", "Makinelerimizi ağır ve kesintisiz çalışma koşullarına göre boyutlandırırız."),
             ("Operatör güvenliği", "Acil durdurma ve koruma donanımları her makinede standarttır."),
             ("Teslimden sonra destek", "Servis ve yedek parça talepleri doğrudan üretim ekibimize ulaşır.")],
    # iletişim
    ilt_title="İletişim ve Teklif | Rubeks Kauçuk Makina Sanayi",
    ilt_desc="Kauçuk ve silikon ekstrüder hattı, T-kafa, vida-kovan, kesme makinesi ve pişirme fırını için teklif isteyin. Telefon: 0533 318 29 11.",
    ilt_h1="İletişim ve teklif",
    ilt_p="Makine ihtiyacınızı yazın, en kısa sürede size dönelim. Acil servis için telefon ya da WhatsApp'tan ulaşın.",
    ilt_ulas="Bize ulaşın", l_tel="Telefon", l_wa="WhatsApp", wa_yazin="WhatsApp'tan yazın", l_eposta="E-posta",
    l_adres="Adres", l_harita="Konum", harita_ac="Google Haritalar'da açın",
    form_h="Teklif formu", f_konu="Rubeks web sitesi: yeni teklif talebi",
    f_ad="Ad soyad", f_firma="Firma", f_eposta="E-posta", f_tel="Telefon", f_ulke=None,
    f_urun="İlgilendiğiniz makine veya hizmet", f_sec="Seçin", f_mesaj="Mesajınız",
    f_ph="Ürününüz (profil, hortum vb.), malzeme (kauçuk / silikon) ve hedef hat hızınız",
    f_onay='<a href="kvkk.html">KVKK aydınlatma metnini</a> okudum, bilgilerimin teklif hazırlamak amacıyla işlenmesini kabul ediyorum.',
    f_gonder="Teklif talebini gönder", harita="Rubeks konumu",
    tes_title="Talebiniz alındı | Rubeks", tes_h1="Talebiniz alındı",
    tes_p="Teklif talebiniz bize ulaştı. En kısa sürede size döneceğiz.", tes_don="Ana sayfaya dönün",
    gz_title="KVKK Aydınlatma Metni | Rubeks", gz_desc="Rubeks Kauçuk Makina Sanayi kişisel verilerin korunması aydınlatma metni.",
    gz_h1="KVKK aydınlatma metni",
    gz_govde=f"""
<p><strong>Not: Bu metin taslaktır. Yayından önce bir hukuk danışmanına kontrol ettirin.</strong></p>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca, veri sorumlusu sıfatıyla {FIRMA} olarak kişisel verilerinizi aşağıda açıklanan kapsamda işlemekteyiz.</p>
<h2>İşlenen veriler</h2>
<p>İletişim formu aracılığıyla ilettiğiniz ad soyad, firma, e-posta, telefon ve mesaj içeriği.</p>
<h2>İşleme amacı</h2>
<p>Teklif ve bilgi taleplerinize cevap vermek, sizinle iletişime geçmek.</p>
<h2>Aktarım</h2>
<p>Form verileri, e-posta ile iletilmek üzere form hizmet sağlayıcısı aracılığıyla aktarılır. Verileriniz bunun dışında üçüncü kişilerle paylaşılmaz.</p>
<h2>Haklarınız</h2>
<p>KVKK'nın 11. maddesi kapsamındaki haklarınız için <a href="mailto:{EPOSTA}">{EPOSTA}</a> adresine başvurabilirsiniz.</p>""",
 ),
 "en": dict(
    lang="en", locale="en_US", P="../", diger="tr", diger_ad="TR", diger_aria="Türkçe sürüm",
    atla="Skip to content", menu_ac="Open menu", menu_kapat="Close menu", anamenu="Main menu",
    menu=[("products", "Products"), ("services", "Services"), ("about", "About"), ("contact", "Contact")],
    teklif="Request a quote", anasayfa="Home", sayfa_yolu="Breadcrumb", tel=TEL_EN,
    logo_alt="Rubeks Rubber Machinery", logo_aria="Rubeks home",
    alt_metin="Rubber and silicone extruder lines, T-heads and straight heads, screws and barrels, automatic cutting machines and curing ovens. Design, manufacturing, installation and service under one roof.",
    alt_sayfalar="Pages", alt_iletisim="Contact", haklar="All rights reserved.", gizlilik="Privacy notice",
    wa_aria="Message us on WhatsApp",
    home_title="Rubeks Makina | Rubber & Silicone Extruder Lines, T-Heads, Screws & Barrels",
    home_desc="Rubeks Makina manufactures rubber and silicone extruder lines, T-heads and straight heads, screws and barrels, automatic cutters and curing ovens in Turkey. Request a quote.",
    hero_h1="Rubber and silicone extruder lines",
    hero_p="With 30 years of experience, from extruder and head to curing oven and automatic cutter, we design every machine in your profile and hose line, build it in our own workshop in Turkey and install it at your plant.",
    hero_ikinci="View our machines", cizim_not="Extrusion line, side view. Illustrative drawing.",
    cizim_baslik="Technical drawing of a rubber extrusion line",
    cizim=["Motor and gearbox", "Extruder", "T-head / straight head", "Curing oven", "Automatic cutter", "Product"],
    mak_h2="What we build",
    mak_p="We build every part of an extrusion line: extruder, head, screw and barrel, curing oven and cutter. Supplied as single machines or as a complete line.",
    neden_h2="Why Rubeks",
    neden_p="A line runs for years. What matters is a team that understands production, a manufacturer you can still reach after delivery, and parts that arrive quickly.",
    nedenler=[("Built in our own workshop", "Design, machining, assembly and testing happen under one roof, so lead time and quality control stay with us."),
              ("Engineered for your product", "Screw geometry, head design and oven length are set from your cross-section, compound and line speed, not from a catalogue."),
              ("One line, one supplier", "Extruder, head, oven and cutter are designed to work together, and one company is responsible for the whole line."),
              ("Fast parts and service", "Screws, barrels and head parts are made in our workshop, and when something breaks you speak directly to the manufacturer.")],
    surec_h2="How a project runs", surec_p="You work with the same team from the first call to after-sales service.",
    surec=[("Needs analysis", "We review your profile, compound and target line speed together."),
           ("Design", "Line layout and machine dimensions are drawn and sent with the quotation."),
           ("Manufacturing and testing", "Machines are built in our workshop and run-tested before delivery."),
           ("Installation", "We assemble, commission and train your operators on site."),
           ("Service", "Periodic maintenance, spare parts and technical support.")],
    sektor_h2="Industries we serve", sektor_p="Profiles and hoses made on our lines are used across many industries.",
    sektorler=[("Automotive", "Door and window seals, hoses"), ("Home appliances", "Door gaskets, silicone hoses"),
               ("Construction and windows", "Gaskets for PVC and aluminium frames"), ("Cables", "Rubber and silicone insulation"),
               ("Food and medical", "Silicone tubing and gaskets"), ("Technical rubber", "Industrial profiles and hoses")],
    sss_h2="Frequently asked questions", sss_p="If your question is not here, write to us directly.",
    sss=[("What machines do you manufacture?", "Rubber and silicone extruders and complete lines, T-heads and straight heads, screws and barrels, automatic cutting machines and curing ovens."),
         ("What is the difference between a rubber and a silicone extruder?", "Silicone must be processed at low temperature. Silicone extruders use a different screw geometry, and the screw and barrel are water-cooled."),
         ("Do you make screws, barrels or heads for other extruder brands?", "Yes. We manufacture screws, barrels and heads for other brands from your drawing or by measuring your existing parts."),
         ("Do you supply complete lines?", "Yes. We install the full line at your plant, including extruder, head, curing oven, cooling, haul-off and automatic cutter, then commission it and train your operators."),
         ("Do you export?", "Yes, we quote for projects outside Turkey. Delivery terms and the installation schedule are planned for each project.")],
    cagri_h2="Tell us about your project", cagri_p="Describe your product and line speed, and we will prepare a machine proposal and price.",
    urun_title="Rubber & Silicone Extruders, T-Heads, Screws & Barrels, Cutters, Ovens | Rubeks",
    urun_desc="Rubber and silicone extruder lines, T-heads and straight heads, screws and barrels, automatic cutting machines and curing ovens. Specifications and quotations.",
    urun_h1="Our machines",
    urun_p="Machines for every part of your extrusion line. Dimensions and capacities are set per project; the values below are example ranges.",
    foto="Photo coming soon", ozellik_cap="specifications", urun_teklif="Request a quote for this machine",
    hiz_title="Installation, Service, Spare Parts & Rebuilds | Rubeks Makina",
    hiz_desc="Installation and training, maintenance and technical service, spare parts, and screw, barrel and head rebuilds for extrusion lines.",
    hiz_h1="Installation, service and spare parts",
    hiz_p="Our work does not end at delivery. From installation to a rebuild years later, we support your line.",
    hiz_teklif="Ask us about this service",
    hizmetler=[("kurulum", "installation-training", "Installation, commissioning and training",
                "We assemble the line at your plant, connect power and water, and commission it with trial production. Your operators and maintenance team are trained in operation, safety and routine maintenance.",
                ["On-site assembly and line alignment", "Trial production and performance check", "Operator and maintenance training", "Operating and maintenance manual"]),
               ("servis", "maintenance-service", "Maintenance and technical service",
                "A periodic maintenance plan reduces unplanned downtime. When a fault occurs we give first support by phone and send our service team if needed.",
                ["Periodic maintenance", "Fault diagnosis and repair", "Phone and remote technical support"]),
               ("parca", "spare-parts", "Spare parts",
                "We make spare parts for our machines in our own workshop. Ask us for screws, barrels, head parts, cutting blades and heaters.",
                ["Screws and barrels", "Head, die seat and mandrel parts", "Cutting blades", "Heaters and sensors"]),
               ("revizyon", "rebuild-modernisation", "Rebuild and modernisation",
                "We bring an older extruder back to full output without replacing it: new screw and barrel, head rebuild, and updated drive and control system.",
                ["Screw and barrel replacement", "Head rebuild", "Motor, drive and PLC upgrade", "Rebuilds of other brands"])],
    hak_title="About us | Rubeks Rubber Machinery",
    hak_desc="Rubeks Kauçuk Makina Sanayi is a Turkish manufacturer of rubber and silicone extrusion lines.",
    hak_h1="We build extrusion lines",
    hak_p="Our team brings 30 years of experience in the industry, and we have been operating as Rubeks Makina for the past 10 years. Rubeks Kauçuk Makina Sanayi designs and builds extruders, heads, screws and barrels, curing ovens and cutting machines for manufacturers of rubber and silicone profiles, hoses and gaskets.",
    hak_hikaye_h="Our story",
    hak_hikaye=["Our team has worked in rubber and silicone extrusion for more than 30 years: designing, building, installing and servicing machines in the field. Ten years ago we brought that experience together under the name Rubeks Makina.",
                "Today our workshop in Bursa, Turkey builds rubber and silicone extruder lines, T-heads and straight heads, screws and barrels, automatic cutting machines and curing ovens for manufacturers in Turkey and abroad."],
    hak_tesis_h="Our facility",
    hak_tesis="Design, machining, assembly and testing all take place in our Bursa workshop, so we control the quality and lead time of every machine.",
    hak_tesis_l=["Design and technical drawing", "Machining of screws, barrels and head parts", "Assembly and test runs before delivery"],
    hak_ilke_h="How we work", hak_ilke_p="Selling a machine is the start of a working relationship that lasts for years.",
    ilkeler=[("Clear communication", "The lead time and specifications in our quotation are what you receive."),
             ("Built to last", "Our machines are sized for heavy, continuous operation."),
             ("Operator safety", "Emergency stops and guarding are standard on every machine."),
             ("Support after delivery", "Service and spare part requests go straight to our production team.")],
    ilt_title="Contact & Quotation | Rubeks Rubber Machinery",
    ilt_desc="Request a quote for rubber and silicone extruder lines, T-heads, screws and barrels, cutting machines and curing ovens. Phone / WhatsApp: +90 533 318 29 11.",
    ilt_h1="Contact and quotation",
    ilt_p="Tell us what you need and we will get back to you as soon as possible. For urgent service, call or message us on WhatsApp.",
    ilt_ulas="Get in touch", l_tel="Phone", l_wa="WhatsApp", wa_yazin="Message us on WhatsApp", l_eposta="Email",
    l_adres="Address", l_harita="Location", harita_ac="Open in Google Maps",
    form_h="Quotation form", f_konu="Rubeks website: new quotation request (EN)",
    f_ad="Full name", f_firma="Company", f_eposta="Email", f_tel="Phone", f_ulke="Country",
    f_urun="Machine or service you are interested in", f_sec="Select", f_mesaj="Your message",
    f_ph="Your product (profile, hose, etc.), material (rubber / silicone) and target line speed",
    f_onay='I have read the <a href="privacy.html">privacy notice</a> and agree that my details are used to prepare a quotation.',
    f_gonder="Send quotation request", harita="Rubeks location",
    tes_title="Request received | Rubeks", tes_h1="Request received",
    tes_p="We have received your quotation request and will get back to you as soon as possible.", tes_don="Back to home",
    gz_title="Privacy Notice | Rubeks", gz_desc="Rubeks Kauçuk Makina Sanayi privacy notice.",
    gz_h1="Privacy notice",
    gz_govde=f"""
<p>{FIRMA} processes personal data in accordance with the Turkish Personal Data Protection Law No. 6698 (KVKK).</p>
<h2>Data we collect</h2>
<p>The name, company, email, phone, country and message you send through the contact form.</p>
<h2>Purpose</h2>
<p>To answer your quotation and information requests and to contact you.</p>
<h2>Transfers</h2>
<p>Form data is delivered to us by email through a form service provider. We do not share it with any other third party.</p>
<h2>Your rights</h2>
<p>To exercise your rights, write to <a href="mailto:{EPOSTA}">{EPOSTA}</a>.</p>""",
 ),
}

# ================================================================== ŞABLON PARÇALARI
def ORG(dil):
    return {
        "@context": "https://schema.org", "@type": ["Organization", "LocalBusiness"], "@id": SITE + "/#firma",
        "name": FIRMA, "alternateName": ["Rubeks", "Rubeks Makina", "Rubeks Rubber Machinery"],
        "url": SITE + "/", "logo": SITE + "/img/logo.png", "image": SITE + "/img/og-gorsel.jpg",
        "description": T[dil]["home_desc"], "hasMap": HARITA_LINK, "telephone": TEL_LINK, "email": EPOSTA,
        "address": {"@type": "PostalAddress", "streetAddress": ADRES_SATIR, "addressLocality": ILCE,
                    "addressRegion": IL, "postalCode": POSTA, "addressCountry": "TR"},
        "contactPoint": [{"@type": "ContactPoint", "telephone": TEL_LINK, "email": EPOSTA, "contactType": "sales",
                          "availableLanguage": ["Turkish", "English"]}],
        "areaServed": "Worldwide",
        "knowsAbout": ["Kauçuk ekstrüder", "Silikon ekstrüder", "Rubber extruder", "Silicone extruder", "T-head",
                       "Crosshead", "Extruder screw and barrel", "Automatic cutting machine", "Curing oven"],
        **({"sameAs": SAMEAS} if SAMEAS else {}),
    }

def breadcrumb(dil, key, ad):
    t = T[dil]
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["anasayfa"], "item": url("home", dil)},
        {"@type": "ListItem", "position": 2, "name": ad, "item": url(key, dil)}]})

def head(dil, key, baslik, aciklama, ekstra="", index=True):
    t, P = T[dil], T[dil]["P"]
    robots = "index, follow, max-image-preview:large" if index else "noindex, follow"
    alternates = ""
    if index:
        alternates = (f'<link rel="alternate" hreflang="tr" href="{url(key, "tr")}">\n'
                      f'<link rel="alternate" hreflang="en" href="{url(key, "en")}">\n'
                      f'<link rel="alternate" hreflang="x-default" href="{url(key, "tr")}">')
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{baslik}</title>
<meta name="description" content="{aciklama}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url(key, dil)}">
{alternates}
<meta name="theme-color" content="#E4E8EB">
<meta name="author" content="{FIRMA}">

<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:site_name" content="Rubeks Makina">
<meta property="og:title" content="{baslik}">
<meta property="og:description" content="{aciklama}">
<meta property="og:url" content="{url(key, dil)}">
<meta property="og:image" content="{SITE}/img/og-gorsel.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{baslik}">
<meta name="twitter:description" content="{aciklama}">
<meta name="twitter:image" content="{SITE}/img/og-gorsel.jpg">

<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="{P}img/favicon-32.png">
<link rel="apple-touch-icon" href="{P}img/apple-touch-icon.png">
<link rel="manifest" href="{P}site.webmanifest">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap">
<link rel="stylesheet" href="{P}css/style.css">
<!-- Google Search Console doğrulama etiketi (gerekirse): <meta name="google-site-verification" content="..."> -->
{ekstra}
</head>
<body>
<a class="atla" href="#icerik">{t['atla']}</a>
"""

def ust(dil, aktif):
    t, P = T[dil], T[dil]["P"]
    AC = ' aria-current="page"'
    li = "\n".join(f'      <li><a href="{rel(k, dil)}"{AC if k == aktif else ""}>{n}</a></li>' for k, n in t["menu"])
    d = t["diger"]
    if dil == "tr":
        diger_href = "en/" + ("" if rel(aktif, "en") == "./" else rel(aktif, "en"))
    else:
        diger_href = "../" + ("" if rel(aktif, "tr") == "./" else rel(aktif, "tr"))
    return f"""<header class="ust">
  <div class="kap">
    <a class="ust-logo" href="./" aria-label="{t['logo_aria']}"><img src="{P}img/logo.png" alt="{t['logo_alt']}" width="737" height="91"></a>
    <button class="menu-ac" aria-expanded="false" aria-controls="menu" aria-label="{t['menu_ac']}" data-ac="{t['menu_ac']}" data-kapat="{t['menu_kapat']}"><span></span><span></span><span></span></button>
    <nav class="menu" id="menu" aria-label="{t['anamenu']}">
      <ul>
{li}
      </ul>
      <a class="dil" href="{diger_href}" hreflang="{d}" lang="{d}" aria-label="{t['diger_aria']}">{t['diger_ad']}</a>
      <a class="dugme" href="{rel('contact', dil)}#teklif">{t['teklif']}</a>
    </nav>
  </div>
</header>
<main id="icerik">
"""

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>'

def alt(dil):
    t, P = T[dil], T[dil]["P"]
    li = "".join(f'<li><a href="{rel(k, dil)}">{n}</a></li>' for k, n in t["menu"])
    adres = f"{ADRES_SATIR}<br>{ILCE} / {IL}" + ("" if dil == "tr" else ", Türkiye")
    return f"""</main>
<footer class="alt">
  <div class="kap">
    <div class="alt-izgara">
      <div>
        <a class="alt-logo" href="./"><img src="{P}img/logo-beyaz.png" alt="Rubeks" width="737" height="91"></a>
        <p>{t['alt_metin']}</p>
      </div>
      <div>
        <h2>{t['alt_sayfalar']}</h2>
        <ul>{li}</ul>
      </div>
      <div>
        <h2>{t['alt_iletisim']}</h2>
        <address style="font-style:normal">
          <ul>
            <li>{adres}</li>
            <li><a href="tel:{TEL_LINK}">{t['tel']}</a></li>
            <li><a href="mailto:{EPOSTA}">{EPOSTA}</a></li>
          </ul>
        </address>
      </div>
    </div>
    <div class="alt-son">
      <span>© <span data-yil>2026</span> {FIRMA}. {t['haklar']}</span>
      <a href="{rel('privacy', dil)}">{t['gizlilik']}</a>
    </div>
  </div>
</footer>
<a class="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="{t['wa_aria']}">{WA_SVG}</a>
<script src="{P}js/main.js" defer></script>
</body>
</html>
"""

def yol(dil, ad):
    t = T[dil]
    return f'<nav class="yol" aria-label="{t["sayfa_yolu"]}"><ol><li><a href="./">{t["anasayfa"]}</a></li><li aria-current="page">{ad}</li></ol></nav>'

def ikon(dil, ad, boyut=72):
    return f'<svg width="{boyut}" height="{boyut}" aria-hidden="true"><use href="{T[dil]["P"]}img/ikonlar.svg#{ad}"/></svg>'

def sayfa_bas(dil, h1, p, ek=""):
    return f"""
<section class="sayfa-bas">
  <div class="kap">
    {yol(dil, h1)}
    <h1>{h1}</h1>
    <p class="giris">{p}</p>{ek}
  </div>
</section>"""

def cagri(dil):
    t = T[dil]
    return f"""
<section class="cagri" aria-labelledby="cagri-baslik">
  <div class="kap">
    <div>
      <h2 id="cagri-baslik">{t['cagri_h2']}</h2>
      <p>{t['cagri_p']}</p>
    </div>
    <a class="dugme" href="{rel('contact', dil)}#teklif">{t['teklif']}</a>
  </div>
</section>
"""

def bolum_bas(id_, h2, p):
    return f"""    <div class="bolum-bas">
      <h2 id="{id_}">{h2}</h2>
      <p>{p}</p>
    </div>"""

def hero_svg(dil):
    t = T[dil]; L = t["cizim"]
    hatch = "".join(f"M{x} 290l-10 12" for x in range(30, 1200, 40))
    return f"""<svg viewBox="0 0 1200 320" role="img" aria-labelledby="cizim-baslik" fill="none" stroke="#000" stroke-width="1.5">
  <title id="cizim-baslik">{t['cizim_baslik']}</title>
  <path d="M10 290h1180" stroke-width="2"/>
  <path d="{hatch}" stroke="#9AA3AB" stroke-width="1"/>
  <!-- ürün (profil) -->
  <rect x="590" y="166" width="590" height="8" fill="#F2A900" stroke="none"/>
  <!-- şasi -->
  <rect x="30" y="240" width="560" height="50" fill="#F5F7F8" stroke-width="2"/>
  <!-- motor -->
  <rect x="45" y="168" width="90" height="72" rx="6" fill="#F5F7F8" stroke-width="2"/>
  <path d="M62 168v72M79 168v72M96 168v72M113 168v72" stroke="#9AA3AB"/>
  <!-- redüktör -->
  <rect x="135" y="130" width="75" height="110" fill="#F5F7F8" stroke-width="2"/>
  <path d="M135 170h75M135 205h75" stroke="#9AA3AB"/>
  <!-- ekstrüder kovanı -->
  <rect x="210" y="148" width="340" height="44" fill="#fff" stroke-width="2"/>
  <path d="M250 148v44M300 148v44M350 148v44M400 148v44M450 148v44M500 148v44" stroke="#9AA3AB"/>
  <path d="M210 170h340" stroke="#9AA3AB" stroke-dasharray="14 6 3 6"/>
  <path d="M250 192v48M510 192v48"/>
  <!-- huni -->
  <path d="M260 148l-14-46h64l-14 46" fill="#F5F7F8" stroke-width="2"/>
  <!-- kafa -->
  <rect x="550" y="132" width="40" height="76" fill="#F5F7F8" stroke-width="2"/>
  <path d="M570 208v32"/>
  <!-- fırın -->
  <rect x="650" y="112" width="320" height="100" fill="#F5F7F8" stroke-width="2"/>
  <path d="M650 170h320" stroke="#F2A900" stroke-width="3" stroke-dasharray="10 8"/>
  <path d="M690 128c4 5-4 9 0 14M740 128c4 5-4 9 0 14M790 128c4 5-4 9 0 14M840 128c4 5-4 9 0 14M890 128c4 5-4 9 0 14M940 128c4 5-4 9 0 14" stroke="#3F474F"/>
  <path d="M650 190h320" stroke="#9AA3AB"/>
  <path d="M670 212v78M950 212v78"/>
  <!-- konveyör -->
  <circle cx="985" cy="182" r="6"/><circle cx="1005" cy="182" r="6"/>
  <!-- kesme -->
  <rect x="1020" y="96" width="70" height="56" fill="#F5F7F8" stroke-width="2"/>
  <path d="M1055 152v8" stroke-width="2"/><path d="M1047 160h16l-8 6z" fill="#000"/>
  <rect x="1015" y="180" width="80" height="20" fill="#F5F7F8" stroke-width="2"/>
  <path d="M1025 200v90M1085 200v90"/>
  <!-- kesilmiş parçalar -->
  <path d="M1110 160v20M1145 160v20" stroke="#E4E8EB" stroke-width="5"/>
  <!-- etiketler -->
  <g stroke="#3F474F" stroke-width="1">
    <path d="M172 62v66M278 62v38M570 62v68M810 62v48M1055 62v32M1165 62v100"/>
  </g>
  <g fill="#3F474F" stroke="none" font-family="Archivo, sans-serif" font-size="14">
    <text x="172" y="54" text-anchor="middle">{L[0]}</text>
    <text x="278" y="54" text-anchor="middle">{L[1]}</text>
    <text x="570" y="54" text-anchor="middle">{L[2]}</text>
    <text x="810" y="54" text-anchor="middle">{L[3]}</text>
    <text x="1055" y="54" text-anchor="middle">{L[4]}</text>
    <text x="1165" y="54" text-anchor="middle">{L[5]}</text>
  </g>
</svg>"""

def yaz(dil, key, html):
    klasor = OUT if dil == "tr" else os.path.join(OUT, "en")
    os.makedirs(klasor, exist_ok=True)
    with open(os.path.join(klasor, dosya(key, dil)), "w", encoding="utf-8") as f:
        f.write(html)

# ================================================================== SAYFALAR
def sayfa_index(dil):
    t = T[dil]
    mak = "\n".join(f"""      <li class="makine">
        {ikon(dil, u['ikon'])}
        <div>
          <h3><a href="{rel('products', dil)}#{u[dil]['id']}">{u[dil]['ad']}</a></h3>
          <p>{u[dil]['kisa']}</p>
        </div>
        <ul class="etiketler">{''.join(f'<li>{e}</li>' for e in u[dil]['etiket'])}</ul>
      </li>""" for u in URUNLER)
    nedenler = "\n".join(f"      <div><h3>{a}</h3><p>{b}</p></div>" for a, b in t["nedenler"])
    surec = "\n".join(f"      <li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["surec"])
    sektor = "\n".join(f"      <li>{a}<span>{b}</span></li>" for a, b in t["sektorler"])
    sss = "\n".join(f"      <details><summary>{s}</summary><p>{c}</p></details>" for s, c in t["sss"])
    ekstra = "\n".join([ld(ORG(dil)),
        ld({"@context": "https://schema.org", "@type": "WebSite", "name": "Rubeks Makina", "url": url("home", dil),
            "inLanguage": "tr-TR" if dil == "tr" else "en", "publisher": {"@id": SITE + "/#firma"}}),
        ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in t["sss"]]})])
    html = head(dil, "home", t["home_title"], t["home_desc"], ekstra) + ust(dil, "home")
    html += f"""
<section class="hero">
  <div class="kap">
    <img class="hero-logo" src="{t['P']}img/logo.png" alt="{t['logo_alt']}" width="737" height="91" fetchpriority="high">
    <h1>{t['hero_h1']}</h1>
    <p class="giris">{t['hero_p']}</p>
    <div class="hero-eylem">
      <a class="dugme" href="{rel('contact', dil)}#teklif">{t['teklif']}</a>
      <a class="dugme dugme--cizgi" href="{rel('products', dil)}">{t['hero_ikinci']}</a>
    </div>
    <div class="hero-cizim">
      {hero_svg(dil)}
      <p class="cizim-not">{t['cizim_not']}</p>
    </div>
  </div>
</section>

<section class="bolum bolum--kagit" aria-labelledby="makineler-baslik">
  <div class="kap">
{bolum_bas('makineler-baslik', t['mak_h2'], t['mak_p'])}
    <ul class="makineler">
{mak}
    </ul>
  </div>
</section>

<section class="bolum" aria-labelledby="neden-baslik">
  <div class="kap">
{bolum_bas('neden-baslik', t['neden_h2'], t['neden_p'])}
    <div class="nedenler">
{nedenler}
    </div>
  </div>
</section>

<section class="bolum bolum--koyu" aria-labelledby="surec-baslik">
  <div class="kap">
{bolum_bas('surec-baslik', t['surec_h2'], t['surec_p'])}
    <ol class="surec">
{surec}
    </ol>
  </div>
</section>

<section class="bolum" aria-labelledby="sektor-baslik">
  <div class="kap">
{bolum_bas('sektor-baslik', t['sektor_h2'], t['sektor_p'])}
    <ul class="sektorler">
{sektor}
    </ul>
  </div>
</section>

<section class="bolum bolum--kagit" aria-labelledby="sss-baslik">
  <div class="kap">
{bolum_bas('sss-baslik', t['sss_h2'], t['sss_p'])}
    <div class="sss">
{sss}
    </div>
  </div>
</section>
"""
    yaz(dil, "home", html + cagri(dil) + alt(dil))

def sayfa_urunler(dil):
    t = T[dil]
    alt_menu = "".join(f'<li><a href="#{u[dil]["id"]}">{u[dil]["ad"]}</a></li>' for u in URUNLER)
    bloklar = ""
    for u in URUNLER:
        x = u[dil]
        tablo = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in x["ozellik"])
        bloklar += f"""
  <article class="urun" id="{x['id']}">
    <figure class="urun-gorsel">
      {ikon(dil, u['ikon'], 200)}
      <figcaption>{t['foto']}</figcaption>
    </figure>
    <div>
      <h2>{x['ad']}</h2>
      <p>{x['uzun']}</p>
      <table class="ozellik"><caption class="sr-only">{x['ad']} {t['ozellik_cap']}</caption><tbody>{tablo}</tbody></table>
      <a class="dugme" href="{rel('contact', dil)}?urun={x['id']}#teklif">{t['urun_teklif']}</a>
    </div>
  </article>"""
    ekstra = breadcrumb(dil, "products", t["urun_h1"]) + "\n" + ld({
        "@context": "https://schema.org", "@type": "ItemList", "name": t["urun_h1"],
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
            "@type": "Product", "name": u[dil]["ad"], "description": u[dil]["uzun"],
            "url": f"{url('products', dil)}#{u[dil]['id']}", "image": SITE + "/img/og-gorsel.jpg",
            "brand": {"@type": "Brand", "name": "Rubeks"}, "manufacturer": {"@id": SITE + "/#firma"}}}
            for i, u in enumerate(URUNLER)]})
    html = head(dil, "products", t["urun_title"], t["urun_desc"], ekstra) + ust(dil, "products")
    html += sayfa_bas(dil, t["urun_h1"], t["urun_p"], f'\n    <ul class="alt-menu">{alt_menu}</ul>')
    html += f'\n<div class="kap">{bloklar}\n</div>\n'
    yaz(dil, "products", html + cagri(dil) + alt(dil))

def sayfa_hizmetler(dil):
    t = T[dil]
    bloklar = ""
    for ik, i, b, m, l in t["hizmetler"]:
        bloklar += f"""
  <article class="urun" id="{i}">
    <figure class="urun-gorsel">{ikon(dil, ik, 200)}<figcaption>{t['foto']}</figcaption></figure>
    <div>
      <h2>{b}</h2>
      <p>{m}</p>
      <ul class="liste">{''.join(f'<li>{x}</li>' for x in l)}</ul>
      <a class="dugme dugme--cizgi" href="{rel('contact', dil)}?urun={i}#teklif">{t['hiz_teklif']}</a>
    </div>
  </article>"""
    ekstra = breadcrumb(dil, "services", t["hiz_h1"]) + "\n" + ld({
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [{"@type": "ListItem", "position": n + 1, "item": {
            "@type": "Service", "name": b, "description": m, "provider": {"@id": SITE + "/#firma"},
            "url": f"{url('services', dil)}#{i}"}} for n, (ik, i, b, m, l) in enumerate(t["hizmetler"])]})
    html = head(dil, "services", t["hiz_title"], t["hiz_desc"], ekstra) + ust(dil, "services")
    html += sayfa_bas(dil, t["hiz_h1"], t["hiz_p"])
    html += f'\n<div class="kap">{bloklar}\n</div>\n'
    yaz(dil, "services", html + cagri(dil) + alt(dil))

def sayfa_hakkimizda(dil):
    t = T[dil]
    ekstra = breadcrumb(dil, "about", t["hak_h1"]) + "\n" + ld(
        {"@context": "https://schema.org", "@type": "AboutPage", "url": url("about", dil), "about": {"@id": SITE + "/#firma"}})
    html = head(dil, "about", t["hak_title"], t["hak_desc"], ekstra) + ust(dil, "about")
    html += sayfa_bas(dil, t["hak_h1"], t["hak_p"])
    hik = "".join(f"<p>{p}</p>" for p in t["hak_hikaye"])
    tes = "".join(f"<li>{p}</li>" for p in t["hak_tesis_l"])
    ilk = "".join(f"<li><strong>{a}</strong>{b}</li>" for a, b in t["ilkeler"])
    html += f"""
<section class="bolum">
  <div class="kap iki-kolon">
    <div><h2>{t['hak_hikaye_h']}</h2>{hik}</div>
    <div><h2>{t['hak_tesis_h']}</h2><p>{t['hak_tesis']}</p><ul class="liste">{tes}</ul></div>
  </div>
</section>
<section class="bolum bolum--kagit">
  <div class="kap iki-kolon">
    <div><h2>{t['hak_ilke_h']}</h2><p>{t['hak_ilke_p']}</p></div>
    <ul class="degerler">{ilk}</ul>
  </div>
</section>
"""
    yaz(dil, "about", html + cagri(dil) + alt(dil))

def sayfa_iletisim(dil):
    t = T[dil]
    secenek = "".join(f'<option value="{u[dil]["id"]}">{u[dil]["ad"]}</option>' for u in URUNLER)
    secenek += "".join(f'<option value="{i}">{b}</option>' for ik, i, b, m, l in t["hizmetler"])
    ulke = ""
    if t["f_ulke"]:
        ulke = f'<div><label for="ulke">{t["f_ulke"]}</label><input id="ulke" name="Country" autocomplete="country-name" required></div>'
    adres = f"{ADRES_SATIR}<br>{POSTA} {ILCE} / {IL}" + ("" if dil == "tr" else ", Türkiye")
    ekstra = breadcrumb(dil, "contact", t["ilt_h1"]) + "\n" + ld(
        {"@context": "https://schema.org", "@type": "ContactPage", "url": url("contact", dil), "about": {"@id": SITE + "/#firma"}})
    html = head(dil, "contact", t["ilt_title"], t["ilt_desc"], ekstra) + ust(dil, "contact")
    html += sayfa_bas(dil, t["ilt_h1"], t["ilt_p"])
    html += f"""
<section class="bolum">
  <div class="kap">
    <div class="iletisim-izgara">
      <div>
        <h2>{t['ilt_ulas']}</h2>
        <ul class="bilgi">
          <li><span>{t['l_tel']}</span><a href="tel:{TEL_LINK}">{t['tel']}</a></li>
          <li><span>{t['l_wa']}</span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{t['wa_yazin']}</a></li>
          <li><span>{t['l_eposta']}</span><a href="mailto:{EPOSTA}">{EPOSTA}</a></li>
          <li><span>{t['l_adres']}</span><strong>{adres}</strong></li>
          <li><span>{t['l_harita']}</span><a href="{HARITA_LINK}" target="_blank" rel="noopener">{t['harita_ac']}</a></li>
        </ul>
      </div>
      <div id="teklif">
        <h2>{t['form_h']}</h2>
        <form class="form" action="https://formsubmit.co/{EPOSTA}" method="POST">
          <input type="hidden" name="_subject" value="{t['f_konu']}">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_next" value="{url('thanks', dil)}">
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
          <div class="cift">
            <div><label for="ad">{t['f_ad']}</label><input id="ad" name="Ad soyad / Name" autocomplete="name" required></div>
            <div><label for="firma">{t['f_firma']}</label><input id="firma" name="Firma / Company" autocomplete="organization"></div>
          </div>
          <div class="cift">
            <div><label for="eposta">{t['f_eposta']}</label><input id="eposta" type="email" name="email" autocomplete="email" required></div>
            <div><label for="tel">{t['f_tel']}</label><input id="tel" type="tel" name="Telefon / Phone" autocomplete="tel"></div>
          </div>
          {ulke}
          <div>
            <label for="urun">{t['f_urun']}</label>
            <select id="urun" name="Makine / Machine">
              <option value="">{t['f_sec']}</option>
              {secenek}
            </select>
          </div>
          <div><label for="mesaj">{t['f_mesaj']}</label><textarea id="mesaj" name="Mesaj / Message" placeholder="{t['f_ph']}" required></textarea></div>
          <label class="onay"><input type="checkbox" required> <span>{t['f_onay']}</span></label>
          <button class="dugme" type="submit">{t['f_gonder']}</button>
        </form>
      </div>
    </div>
    <div class="harita">
      <iframe title="{t['harita']}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
        src="https://www.google.com/maps?q={HARITA_SORGU}&output=embed&hl={dil}"></iframe>
    </div>
  </div>
</section>
"""
    yaz(dil, "contact", html + alt(dil))

def sayfa_basit(dil, key, baslik, aciklama, h1, govde, index=True):
    html = head(dil, key, baslik, aciklama, index=index) + ust(dil, key)
    html += f"""
<section class="sayfa-bas">
  <div class="kap">
    {yol(dil, h1)}
    <h1>{h1}</h1>
  </div>
</section>
<section class="bolum"><div class="kap metin">{govde}</div></section>
"""
    yaz(dil, key, html + alt(dil))

def sayfa_404():
    t = T["tr"]
    html = head("tr", "home", "Sayfa bulunamadı | Rubeks", "Aradığınız sayfa bulunamadı.", index=False)
    html = html.replace(f'<link rel="canonical" href="{SITE}/">\n', "")
    html = html.replace('href="css/', 'href="/css/').replace('href="img/', 'href="/img/').replace('href="site.', 'href="/site.')
    u = ust("tr", "home")
    for k in SAYFA:
        f = dosya(k, "tr")
        u = u.replace(f'href="{f}', f'href="/{f}')
    u = u.replace('src="img/', 'src="/img/').replace('href="./"', 'href="/"').replace('href="en/"', 'href="/en/"')
    html += u + """
<section class="bolum yok"><div class="kap">
  <h1>Bu sayfa bulunamadı</h1>
  <p class="giris">Adres değişmiş ya da yanlış yazılmış olabilir. Ana sayfadan ya da makineler sayfasından devam edin.</p>
  <p lang="en">Page not found. <a href="/en/">Continue to the English site</a>.</p>
  <p style="display:flex;gap:14px;flex-wrap:wrap"><a class="dugme" href="/">Ana sayfa</a><a class="dugme dugme--cizgi" href="/urunler.html">Makinelerimiz</a></p>
</div></section>
"""
    a = alt("tr").replace('src="img/', 'src="/img/').replace('src="js/', 'src="/js/').replace('href="./"', 'href="/"')
    for k in SAYFA:
        f = dosya(k, "tr")
        a = a.replace(f'href="{f}', f'href="/{f}')
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html + a)

def seo_dosyalari():
    oncelik = {"home": ("1.0", "monthly"), "products": ("0.9", "monthly"), "services": ("0.8", "monthly"),
               "about": ("0.6", "yearly"), "contact": ("0.7", "yearly"), "privacy": ("0.2", "yearly")}
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
          '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
    for k, (p, c) in oncelik.items():
        for dil in ("tr", "en"):
            sm += (f"  <url>\n    <loc>{url(k, dil)}</loc>\n"
                   f'    <xhtml:link rel="alternate" hreflang="tr" href="{url(k, "tr")}"/>\n'
                   f'    <xhtml:link rel="alternate" hreflang="en" href="{url(k, "en")}"/>\n'
                   f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(k, "tr")}"/>\n'
                   f"    <lastmod>{BUGUN}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority>\n  </url>\n")
    sm += "</urlset>\n"
    def w(ad, s):
        with open(os.path.join(OUT, ad), "w", encoding="utf-8") as f: f.write(s)
    w("sitemap.xml", sm)
    w("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tesekkurler.html\nDisallow: /en/thank-you.html\n\nSitemap: {SITE}/sitemap.xml\n")
    w("site.webmanifest", json.dumps({"name": FIRMA, "short_name": "Rubeks", "lang": "tr", "start_url": "/",
        "display": "browser", "background_color": "#E4E8EB", "theme_color": "#E4E8EB",
        "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1))
    w("CNAME", SITE.replace("https://", "") + "\n")

for dil in ("tr", "en"):
    t = T[dil]
    sayfa_index(dil); sayfa_urunler(dil); sayfa_hizmetler(dil); sayfa_hakkimizda(dil); sayfa_iletisim(dil)
    sayfa_basit(dil, "privacy", t["gz_title"], t["gz_desc"], t["gz_h1"], t["gz_govde"])
    sayfa_basit(dil, "thanks", t["tes_title"], t["tes_p"], t["tes_h1"],
                f'<p class="giris">{t["tes_p"]}</p><p><a class="dugme" href="./">{t["tes_don"]}</a></p>', index=False)
sayfa_404(); seo_dosyalari()
print("tamam")
