"""11–13 Aralık Günün Duası görselleri."""
import importlib
import gunun_duasi as gd
import sahneler as s

GUNLER = [
    ("2026-12-11-0700", s.sahne_aile_yuvasi, 612, {
        "ar": "رَبَّنَا هَبْ لَنَا مِنْ اَزْوَاجِنَا وَذُرِّیَّاتِنَا قُرَّةَ اَعْیُنٍ<br>وَاجْعَلْنَا لِلْمُتَّقٖینَ اِمَامًا",
        "tr": 'Rabbimiz! <b>Bize gözümüzü aydınlatacak eşler<br>ve zürriyetler bağışla</b> ve bizi<br>takva sahiplerine önder kıl!',
        "kaynak": "Furkân, 74", "ar_px": 46, "tr_px": 40, "ar_genislik": 900}),
    ("2026-12-12-0700", s.sahne_dogru_yol, 612, {
        "ar": "رَبَّنَا لَا تُزِغْ قُلُوبَنَا بَعْدَ اِذْ هَدَیْتَنَا<br>وَهَبْ لَنَا مِنْ لَدُنْكَ رَحْمَةًۚ اِنَّكَ اَنْتَ الْوَهَّابُ",
        "tr": 'Rabbimiz! <b>Bizi doğru yola ilettikten sonra<br>kalplerimizi eğriltme.</b> Bize tarafından rahmet<br>bağışla. Lütfu en bol olan sensin.',
        "kaynak": "Âl-i İmrân, 8", "ar_px": 46, "tr_px": 40, "ar_genislik": 900}),
    ("2026-12-13-0700", s.sahne_ilim, 700, {
        "ar": "وَقُلْ رَبِّ زِدْنٖی عِلْمًا",
        "tr": '"Rabbim, <b>benim ilmimi artır</b>"',
        "kaynak": "Tâhâ, 114", "ar_px": 64, "tr_px": 54}),
]

for ad, sahne, taban, icerik in GUNLER:
    importlib.reload(gd)
    gd.TABAN = taban
    gd.ICERIK = icerik
    gd.SAHNE = sahne
    gd.uret(ad)
    print("ok", ad)
