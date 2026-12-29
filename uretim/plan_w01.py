"""2027-W01 (4–10 Ocak 2027) plan dosyası. Tırnak içindeki, ardından kaynak parantezi gelen meal parçaları kaynağa karşı denetlenir."""
import json, os, re
from kaynak import m

C, K = "💬", "🔖"
G = []


def g(tarih, saat, saat_x, seri, kaynak, ayetler, uzun, x, alt, video=None):
    ad = f"{tarih}-{saat.replace(':', '')}"
    d = {"tarih": tarih, "saat": saat, "saat_x": saat_x, "seri": seri, "kaynak": kaynak, "gorsel": f"2027-01/{ad}.png"}
    if video:
        d.update(video=f"videolar/2027-01/{ad}-{video}.mp4", instagram_tur="reel", facebook_tur="reel")
    d.update(metin_uzun=uzun.strip(), metin_x=x.strip(), alt=alt, buffer={"instagram": None, "facebook": None, "x": None}, _ayetler=ayetler)
    G.append(d)


# ---------------------------------------------------------------- Pazartesi 4 (Miraç Kandili)
g("2027-01-04", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Tâhâ 20/14", [(20, 14)], f"""
Namaz sizin için en çok ne demek?

"Muhakkak ki ben, yalnızca ben Allah'ım. Benden başka ilah yoktur. Bana kulluk et; beni anmak için namaz kıl." (Tâhâ, 14)

Bu sözler, kutsal vadi Tuvâ'da Hz. Mûsâ'ya söylenir (Tâhâ, 11–13). Buhârî ve Müslim'deki rivayetlere göre beş vakit namaz da Miraç'ta farz kılındı. Bu akşam Miraç Kandili.

{C} Bugün kimin için dua edeceksiniz? Yorumlara yazın.
{K} Haftaya başlarken kaydedin.

#ayethatim #namaz #mirac""", """
"Bana kulluk et; beni anmak için namaz kıl." (Tâhâ, 14)

Buhârî ve Müslim'deki rivayetlere göre beş vakit namaz Miraç'ta farz kılındı. Bu akşam Miraç Kandili.

#ayethatim #mirac""",
  "Sabah kartı: eski bir taş caminin loş zemininde, pencereden vuran sabah ışığında serili kırmızı bir seccade; üstte Tâhâ 14'ün meali.", "sabah-taha")

g("2027-01-04", "09:30", "09:30", "Özel gün: Miraç Kandili", "Necm 53/18", [(53, 13), (53, 14), (53, 18)], f"""
Miraç kelimesinin "merdiven" anlamına geldiğini biliyor muydunuz?

"Andolsun o, Rabbinin en büyük ayetlerinden bir kısmını gördü." (Necm, 18)

İsrâ, Hz. Peygamber'in bir gece Mescid-i Harâm'dan Mescid-i Aksâ'ya götürülmesidir; İsrâ suresinin ilk ayetinde anlatılır. Miraç ise oradan göklere yükselişidir. Kelime, "yükselmek" anlamındaki urûc kökünden gelir; "yükselme vasıtası, merdiven" demektir (TDV İslâm Ansiklopedisi). Necm suresinin 13–18. ayetlerinin de bu olayla ilgili olduğu kabul edilir.

Miraç Kandiliniz mübarek olsun.

{C} Bu gece için bir dua bırakın.
{K} Kaydedin, sevdiklerinizle paylaşın.

#ayethatim #miraçkandili #kandil""", """
Miraç Kandiliniz mübarek olsun.

"Andolsun o, Rabbinin en büyük ayetlerinden bir kısmını gördü." (Necm, 18)

Miraç: "yükselme vasıtası, merdiven".

#ayethatim #MiraçKandili""",
  "Miraç Kandili kartı: yıldızlı yeşil gecede solda Kâbe, sağda kurşuni kubbeli Mescid-i Aksâ; aralarında noktalı ışıklı bir yol, Mescid-i Aksâ'dan göğe yükselen ışık; 'Kandiliniz mübarek olsun', Necm 18'in Arapçası ve meali, isrâ ve miracın kısa tanımı.")

