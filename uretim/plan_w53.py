"""2026-W53 (28 Aralık 2026 – 3 Ocak 2027) plan dosyası. Metinlerdeki tırnaklı meal parçaları kaynağa karşı denetlenir."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pass
from kaynak import m

C = "💬"; K = "🔖"


def g(tarih, saat, saat_x, seri, kaynak, ayetler, gorsel, uzun, x, alt, video=None):
    d = {"tarih": tarih, "saat": saat, "saat_x": saat_x, "seri": seri, "kaynak": kaynak, "gorsel": gorsel}
    if video:
        d["video"] = video
        d["instagram_tur"] = "reel"; d["facebook_tur"] = "reel"
    d.update({"metin_uzun": uzun.strip(), "metin_x": x.strip(), "alt": alt, "buffer": {"instagram": None, "facebook": None, "x": None},
              "_ayetler": ayetler})
    return d


G = []
# ------------------------------------------------------------------ Pazartesi 28
G.append(g("2026-12-28", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Necm 53/39–40", [(53, 39), (53, 40), (53, 41)],
  "2026-12/2026-12-28-0700.png", f"""
Yaptığınız şeyi kimse görmüyor gibi mi geliyor?

"Bilsin ki insan için kendi çalışmasından başka bir şey yoktur. Ve çalışması da ileride görülecektir." (Necm, 39–40)

Hemen ardından gelen ayet şöyle devam eder: "Sonra ona karşılığı tastamam verilecektir." (Necm, 41)

{C} Bu hafta emek verdiğiniz işi yorumlara yazın.
{K} Haftaya başlarken kaydedin.

#ayethatim #kuran #ayet""", """
"Bilsin ki insan için kendi çalışmasından başka bir şey yoktur. Ve çalışması da ileride görülecektir." (Necm, 39–40)

Hayırlı bir hafta dileriz.

#ayethatim #ayet""",
  "Sabah kartı: şafak ışığında sürülmüş tarlada yaşlı ellerin genç bir fideyi toprağa yerleştirdiği fotoğraf; üstte Necm 39–40'ın meali.",
  "videolar/2026-12/2026-12-28-0700-sabah-necm.mp4"))

G.append(g("2026-12-28", "20:30", "13:00", "Esmâ-i Hüsnâ", "Fâtır 35/29–30 (Şekûr)", [(35, 29), (35, 30), (64, 17)],
  "2026-12/2026-12-28-2030.png", f"""
Küçük bir şükrün karşılığı ne kadar olabilir?

"Allah'ın kitabını okuyanlar, namazı kılanlar ve kendilerine verdiğimiz rızıktan (Allah için) gizli ve açık sarfedenler, asla zarara uğramayacak bir kazanç umabilirler. Çünkü Allah, onların mükafatlarını tam öder ve lütfundan onlara fazlasını da verir. Şüphesiz O, çok bağışlayan, şükrün karşılığını bol bol verendir." (Fâtır, 29–30)

Ayetin sonundaki "şükrün karşılığını bol bol veren" ifadesi, Arapçada Şekûr ismidir. Teğâbün 17'de "Allah çok mükafat verendir" diye çevrilen kelime de aynıdır.

{C} Bugün şükrettiğiniz bir şeyi yorumlara yazın.
{K} Kaydedin.

#ayethatim #esmaulhusna #şükür""", """
Şekûr: şükrün karşılığını bol bol veren.

"Çünkü Allah, onların mükafatlarını tam öder ve lütfundan onlara fazlasını da verir. Şüphesiz O, çok bağışlayan, şükrün karşılığını bol bol verendir." (Fâtır, 30)

#ayethatim #esmaulhusna""",
  "Esmâ-i Hüsnâ kartı: büyük yazıyla 'Şekûr', altında 'Şükrün karşılığını bol bol veren'; ağzına kadar dolup kenarlarından taşan yeşil bir kâse ve üstünden düşen altın damlalar; altta Fâtır 30'dan meal."))

