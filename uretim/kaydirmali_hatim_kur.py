"""17 Aralık 2026 · Kaydırmalı: "Kendi hatminizi kurun: 4 adım" (site tanıtımı).
Ekran görüntüleri yerel sitedeki örnek hatimden ("Ailece Kur'ân hatmi"; örnek adlar Esma, Murat, Eğmen, Talha, Akif).
Hatim bağlantısı "ayethatim.com/h/…" olarak gizlendi; yönetim bağlantısı kırpımın dışında.
Vurgu çerçeveleri ekran görüntüsündeki öğe sınırları piksel taramasıyla ölçülerek çizilir (kırpım koordinatları)."""
import shutil
from ortak import KOK, DAMLA, isaret, logo, gren, sayfa, cek

CIKTI = KOK.parent / "2026-12"
STIL = """
.etiket { position:absolute; left:0; right:0; text-align:center; font-size:25px; font-weight:700;
  letter-spacing:.26em; text-transform:uppercase; color:var(--altin); }
.etiket::before, .etiket::after { content:""; display:inline-block; width:40px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }
.baslik { position:absolute; left:60px; right:60px; text-align:center; font-family:Lora; font-weight:500;
  font-size:66px; line-height:1.08; color:var(--yazi); }
.baslik i { color:var(--yesil); }
.aciklama { position:absolute; left:90px; right:90px; text-align:center; font-size:33px; line-height:1.32; color:var(--yazi); }
.aciklama b { font-weight:700; }
.ekran { position:absolute; border-radius:36px; overflow:hidden; border:3px solid var(--cizgi);
  box-shadow:0 18px 50px rgba(90,70,10,.14); background:#fffdf6; }
.ekran img { display:block; width:100%; }
.vurgu { position:absolute; border:5px solid var(--yesil); box-shadow:0 0 0 8px rgba(31,122,77,.14); }
.alt { position:absolute; left:0; right:0; bottom:66px; display:flex; justify-content:center; }
.adim { position:absolute; left:0; right:0; display:flex; justify-content:center; gap:14px; }
.adim i { width:16px; height:16px; border-radius:50%; background:var(--cizgi); display:block; }
.adim i.on { background:var(--yesil); width:44px; border-radius:8px; }
.maddeler { position:absolute; left:100px; right:100px; display:flex; flex-direction:column; gap:40px; }
.madde { display:flex; gap:28px; align-items:flex-start; font-size:35px; line-height:1.28; }
.madde b { font-weight:700; color:var(--yesil); }
.madde svg { flex:0 0 46px; margin-top:2px; }
.halka svg { width:120px; height:120px; display:block; }
"""


def ekran(ad, sol, ust, gen, dogal_gen, vurgular=()):
    """Ekran kırpımı + ölçülü vurgu çerçeveleri. vurgular: (x0, y0, x1, y1, yarıçap) kırpım pikselinde."""
    o = gen / dogal_gen
    v = ""
    for x0, y0, x1, y1, r in vurgular:
        pad = 17
        v += (f'<div class="vurgu" style="left:{x0*o-pad:.1f}px; top:{y0*o-pad:.1f}px; width:{(x1-x0)*o+2*pad:.1f}px; '
              f'height:{(y1-y0)*o+2*pad:.1f}px; border-radius:{r*o+pad:.1f}px"></div>')
    return (f'<div class="ekran" style="left:{sol}px; top:{ust}px; width:{gen}px">'
            f'<img src="ekran/{ad}.jpg">{v}</div>')


def noktalar(n, ust=1190):
    return '<div class="adim" style="top:%dpx">%s</div>' % (ust, "".join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, 5)))


def adim_slayt(no, baslik, aciklama, ekran_html, aciklama_ust=228):
    return f"""<div class="etiket" style="top:80px">Adım {no} / 4</div>
<div class="baslik" style="top:126px">{baslik}</div>
<div class="aciklama" style="top:{aciklama_ust}px">{aciklama}</div>
{ekran_html}
{noktalar(no)}
<div class="alt">{logo()}</div>"""