# ---------------------------------------------------------------- Salı 5
g("2027-01-05", "07:00", "07:00", "Sabah kartı (grafik)", "Zilzâl 99/7–8", [(99, 6), (99, 7), (99, 8)], f"""
"Bu kadarcık şeyden ne olur?" dediğiniz bir iyilik var mı?

"Kim zerre miktarı hayır yapmışsa onu görür. Kim de zerre miktarı şer işlemişse onu görür." (Zilzâl, 7–8)

Bu iki ayet, Zilzâl suresinin son ayetleridir. Hemen öncesinde insanların amellerini görmek için geri dönüp geldiği gün anlatılır (Zilzâl, 6). Görseldeki "zerre" kelimesi bu yüzden küçücük.

{C} Bugün yapacağınız küçük bir iyiliği yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #iyilik""", """
"Kim zerre miktarı hayır yapmışsa onu görür. Kim de zerre miktarı şer işlemişse onu görür." (Zilzâl, 7–8)

Zilzâl suresinin son iki ayeti.

#ayethatim #ayet""",
  "Sabah kartı: kâğıt zeminde çok büyük harflerle 'Kim zerre miktarı hayır yapmışsa onu görür'; 'zerre' kelimesi küçücük ve kırmızı; altta Zilzâl 8'in meali.", "sabah-zilzal")

g("2027-01-05", "20:30", "13:00", "Esmâ-i Hüsnâ", "Zâriyât 51/58; Ankebût 29/60 (Rezzâk)", [(51, 58), (29, 60)], f"""
Yuvasında bekleyen yavru kuş, rızkının nereden geleceğini bilir mi?

"Şüphesiz rızık veren, güç ve kuvvet sahibi olan ancak Allah'tır." (Zâriyât, 58)

"Nice canlı var ki, rızkını (yanında) taşımıyor. Onlara da size de rızık veren Allah'tır. O, her şeyi işitir ve bilir." (Ankebût, 60)

İlk ayette "rızık veren" diye çevrilen kelime, Arapçada er-Rezzâk ismidir.

{C} Bugün hangi nimet için şükrediyorsunuz? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #esmaulhusna #rızık""", """
Rezzâk: bütün canlılara rızık veren.

"Nice canlı var ki, rızkını (yanında) taşımıyor. Onlara da size de rızık veren Allah'tır." (Ankebût, 60)

#ayethatim #esmaulhusna""",
  "Esmâ-i Hüsnâ kartı: büyük yazıyla 'Rezzâk', altında 'Bütün canlılara rızık veren'; ağzında başakla yuvadaki üç yavrusuna uçan yeşil bir kuş; altta Zâriyât 58'in meali.", "rezzak")

# ---------------------------------------------------------------- Çarşamba 6
g("2027-01-06", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Kâf 50/16", [(50, 16)], f"""
Kimseye anlatamadığınız bir düşünceniz var mı?

"Andolsun, insanı biz yarattık ve nefsinin kendisine fısıldadıklarını biliriz ve biz ona şah damarından daha yakınız." (Kâf, 16)

Ayette "şah damarı" için geçen kelime hablü'l-verîd'dir. "Habl" Arapçada "ip" demektir; Kur'ân'da "damar" anlamında yalnızca bu ayette kullanılır (TDV İslâm Ansiklopedisi).

{C} Bu ayet size ne hissettiriyor? Yorumlara yazın.
{K} Zor bir günde yeniden okumak için kaydedin.

#ayethatim #kuran #ayet""", """
"Andolsun, insanı biz yarattık ve nefsinin kendisine fısıldadıklarını biliriz ve biz ona şah damarından daha yakınız." (Kâf, 16)

#ayethatim #ayet""",
  "Sabah kartı: uçsuz bucaksız yıldızlı bir gecede, tepede arkası dönük tek başına oturan küçük bir insan silueti ve uzakta köy ışıkları; üstte Kâf 16'nın meali.", "sabah-kaf")