# ------------------------------------------------------------------ Salı 29
G.append(g("2026-12-29", "07:00", "07:00", "Sabah kartı (grafik)", "Mâide 5/32", [(5, 32), (5, 27)],
  "2026-12/2026-12-29-0700.png", f"""
Tek bir insanın değeri ne kadardır?

"İşte bu yüzdendir ki İsrailoğulları'na şöyle yazmıştık: Kim, bir cana veya yeryüzünde bozgunculuk çıkarmaya karşılık olmaksızın (haksız yere) bir cana kıyarsa bütün insanları öldürmüş gibi olur. Her kim bir canı kurtarırsa bütün insanları kurtarmış gibi olur. Peygamberlerimiz onlara apaçık deliller getirdiler; ama bundan sonra da onlardan çoğu yine yeryüzünde aşırı gitmektedirler." (Mâide, 32)

Ayet, Hz. Âdem'in iki oğlunun kıssasının (Mâide, 27–31) hemen ardından gelir.

{C} Bu ayeti ilk kez mi okuyorsunuz? Yorumlara yazın.
{K} Kaydedin, bilmeyenlerle paylaşın.

#ayethatim #kuran #ayet""", """
"Her kim bir canı kurtarırsa bütün insanları kurtarmış gibi olur." (Mâide, 32)

Ayet, Hz. Âdem'in iki oğlunun kıssasının hemen ardından gelir.

#ayethatim #ayet""",
  "Sabah kartı: kâğıt zeminde büyük kırmızı '1', eşittir işareti ve yüzlerce küçük noktadan oluşan bir kalabalık; altlarında 'bir can' ve 'bütün insanlar'; üstte Mâide 32'den meal.",
  "videolar/2026-12/2026-12-29-0700-sabah-maide.mp4"))

G.append(g("2026-12-29", "20:30", "13:00", "Bir ayet, bir mola (metafor)", "Ra'd 13/11", [(13, 11), (8, 53)],
  "2026-12/2026-12-29-2030.png", f"""
Değişim nereden başlar?

"Onun önünde ve arkasında Allah'ın emriyle onu koruyan takipçiler (melekler) vardır. Bir toplum kendilerindeki özellikleri değiştirinceye kadar Allah, onlarda bulunanı değiştirmez. Allah bir topluma kötülük diledi mi, artık onun için geri çevrilme diye bir şey yoktur. Onların Allah'tan başka yardımcıları da yoktur." (Ra'd, 11)

Benzer bir ifade Enfâl suresinde de geçer: "Bu da, bir millet kendilerinde bulunanı (güzel ahlak ve meziyetleri) değiştirinceye kadar Allah'ın onlara verdiği nimeti değiştirmeyeceğinden dolayıdır." (Enfâl, 53)

{C} Kendinizde değiştirmek istediğiniz bir şeyi yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #ayet""", """
"Bir toplum kendilerindeki özellikleri değiştirinceye kadar Allah, onlarda bulunanı değiştirmez." (Ra'd, 11)

Benzer bir ifade Enfâl 53'te de geçer.

#ayethatim #ayet""",
  "Bir ayet, bir mola kartı: üç aşama; gri iç ve dış halka ('Şimdiki hâl'), içi yeşile dönmüş halka ('Önce kendimizde'), içi ve dışı yeşil, ışıklı halka ('Sonra hâlimizde'); üstte Ra'd 11'in Arapçası ve meali."))

# ------------------------------------------------------------------ Çarşamba 30
G.append(g("2026-12-30", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Duhâ 93/1–3", [(93, 1), (93, 2), (93, 3)],
  "2026-12/2026-12-30-0700.png", f"""
Kendinizi yalnız bırakılmış hissettiğiniz oldu mu?

"Andolsun kuşluk vaktine
Ve sükuna erdiğinde geceye ki,
Rabbin seni bırakmadı ve sana darılmadı." (Duhâ, 1–3)

Duhâ, "kuşluk vakti" demektir: güneşin yükselip ortalığın aydınlandığı sabah saatleri. Rivayetlere göre sure, vahyin bir süre kesilmesinin ardından Hz. Peygamber'e teselli olarak indi. Mekke'de inmiştir, 11 ayettir.

{C} Sabahın ilk ışığında aklınıza gelen duayı yazın.
{K} Zor bir günde yeniden okumak için kaydedin.

#ayethatim #kuran #ayet""", """
"Rabbin seni bırakmadı ve sana darılmadı." (Duhâ, 3)

Duhâ "kuşluk vakti" demektir. Rivayetlere göre sure, vahyin bir süre kesilmesinin ardından Hz. Peygamber'e teselli olarak indi.

#ayethatim #ayet""",
  "Sabah kartı: eski bir taş evin loş odasında perdeli küçük pencereden süzülen sabah ışığı ve ahşap zemine düşen aydınlık; üstte Duhâ 1–3'ün meali.",
  "videolar/2026-12/2026-12-30-0700-sabah-duha.mp4"))

