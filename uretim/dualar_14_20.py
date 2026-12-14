"""14–20 Aralık 2026 Günün Duası görselleri (gerçekçi sahne + büyütülmüş yazı).
Sahne fotoğrafları Figma'da (Ayet Hatim · Günün Duası görselleri) üretildi; uretim/fotolar/<ad>.jpg.
Arapça ve meal, AyetHatim deposundaki kaynak dosyalardan birebir alınır; DOGRULA bunu denetler."""
import importlib, os, pathlib, re, sys
import gunun_duasi as gd
from kaynak import a, m, parca

FOTO = pathlib.Path(os.environ.get("FOTO_DIZIN", pathlib.Path(__file__).parent / "fotolar"))
TABAN = 600                      # pencere tabanı: önceki haftalardan (640–700) kısa; yazıya yer açar
BUYUK = {"seri_px": 28, "kaynak_px": 34}

GUNLER = [
    ("2026-12-14-0700", "kasas", (28, 24), {
        "ar": parca(28, 24, 7, 14),
        "tr": 'Rabbim! Doğrusu <b>bana indireceğin<br>her hayra (lütfuna) muhtacım.</b>',
        "kaynak": "Kasas, 24", "ar_px": 68, "tr_px": 54}),
    ("2026-12-15-0700", "kehf", (18, 10), {
        "ar": parca(18, 10, 6, 15, (10,)),
        "tr": 'Rabbimiz! <b>Bize tarafından rahmet ver</b> ve bize,<br>(şu) durumumuzdan <b>bir kurtuluş yolu hazırla!</b>',
        "kaynak": "Kehf, 10", "ar_px": 62, "tr_px": 46, "ar_genislik": 960}),
    ("2026-12-16-0700", "isra", (17, 24), {
        "ar": parca(17, 24, 7, 11),
        "tr": '"Rabbim! Küçüklüğümde onlar beni<br>nasıl yetiştirmişlerse, <b>şimdi de sen<br>onlara (öyle) rahmet et!</b>"',
        "kaynak": "İsrâ, 24", "ar_px": 66, "tr_px": 50}),
    ("2026-12-17-0700", "bakara286", (2, 286), {
        "ar": parca(2, 286, 30, 37),
        "tr": 'Ey Rabbimiz! <b>Bize gücümüzün<br>yetmediği işler de yükleme!</b>',
        "kaynak": "Bakara, 286", "ar_px": 68, "tr_px": 54}),
    ("2026-12-18-0700", "hasr", (59, 10), {
        "ar": parca(59, 10, 5, 18, (11,)),
        "tr": 'Rabbimiz! Bizi ve bizden önce gelip geçmiş<br>imanlı kardeşlerimizi bağışla; <b>kalplerimizde,<br>iman edenlere karşı hiçbir kin bırakma!</b>',
        "kaynak": "Haşr, 10", "ar_px": 56, "tr_px": 44, "ar_genislik": 980}),
    ("2026-12-19-0700", "muminun", (23, 118), {
        "ar": parca(23, 118, 0, 6),
        "tr": 'De ki: <b>Bağışla ve merhamet et Rabbim!</b><br>Sen merhametlilerin en iyisisin.',
        "kaynak": "Mü'minûn, 118", "ar_px": 66, "tr_px": 52}),
    ("2026-12-20-0700", "tahrim", (66, 8), {
        "ar": parca(66, 8, 35, 45, (40,)),
        "tr": '"Ey Rabbimiz! <b>Nurumuzu bizim için tamamla,</b><br>bizi bağışla; çünkü sen her şeye kadirsin"',
        "kaynak": "Tahrîm, 8", "ar_px": 64, "tr_px": 48}),
]


def DOGRULA():
    temiz = lambda t: re.sub(r"<[^>]+>", " ", t).replace('"', "").split()
    for ad, _, (su, ay), c in GUNLER:
        assert " ".join(temiz(c["ar"])) in a(su, ay), (ad, "ar")
        tr = " ".join(temiz(c["tr"])).rstrip(".!")   # sondaki nokta/ünlem görselde cümleyi kapatır
        assert tr in m(su, ay), (ad, "tr", tr)
    print("kaynak denetimi: tamam")


if __name__ == "__main__":
    DOGRULA()
    secili = sys.argv[1:]
    for ad, foto, _, icerik in GUNLER:
        if secili and ad not in secili: continue
        yol = next(FOTO.glob(foto + ".*"))
        importlib.reload(gd)
        gd.TABAN = TABAN
        gd.ICERIK = {**BUYUK, **icerik}
        gd.SAHNE = gd.foto_sahne(yol)
        gd.uret(ad)
        print("ok", ad, yol.name)