g("2027-01-06", "20:30", "13:00", "İllüstrasyonlu ayet (Kur'ân'da bir misal)", "Nûr 24/35", [(24, 35)], f"""
Işığı anlatmak için bir kandil nasıl çizilirdi?

"Allah, göklerin ve yerin nurudur. O'nun nurunun temsili, içinde lamba bulunan bir kandillik gibidir. O lamba kristal bir fanus içindedir; o fanus da sanki inciye benzer bir yıldız gibidir ki, doğuya da, batıya da nisbet edilemeyen mübarek bir ağaçtan, yani zeytinden (çıkan yağdan) tutuşturulur. Onun yağı, neredeyse, kendisine ateş değmese dahi ışık verir. (Bu,) nur üstüne nurdur. Allah dilediği kimseyi nuruna eriştirir. Allah insanlara (işte böyle) temsiller getirir. Allah her şeyi bilir." (Nûr, 35)

"Nur ayeti" diye bilinir; Nûr suresi adını bu ayetten alır. Görsel, ayetteki misalin parçalarını gösterir: kandillik, kristal fanus, lamba ve zeytin yağı.

{C} Ayetin en çok hangi kısmı aklınızda kaldı? Yorumlara yazın.
{K} Yeniden okumak için kaydedin.

#ayethatim #kuran #nur""", """
"Allah, göklerin ve yerin nurudur. O'nun nurunun temsili, içinde lamba bulunan bir kandillik gibidir." (Nûr, 35)

Nûr suresi adını bu ayetten alır.

#ayethatim #ayet""",
  "Kur'ân'da bir misal kartı: kemerli bir nişte cam fanus içinde yanan kandil; etiketler Kandillik, Kristal fanus, Lamba, Zeytin yağı; üstte Nûr 35'in başı Arapça ve mealiyle, altta 'nur üstüne nurdur'.")

# ---------------------------------------------------------------- Perşembe 7
g("2027-01-07", "07:00", "07:00", "Sabah kartı (grafik)", "Haşr 59/18", [(59, 18)], f"""
Yarın için neler hazırladınız?

"Ey iman edenler! Allah'tan korkun ve herkes, yarına ne hazırladığına baksın. Allah'tan korkun, çünkü Allah, yaptıklarınızdan haberdardır." (Haşr, 18)

Tefsirlerde ayetteki "yarın" ile ahiretin kastedildiği belirtilir. Ahiretin "yarın" diye anılması, onun ne kadar yakın olduğunu düşündürür.

{C} Bugünden yarına bırakmak istediğiniz bir iyiliği yazın.
{K} Kaydedin.

#ayethatim #kuran #ayet""", """
"Ey iman edenler! Allah'tan korkun ve herkes, yarına ne hazırladığına baksın." (Haşr, 18)

Tefsirlerde "yarın" ile ahiretin kastedildiği belirtilir.

#ayethatim #ayet""",
  "Sabah kartı: kâğıt zeminde bir takvim; üstteki 'Bugün' yaprağı koparılmış, altından büyük kırmızı harflerle 'Yarın' görünüyor; üstte Haşr 18'in meali.", "sabah-hasr")

g("2027-01-07", "20:30", "13:00", "Site tanıtımı", "Zikirmatik", [], f"""
Tesbihiniz yanınızda değilken zikrinizi nasıl sayıyorsunuz?

Ayet Hatim'deki Zikirmatik'te:

1. Zikri seçin: Sübhânallah, Elhamdülillah, Allâhu ekber ve diğerleri; her biri okunuşu, Arapçası ve anlamıyla.
2. Büyük butona dokunarak sayın.
3. Butonun çevresindeki 33 tane dolunca bir tur tamamlanır.

Kendi zikrinizi de ekleyebilirsiniz. Sayılar yalnızca cihazınızda tutulur.

ayethatim.com/zikirmatik · Üyelik yok, ücretsiz, reklamsız.

{C} En çok hangi zikri çekiyorsunuz? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #zikir #tesbih""", """
Tesbihiniz yanınızda değilse: Ayet Hatim'de Zikirmatik.

Zikri seçin, dokunarak sayın; 33 tanede bir tur tamamlanır. Üyelik yok, ücretsiz, reklamsız.

ayethatim.com/zikirmatik

#ayethatim #zikir""",
  "Site tanıtım kartı: 'Tesbihiniz her an yanınızda' başlığı; Sübhânallah zikri Arapçası ve anlamıyla; çevresinde 33 tane olan, 21'i dolu yeşil sayaç butonu; üç adım: Zikri seçin, Dokunarak sayın, 33'te bir tur; ayethatim.com/zikirmatik.")