G.append(g("2026-12-30", "20:30", "13:00", "Simgeli liste", "Hucurât 49/11–12", [(49, 11), (49, 12)],
  "2026-12/2026-12-30-2030.png", f"""
İki ayette altı öğüt: hangisi bugün size en çok lazım?

"Ey müminler! Bir topluluk diğer bir topluluğu alaya almasın. Belki de onlar, kendilerinden daha iyidirler. Kadınlar da kadınları alaya almasınlar. Belki onlar kendilerinden daha iyidirler. Kendi kendinizi ayıplamayın, birbirinizi kötü lakaplarla çağırmayın. İmandan sonra fasıklık ne kötü bir isimdir! Kim de tevbe etmezse işte onlar zalimlerdir." (Hucurât, 11)

"Ey iman edenler! Zannın çoğundan kaçının. Çünkü zannın bir kısmı günahtır. Birbirinizin kusurunu araştırmayın. Biriniz diğerinizi arkasından çekiştirmesin. Biriniz, ölmüş kardeşinin etini yemekten hoşlanır mı? İşte bundan tiksindiniz. O halde Allah'tan korkun. Şüphesiz Allah, tevbeyi çok kabul edendir, çok esirgeyicidir." (Hucurât, 12)

Hucurât suresi Medine'de inmiştir, 18 ayettir.

{C} Bu altı öğütten hangisi size en zor geliyor? Yorumlara yazın.
{K} Kaydedin, paylaşın.

#ayethatim #kuran #ahlak""", """
Hucurât 11–12'de altı öğüt:
• Alaya almayın
• Kendinizi ayıplamayın
• Kötü lakaplarla çağırmayın
• Zannın çoğundan kaçının
• Kusur araştırmayın
• Arkadan çekiştirmeyin

#ayethatim #ahlak""",
  "Simgeli liste kartı: üstte 'Ey iman edenler!' ve Arapçası; altında simgelerle altı öğüt: bir topluluk diğerini alaya almasın, kendinizi ayıplamayın, kötü lakaplarla çağırmayın, zannın çoğundan kaçının, kusur araştırmayın, arkadan çekiştirmeyin (Hucurât 11–12)."))

# ------------------------------------------------------------------ Perşembe 31
G.append(g("2026-12-31", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Asr 103/1–3", [(103, 1), (103, 2), (103, 3)],
  "2026-12/2026-12-31-0700.png", f"""
Zamanınız en çok neye gidiyor?

"Asra yemin ederim ki
İnsan gerçekten ziyan içindedir.
Bundan ancak iman edip iyi ameller işleyenler, birbirlerine hakkı tavsiye edenler ve sabrı tavsiye edenler müstesnadır." (Asr, 1–3)

Asr; zaman, içinde bulunulan çağ, ikindi vakti gibi anlamlara gelir (TDV İslâm Ansiklopedisi). Üç ayetiyle Kur'ân'ın en kısa surelerindendir ve ziyandan kurtuluşu dört şeye bağlar: iman, iyi amel, hakkı tavsiye, sabrı tavsiye.

{C} Bu dördünden hangisi size en zor geliyor? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #asr""", """
"Asra yemin ederim ki insan gerçekten ziyan içindedir. Bundan ancak iman edip iyi ameller işleyenler, birbirlerine hakkı tavsiye edenler ve sabrı tavsiye edenler müstesnadır." (Asr, 1–3)

Surenin tamamı bu üç ayettir.

#ayethatim #ayet""",
  "Sabah kartı: karanlık bir odada eski ahşap masa üzerinde, yandan vuran ikindi ışığında kumu akan pirinç çerçeveli bir kum saati; üstte Asr suresinin meali.",
  "videolar/2026-12/2026-12-31-0700-sabah-asr.mp4"))