def slaytlar():
    s = {}
    # 1 · kapak
    s[1] = f"""<div class="etiket" style="top:84px">Nasıl yapılır</div>
<div class="baslik" style="top:132px; font-size:84px">Kendi hatminizi<br><i>4 adımda</i> kurun</div>
<div class="aciklama" style="top:350px">Ailenizle, arkadaşlarınızla ya da cemaatinizle<br>cüzleri paylaşın, hatmi birlikte bitirin.</div>
{ekran("hatim-kur-pano-kapak", 270, 480, 540, 750)}
<div class="aciklama" style="top:1186px; font-size:28px; color:var(--soluk); letter-spacing:.06em">KAYDIRIN →</div>
<div class="alt">{logo()}</div>"""
    # 2 · başlık
    s[2] = adim_slayt(1, "Başlık yazın",
        "Menüden <b>Hatimlerim</b>'i açın<br>ve hatminize bir ad verin.",
        ekran("hatim-kur-baslik", 120, 400, 840, 750, [(32, 478, 717, 565, 18)]))
    # 3 · tür
    s[3] = adim_slayt(2, "Türünü seçin",
        "Kur'ân hatmi, meal hatmi, Yâsîn, Fetih,<br>başka bir sure ya da salavat hatmi.",
        ekran("hatim-kur-tur", 170, 400, 740, 750, [(33, 50, 716, 244, 24)]))
    # 4 · paylaş
    s[4] = adim_slayt(3, "Bağlantıyı paylaşın",
        "Size verilen bağlantıyı <b>WhatsApp</b>'tan<br>ya da kopyalayarak gönderin.<br><span style=\"color:var(--yesil)\"><b>Paylaşmak şart değil:</b> isterseniz hatminizi<br>tek başınıza da okuyabilirsiniz.</span>",
        ekran("hatim-kur-paylas", 175, 430, 730, 706, [(32, 460, 673, 565, 24)]))
    # 5 · cüz al
    s[5] = adim_slayt(4, "Herkes cüzünü alır",
        "Bağlantıyı açan boş bir cüze dokunur, adını yazıp<br><b>“Üzerime al”</b> der ve ayet ayet okur.",
        ekran("hatim-kur-al", 150, 420, 780, 706, [(32, 311, 673, 399, 24)]))
    # 6 · pano
    s[6] = f"""<div class="etiket" style="top:80px">Sonra</div>
<div class="baslik" style="top:126px">Hatim birlikte tamamlanır</div>
<div class="aciklama" style="top:228px">Her kutu bir cüz. <b style="color:var(--yesil)">Yeşiller okundu</b>,<br>sarılar alındı, açık renkliler boş.</div>
{ekran("hatim-kur-pano", 250, 360, 580, 750)}
<div class="alt">{logo()}</div>"""
    # 7 · kapanış
    tik = ('<svg width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="22" fill="#1f7a4d"/>'
           '<path d="M13 23.5 L20 30.5 L33 16.5" fill="none" stroke="#fbf7ec" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    maddeler = [
        "<b>Paylaşmak şart değil:</b> hatminizi kimseyle paylaşmadan tek başınıza da okuyabilirsiniz.",
        "Üyelik gerekmez; ücret ve reklam yoktur.",
        "Özel hatimler arama motorlarına kapalıdır; bağlantıyı bilmeyen göremez.",
        "Hatmi kuran kişi kutuları başkaları adına dağıtabilir, telefonla haber verenler adına okundu sayabilir.",
        "Kutu, okuyana ya da bırakana kadar sizde kalır; süre yoktur.",
    ]
    m = '<div class="maddeler" style="top:410px">' + "".join(f'<div class="madde">{tik}<div>{t}</div></div>' for t in maddeler) + '</div>'
    halka = '<div class="halka" style="position:absolute; left:480px; top:96px">' + isaret() + '</div>'
    s[7] = f"""{halka}
<div class="baslik" style="top:250px; font-size:70px">Bilmekte fayda var</div>
{m}
<div class="aciklama" style="top:1150px; font-size:32px; color:var(--soluk)">ayethatim.com · Hatimlerim</div>
<div class="alt">{logo()}</div>"""
    return s


if __name__ == "__main__":
    ciftler = []
    for n, govde in slaytlar().items():
        html = KOK / f"2026-12-17-1300-{n}.html"
        html.write_text(sayfa(gren(op=0.06) + govde, STIL), encoding="utf-8")
        ciftler.append((html, KOK / f"2026-12-17-1300-{n}.png"))
    cek(ciftler)
    CIKTI.mkdir(exist_ok=True)
    for _, png in ciftler:
        shutil.copy(png, CIKTI / png.name)
    print("tamam", len(ciftler))