# ---------------------------------------------------------------- Cuma 8
g("2027-01-08", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Âl-i İmrân 3/103", [(3, 103)], f"""
İnce lifler bir araya gelince ne olur?

"Hep birlikte Allah'ın ipine (İslam'a) sımsıkı yapışın; parçalanmayın. Allah'ın size olan nimetini hatırlayın: Hani siz birbirinize düşman kişileridiniz de O, gönüllerinizi birleştirmişti ve O'nun nimeti sayesinde kardeş kimseler olmuştunuz. Yine siz bir ateş çukurunun tam kenarında iken oradan da sizi O kurtarmıştı. İşte Allah size ayetlerini böyle açıklar ki doğru yolu bulasınız." (Âl-i İmrân, 103)

Müfessirler "Allah'ın ipi" ifadesini mecaz kabul eder; Allah'ın kitabı, Allah'ın dini gibi anlamlarla açıklarlar (TDV İslâm Ansiklopedisi).

{C} Bu cuma kiminle arayı düzeltmek istersiniz? Yorumlara yazın.
{K} Kaydedin. Hayırlı cumalar.

#ayethatim #kuran #cuma""", """
"Hep birlikte Allah'ın ipine (İslam'a) sımsıkı yapışın; parçalanmayın." (Âl-i İmrân, 103)

Hayırlı cumalar.

#ayethatim #cuma""",
  "Sabah kartı: karanlık zeminde, yandan vuran ışıkta lifleri parlayan kalın bükülmüş bir halatın yakın çekimi; üstte Âl-i İmrân 103'ün meali.", "sabah-aliimran")

g("2027-01-08", "10:30", "10:30", "Cuma", "Ahzâb 33/56", [(33, 56)], f"""
Salavat getirdiğinizde aslında ne söylemiş oluyorsunuz?

"Allah ve melekleri, Peygamber'e çok salevat getirirler. Ey müminler! Siz de ona salevat getirin ve tam bir teslimiyetle selam verin." (Ahzâb, 56)

Salavat, "salât" kelimesinin çoğuludur. Tefsirlerde genel olarak şöyle açıklanır: Allah'ın salâtı rahmeti, meleklerin salâtı dua ve istiğfarları, müminlerin salâtı ise dualarıdır. Görselin ortasında "Allahümme salli alâ Muhammed" yazar: "Allah'ım, Muhammed'e salât eyle."

{C} Yorumlara bir salavat bırakın.
{K} Kaydedin. Hayırlı cumalar.

#ayethatim #salavat #cuma""", """
"Ey müminler! Siz de ona salevat getirin ve tam bir teslimiyetle selam verin." (Ahzâb, 56)

Allahümme salli alâ Muhammed: "Allah'ım, Muhammed'e salât eyle."

Hayırlı cumalar.

#ayethatim #cuma""",
  "Cuma kartı: Ahzâb 56'nın Arapçası ve meali; altta yaprak süslemeli yeşil bir madalyon içinde Arapça 'Allahümme salli alâ Muhammed'; üç kısa açıklama: Allah'ın salâtı rahmeti, meleklerin salâtı dua ve istiğfarları, müminlerin salâtı duaları.")