G.append(g("2026-12-31", "20:30", "13:00", "Site tanıtımı", "Özel hatim: hatim türleri", [],
  "2026-12/2026-12-31-2030.png", f"""
Bu cuma gecesi kendi hatminizi kurmaya ne dersiniz?

Ayet Hatim'de ortak hatmin yanında kendi hatminizi de kurabilirsiniz. Türünü seçin: Kur'ân hatmi, Meal hatmi, Yâsîn, Fetih, başka bir sure ya da Salavat hatmi.

1. Hatimlerim'i açın.
2. "Hatim oluştur" ile başlığı ve türü seçin.
3. Bağlantıyı ailenizle, arkadaşlarınızla paylaşın; herkes payına düşeni alsın.

Süre yok. Paylaşmak da şart değil: dilerseniz bütün bölümleri kendiniz alıp tek başınıza okuyabilirsiniz.

ayethatim.com · Üyelik yok, ücretsiz, reklamsız.

{C} Kimlerle bir hatim kurmak istersiniz? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #hatim #kuran""", """
Bu cuma gecesi kendi hatminizi kurun: Kur'ân, Meal, Yâsîn, Fetih, başka bir sure ya da Salavat hatmi.

Hatimlerim › Hatim oluştur › Bağlantıyı paylaşın. Süre yok, paylaşmak şart değil.

ayethatim.com

#ayethatim #hatim""",
  "Site tanıtım kartı: 'Hangi hatmi kurmak istersiniz?' başlığı; Kur'ân hatmi, Meal hatmi, Yâsîn, Fetih, Başka bir sure ve Salavat hatmi yazan altı düğme; altında üç adım: Hatimlerim, Hatim oluştur, Bağlantıyı paylaşın; ayethatim.com."))

# ------------------------------------------------------------------ Cuma 1
G.append(g("2027-01-01", "07:00", "07:00", "Sabah kartı (grafik)", "Allah ... sever (Bakara 195, 222; Âl-i İmrân 146, 159, 76; Hucurât 9)",
  [(2, 195), (2, 222), (3, 146), (3, 159), (3, 76), (49, 9)],
  "2027-01/2027-01-01-0700.png", f"""
Kur'ân'da "Allah … sever" diye biten cümleleri hiç dikkatle okudunuz mu?

"Allah dürüstleri sever." (Bakara, 195)
"Allah tevbe edenleri de sever, temizlenenleri de sever." (Bakara, 222)
"Allah sabredenleri sever." (Âl-i İmrân, 146)
"Allah, kendisine dayanıp güvenenleri sever." (Âl-i İmrân, 159)
"Allah sakınanları sever." (Âl-i İmrân, 76)
"Allah, adil davrananları sever." (Hucurât, 9)

Bunlar örneklerden yalnızca birkaçı; Kur'ân'da bu ifadeyle anılan başka kullar da vardır.

{C} Bu altısından hangisi olmak için bugün bir adım atacaksınız? Yorumlara yazın.
{K} Kaydedin. Hayırlı cumalar.

#ayethatim #kuran #cuma""", """
Kur'ân'da "Allah … sever":
• Dürüstleri (Bakara 195)
• Tevbe edenleri (Bakara 222)
• Sabredenleri (Âl-i İmrân 146)
• Kendisine dayanıp güvenenleri (Âl-i İmrân 159)
• Sakınanları (Âl-i İmrân 76)
• Adil davrananları (Hucurât 9)

#ayethatim #cuma""",
  "Sabah kartı: kâğıt zeminde 'Allah kimleri sever?' başlığı; altı simge ve altlarında: Dürüstleri (Bakara 195), Tevbe edenleri (Bakara 222), Sabredenleri (Âl-i İmrân 146), Kendisine dayanıp güvenenleri (Âl-i İmrân 159), Sakınanları (Âl-i İmrân 76), Adil davrananları (Hucurât 9).",
  "videolar/2027-01/2027-01-01-0700-sabah-sever.mp4"))

G.append(g("2027-01-01", "10:30", "10:30", "Cuma", "Cuma 62/11", [(62, 11)],
  "2027-01/2027-01-01-1030.png", f"""
Cuma suresi hangi ayetle biter?

"Onlar bir ticaret ve eğlence gördükleri zaman hemen dağılıp ona giderler ve seni ayakta bırakırlar. De ki: Allah'ın yanında bulunan, eğlenceden ve ticaretten daha yararlıdır. Allah, rızık verenlerin en hayırlısıdır." (Cuma, 11)

Rivayete göre ayet, bir cuma günü Medine'ye gelen bir ticaret kervanı üzerine indi: cemaatin çoğu kervana gitmiş, Hz. Peygamber'in yanında on iki kişi kalmıştı (Buhârî, Cum'a 38; Müslim, Cum'a 36).

{C} Bu cuma neye vakit ayıracaksınız? Yorumlara yazın.
{K} Kaydedin. Hayırlı cumalar.

#ayethatim #cuma #kuran""", """
"De ki: Allah'ın yanında bulunan, eğlenceden ve ticaretten daha yararlıdır. Allah, rızık verenlerin en hayırlısıdır." (Cuma, 11)

Cuma suresinin son ayeti. Hayırlı cumalar.

#ayethatim #cuma""",
  "Cuma kartı: üstte 'Cuma suresinin son ayeti', Cuma 11'in Arapçası ve meali; altta soluk 'Ticaret' (terazi) ve 'Eğlence' (tef) simgeleri, küçüktür işareti ve ışıklı yeşil bir kapı: 'Allah'ın yanında bulunan'."))

