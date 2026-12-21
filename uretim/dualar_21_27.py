"""21–27 Aralık 2026 Günün Duası görselleri (gerçekçi sahne + büyütülmüş yazı).
Sahne fotoğrafları Figma'da (Ayet Hatim · Günün Duası görselleri) üretildi; uretim/fotolar/<ad>.jpg.
Arapça ve meal, AyetHatim deposundaki kaynak dosyalardan birebir alınır; DOGRULA bunu denetler."""
import importlib, os, pathlib, re, sys
import gunun_duasi as gd
from kaynak import a, m, parca

FOTO = pathlib.Path(os.environ.get("FOTO_DIZIN", pathlib.Path(__file__).parent / "fotolar"))
TABAN = 600                      # pencere tabanı: önceki haftalardan (640–700) kısa; yazıya yer açar
BUYUK = {"seri_px": 28, "kaynak_px": 34}

GUNLER = [
    ("2026-12-21-0700", "enbiya89", (21, 89), {
        "ar": parca(21, 89, 4, 10),
        "tr": 'Rabbim! <b>Beni yalnız bırakma!</b><br>Sen, varislerin en hayırlısısın',
        "kaynak": "Enbiyâ, 89", "ar_px": 66, "tr_px": 54}),
    ("2026-12-22-0700", "neml19", (27, 19), {
        "ar": parca(27, 19, 5, 18, (14,)),
        "tr": 'Ey Rabbim! Beni, gerek bana gerekse ana-babama<br>verdiğin <b>nimete şükretmeye</b> ve hoşnut olacağın<br>iyi işler yapmaya muvaffak kıl',
        "kaynak": "Neml, 19", "ar_px": 52, "tr_px": 44, "ar_genislik": 1000}),
    ("2026-12-23-0700", "aliimran38", (3, 38), {
        "ar": parca(3, 38, 5, 14, (11,)),
        "tr": 'Rabbim! <b>Bana tarafından hayırlı bir nesil bağışla.</b><br>Şüphesiz sen duayı hakkıyla işitensin',
        "kaynak": "Âl-i İmrân, 38", "ar_px": 64, "tr_px": 46}),
    ("2026-12-24-0700", "kamer10", (54, 10), {
        "ar": parca(54, 10, 2, 4),
        "tr": 'Ben yenik düştüm, <b>bana yardım et!</b>',
        "kaynak": "Kamer, 10", "ar_px": 80, "tr_px": 60}),
    ("2026-12-25-0700", "mumtehine4", (60, 4), {
        "ar": parca(60, 4, 45, 51, (47,)),
        "tr": 'Rabbimiz! <b>Ancak sana dayandık,<br>sana yöneldik.</b> Dönüş de ancak sanadır.',
        "kaynak": "Mümtehine, 4", "ar_px": 64, "tr_px": 48}),
    ("2026-12-26-0700", "ibrahim40", (14, 40), {
        "ar": parca(14, 40, 0, 8, (5,)),
        "tr": '"Ey Rabbim! <b>Beni ve soyumdan gelecekleri<br>namazı devamlı kılanlardan eyle;</b><br>ey Rabbimiz! Duamı kabul et!"',
        "kaynak": "İbrâhîm, 40", "ar_px": 64, "tr_px": 46}),
    ("2026-12-27-0700", "yusuf101", (12, 101), {
        "ar": parca(12, 101, 9, 20, (16,)),
        "tr": 'Ey gökleri ve yeri yaratan! Sen dünyada da ahirette de<br>benim sahibimsin. <b>Beni müslüman olarak öldür<br>ve beni salihler arasına kat!</b>',
        "kaynak": "Yûsuf, 101", "ar_px": 56, "tr_px": 42, "ar_genislik": 980}),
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