# ---------------------------------------------------------------- Cumartesi 9
g("2027-01-09", "07:00", "07:00", "Sabah kartı (fotoğraflı)", "Kasas 28/77", [(28, 77)], f"""
Elinizdekinin yarısını en son kiminle paylaştınız?

"Allah'ın sana verdiğinden (O'nun yolunda harcayarak) ahiret yurdunu iste; ama dünyadan da nasibini unutma. Allah sana ihsan ettiği gibi, sen de (insanlara) iyilik et. Yeryüzünde bozgunculuğu arzulama. Şüphesiz ki Allah, bozguncuları sevmez." (Kasas, 77)

Bu sözleri, hazineleriyle bilinen Karun'a kavmi söyler (Kasas, 76). Ayet dünyadan el çekmeyi istemez; "dünyadan da nasibini unutma" der.

{C} Bu hafta sonu yapacağınız bir iyiliği yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #iyilik""", """
"Allah sana ihsan ettiği gibi, sen de (insanlara) iyilik et." (Kasas, 77)

Bu sözleri, hazineleriyle bilinen Karun'a kavmi söyler.

#ayethatim #ayet""",
  "Sabah kartı: ahşap masada keten örtü üzerinde ikiye bölünmüş, buharı tüten köy ekmeği; üstte Kasas 77'den meal.", "sabah-kasas")

g("2027-01-09", "20:30", "13:00", "Simgeli liste", "Mü'minûn 23/1–11", [(23, v) for v in (1, 2, 3, 4, 5, 8, 9, 10, 11)], f"""
Kur'ân, kurtuluşa eren müminleri nasıl anlatır?

"Gerçekten müminler kurtuluşa ermiştir;" (Mü'minûn, 1)
"Onlar ki, namazlarında huşu içindedirler;" (Mü'minûn, 2)
"Onlar ki, boş ve yararsız şeylerden yüz çevirirler;" (Mü'minûn, 3)
"Onlar ki, zekatı verirler;" (Mü'minûn, 4)
"Ve onlar ki, iffetlerini korurlar;" (Mü'minûn, 5)
"Yine onlar (o müminler) ki, emanetlerine ve ahidlerine riayet ederler;" (Mü'minûn, 8)
"Ve onlar ki, namazlarına devam ederler." (Mü'minûn, 9)

Liste namazla başlar, namazla biter. Ardından Firdevs'e varis olacakları bildirilir (Mü'minûn, 10–11).

{C} Bu altısından hangisine daha çok özen göstermek istersiniz? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #mümin""", """
Mü'minûn suresinde müminler:
• Namazlarında huşu içindedirler
• Boş şeylerden yüz çevirirler
• Zekatı verirler
• İffetlerini korurlar
• Emanetlerine ve ahidlerine riayet ederler
• Namazlarına devam ederler

#ayethatim #ayet""",
  "Simgeli liste kartı: Mü'minûn 1'in Arapçası ve 'Gerçekten müminler kurtuluşa ermiştir'; altında simgelerle altı özellik: namazlarında huşu içindedirler, boş ve yararsız şeylerden yüz çevirirler, zekatı verirler, iffetlerini korurlar, emanetlerine ve ahidlerine riayet ederler, namazlarına devam ederler.")

# ---------------------------------------------------------------- Pazar 10
g("2027-01-10", "07:00", "07:00", "Sabah kartı (grafik)", "İsrâ 17/37", [(17, 37), (31, 18)], f"""
Bir dağın karşısında kendinizi nasıl hissedersiniz?

"Yeryüzünde böbürlenerek dolaşma. Çünkü sen (ağırlık ve azametinle) ne yeri yarabilir ne de dağlarla ululuk yarışına girebilirsin." (İsrâ, 37)

Benzer bir öğüdü Lokmân da oğluna verir: "Küçümseyerek insanlardan yüz çevirme ve yeryüzünde böbürlenerek yürüme." (Lokmân, 18)

{C} Görseldeki küçük insanı fark ettiniz mi? Yorumlara yazın.
{K} Kaydedin.

#ayethatim #kuran #tevazu""", """
"Yeryüzünde böbürlenerek dolaşma. Çünkü sen (ağırlık ve azametinle) ne yeri yarabilir ne de dağlarla ululuk yarışına girebilirsin." (İsrâ, 37)

#ayethatim #ayet""",
  "Sabah kartı: kâğıt tonlarında yükselen büyük dağlar ve eteklerinde küçücük kırmızı bir insan; üstte İsrâ 37'nin meali.", "sabah-isra")