# ------------------------------------------------------------------ Cumartesi 2
G.append(g("2027-01-02", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Fussilet 41/34", [(41, 34), (41, 35)],
  "2027-01/2027-01-02-0700.png", f"""
Size kötülük edene nasıl karşılık veriyorsunuz?

"İyilikle kötülük bir olmaz, Sen (kötülüğü) en güzel bir şekilde önle. O zaman seninle arasında düşmanlık bulunan kimse, sanki candan bir dost olur." (Fussilet, 34)

Hemen ardından gelen ayet, bunun kolay olmadığını söyler: "Buna (bu güzel davranışa) ancak sabredenler kavuşturulur; buna ancak (hayırdan) büyük nasibi olan kimse kavuşturulur." (Fussilet, 35)

{C} Bir kırgınlığı güzellikle çözdüğünüz bir anı yazın.
{K} Kaydedin.

#ayethatim #kuran #ahlak""", """
"İyilikle kötülük bir olmaz, Sen (kötülüğü) en güzel bir şekilde önle. O zaman seninle arasında düşmanlık bulunan kimse, sanki candan bir dost olur." (Fussilet, 34)

#ayethatim #ayet""",
  "Sabah kartı: eski ahşap masanın üzerinde bir elin ince belli bardakta çayı diğer bir ele uzattığı sıcak ışıklı fotoğraf; üstte Fussilet 34'ün meali.",
  "videolar/2027-01/2027-01-02-0700-sabah-fussilet.mp4"))

G.append(g("2027-01-02", "20:30", "13:00", "İllüstrasyonlu ayet", "Yâsîn 36/38–40", [(36, 38), (36, 39), (36, 40)],
  "2027-01/2027-01-02-2030.png", f"""
Gökyüzüne en son ne zaman uzun uzun baktınız?

"Güneş, kendisi için belirlenen yerde akar (döner). İşte bu, aziz ve alim olan Allah'ın takdiridir." (Yâsîn, 38)
"Ay için de birtakım menziller (yörüngeler) tayin ettik. Nihayet o, eğri hurma dalı gibi (hilal) olur da geri döner." (Yâsîn, 39)
"Ne güneş aya yetişebilir, ne de gece gündüzü geçebilir. Her biri bir yörüngede yüzerler." (Yâsîn, 40)

39. ayette ayın hilal hâli, kuruyup kıvrılmış eski bir hurma dalına benzetilir.

{C} Ayı en son ne zaman dikkatle izlediniz? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #yasin""", """
"Ne güneş aya yetişebilir, ne de gece gündüzü geçebilir. Her biri bir yörüngede yüzerler." (Yâsîn, 40)

#ayethatim #ayet""",
  "İllüstrasyonlu ayet kartı: yarısı gündüz yarısı gece bir gökyüzü panosunda iki kesik çizgili yörünge, birinde güneş, diğerinde hilalden dolunaya ay evreleri; etiketler 'Güneş akar (38)' ve 'Ay'ın menzilleri (39)'; üstte Yâsîn 40'ın Arapçası ve meali."))

# ------------------------------------------------------------------ Pazar 3
G.append(g("2027-01-03", "07:00", "07:00", "Sabah kartı (grafik)", "Rûm 30/21", [(30, 21)],
  "2027-01/2027-01-03-0700.png", f"""
Bir yuvayı ayakta tutan nedir?

"Kaynaşmanız için size kendi (cinsi)nizden eşler yaratıp aranızda sevgi ve merhamet peyda etmesi de O'nun (varlığının) delillerindendir. Doğrusu bunda, iyi düşünen bir kavim için ibretler vardır." (Rûm, 21)

Ayet sevgi ile merhameti birlikte anar ve bunu üzerinde düşünülecek bir delil olarak sunar.

{C} Bu ayeti göndermek istediğiniz birini yorumlarda etiketleyin.
{K} Kaydedin.

#ayethatim #kuran #aile""", """
"Kaynaşmanız için size kendi (cinsi)nizden eşler yaratıp aranızda sevgi ve merhamet peyda etmesi de O'nun (varlığının) delillerindendir." (Rûm, 21)

#ayethatim #aile""",
  "Sabah kartı: kâğıt zeminde 'Aranızda sevgi ve merhamet' başlığı; kesişen iki daire, kırmızı 'Sevgi' ve koyu 'Merhamet', kesişimde bir kalp; altta Rûm 21'in meali.",
  "videolar/2027-01/2027-01-03-0700-sabah-rum.mp4"))