g("2027-01-10", "20:30", "13:00", "Bir ayet, bir mola (metafor)", "Bakara 2/263", [(2, 263), (2, 262)], f"""
Güzel bir söz mü ağır basar, incitilerek verilen sadaka mı?

"Güzel söz ve bağışlama, arkasından incitme gelen sadakadan daha iyidir. Allah zengindir, acelesi de yoktur." (Bakara, 263)

Bir önceki ayet, verdiğini başa kakmayanları anar: "Mallarını Allah yolunda harcayıp da arkasından başa kakmayan, fakirlerin gönlünü kırmayan kimseler var ya, onların Allah katında has mükafatları vardır. Onlar için korku yoktur, üzüntü de çekmeyeceklerdir." (Bakara, 262)

{C} Size iyi gelen bir sözü yorumlara yazın.
{K} Kaydedin, bir dostunuzla paylaşın.

#ayethatim #kuran #güzelsöz""", """
"Güzel söz ve bağışlama, arkasından incitme gelen sadakadan daha iyidir. Allah zengindir, acelesi de yoktur." (Bakara, 263)

#ayethatim #ayet""",
  "Bir ayet, bir mola kartı: bir terazi; ağır basan kefede kalpli yeşil bir konuşma balonu ('Güzel söz ve bağışlama'), havada kalan kefede madeni paralar ('Arkasından incitme gelen sadaka'); üstte Bakara 263'ün Arapçası ve meali.", "bakara-263")

PLAN = {"hafta": "2027-W01", "onay": True,
        "not": "4–10 Ocak 2027. Pazartesi Miraç Kandili: 09:30 kandil kartı dönüşümlü içeriğin yerine geçer. Aynı gün 13:00'te diğer sohbetin İsrâ 17/1 Reels'i olduğu için kandil kartında Necm 18 kullanıldı. Perşembe 13:00'te 'Salavat hatmi' kaydırmalısı var; 20:30 tanıtımı bu yüzden Zikirmatik. Deneme: salı ve pazar akşam kartları da Instagram/Facebook'ta Reels.",
        "gonderiler": G}


def kontrol():
    hata = []
    n = lambda t: re.sub(r"\s+", " ", t).strip().replace("İ", "i").lower()
    for p in G:
        kaynak = n(" ".join(m(s, v) for s, v in p["_ayetler"]))
        for alan in ("metin_uzun", "metin_x"):
            t = p[alan]
            for q in re.findall(r'"([^"]{12,})"\s*\(', t):
                if n(q) not in kaynak:
                    hata.append((p["tarih"], p["saat"], alan, q[:70]))
            e = re.findall(r"#\w+", t)
            if len(e) > 3 or "#ayethatim" not in e:
                hata.append((p["tarih"], alan, "etiket", e))
        p["_x"] = len(re.sub(r"ayethatim\.com\S*", "x" * 23, p["metin_x"]))
        if p["_x"] > 280:
            hata.append((p["tarih"], p["saat"], "X uzun", p["_x"]))
    return hata


if __name__ == "__main__":
    h = kontrol()
    for x in h:
        print("HATA", x)
    for p in G:
        print(p["tarih"], p["saat"], p["seri"], "| X:", p["_x"], "| uzun:", len(p["metin_uzun"]))
    if not h:
        out = {**PLAN, "gonderiler": [{k: v for k, v in p.items() if not k.startswith("_")} for p in G]}
        json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "planlar", "2027-W01.json"), "w"), ensure_ascii=False, indent=2)
        print("yazıldı")