G.append(g("2027-01-03", "20:30", "13:00", "Esmâ-i Hüsnâ", "Nûh 71/10–12 (Gaffâr)", [(71, 10), (71, 11), (71, 12), (20, 82)],
  "2027-01/2027-01-03-2030.png", f"""
Hz. Nûh kavmine neyi tavsiye etti?

"Dedim ki: Rabbinizden mağfiret dileyin; çünkü O çok bağışlayıcıdır.
(Mağfiret dileyin ki,) üzerinize gökten bol bol yağmur indirsin,
Mallarınızı ve oğullarınızı çoğaltsın, size bahçeler ihsan etsin, sizin için ırmaklar akıtsın." (Nûh, 10–12)

10. ayetteki "çok bağışlayıcı", Arapçada Gaffâr ismidir. Aynı isim Tâhâ 82'de de geçer: "Şu da muhakkak ki ben, tevbe eden, inanan ve yararlı iş yapan, sonra (böylece) doğru yolda giden kimseyi bağışlarım."

{C} Yorumlara bir dua bırakın.
{K} Kaydedin.

#ayethatim #esmaulhusna #kuran""", """
Gaffâr: çok bağışlayan.

"Dedim ki: Rabbinizden mağfiret dileyin; çünkü O çok bağışlayıcıdır." (Nûh, 10)

Hz. Nûh'un kavmine söyledikleri.

#ayethatim #esmaulhusna""",
  "Esmâ-i Hüsnâ kartı: büyük yazıyla 'Gaffâr', altında 'Çok bağışlayan'; bir bulut, yağan yağmur, ırmak kenarında ağaçlar ve yeşil bir bahçe; altta Nûh 10'dan meal."))

PLAN = {"hafta": "2026-W53", "onay": False,
        "not": "28 Aralık 2026 – 3 Ocak 2027. Günün Duası serisi durdu (24 Aralık, kullanıcı); yerine sabah kartı: kısa güçlü ayet cümlesi + güçlü görsel, ayrı renk konsepti. Sabah kartları Instagram ve Facebook'ta 7 sn'lik dikey Reels (video alanı), X'te görsel. Kandil yok (Miraç 4 Ocak Pazartesi akşamı, gelecek hafta).",
        "gonderiler": G}


def _kontrol():
    hata = []
    for p in G:
        kaynak = " ".join(m(s, v) for s, v in p["_ayetler"]).replace("İ", "i").lower()
        kaynak = re.sub(r"\s+", " ", kaynak)
        for alan in ("metin_uzun", "metin_x"):
            t = p[alan]
            for q in re.findall(r'"([^"]{12,})"\s*\(', t):
                q2 = re.sub(r"\s+", " ", q).lower()
                # satır satır alıntılarda her satır ayrı denetlenir
                for parca_ in re.split(r"\n", q):
                    pq = re.sub(r"\s+", " ", parca_).strip().replace("İ", "i").lower()
                    if p["_ayetler"] and pq and pq not in kaynak and not pq.startswith("allah … sever"):
                        hata.append((p["tarih"], p["saat"], alan, parca_[:70]))
            etiket = re.findall(r"#\w+", t)
            if len(etiket) > 3 or "#ayethatim" not in etiket:
                hata.append((p["tarih"], p["saat"], alan, "etiket", etiket))
        xlen = len(re.sub(r"ayethatim\.com", "x" * 23, p["metin_x"]))
        if xlen > 280:
            hata.append((p["tarih"], p["saat"], "x uzun", xlen))
        p["_xlen"] = xlen
    return hata


if __name__ == "__main__":
    h = _kontrol()
    for x in h:
        print("HATA", x)
    for p in G:
        print(p["tarih"], p["saat"], p["seri"], "| X:", p["_xlen"])
    if not h:
        out = json.loads(json.dumps(PLAN, ensure_ascii=False))
        for p in out["gonderiler"]:
            p.pop("_ayetler"); p.pop("_xlen", None)
        json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "planlar", "2026-W53.json"), "w"), ensure_ascii=False, indent=2)
        print("yazıldı")
