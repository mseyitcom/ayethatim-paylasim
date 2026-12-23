"""24 Aralık 2026 · Kaydırmalı: "Sık sorulanlar" (site tanıtımı).
Cevaplar sitenin Hakkında sayfasındaki "Sık sorulanlar" ve "Nasıl çalışır?" metinlerinden kısaltılarak alındı.
Aynı gün 20:30'da "Bir ayet okuyun, anlamını da öğrenin" tanıtım görseli olduğu için meal sorusu kısa tutuldu,
"yalnızca meali okumak hatme sayılmaz" bilgisine odaklanıldı."""
import os
import shutil
os.environ.setdefault("AYETHATIM_KAYNAK", "/home/claude/ayethatim/data/kaynak")
from ortak import KOK, isaret, logo, gren, sayfa, cek
from kaynak import a, m

CIKTI = KOK.parent / "2026-12"
AD = "2026-12-24-1300"
STIL = """
.etiket { position:absolute; left:0; right:0; text-align:center; font-size:25px; font-weight:700;
  letter-spacing:.26em; text-transform:uppercase; color:var(--altin); }
.etiket::before, .etiket::after { content:""; display:inline-block; width:40px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }
.baslik { position:absolute; left:70px; right:70px; text-align:center; font-family:Lora; font-weight:500;
  font-size:62px; line-height:1.1; color:var(--yazi); }
.baslik i { color:var(--yesil); }
.cevap { position:absolute; left:90px; right:90px; text-align:center; font-size:38px; line-height:1.36; color:var(--yazi); }
.cevap b { font-weight:700; color:var(--yesil); }
.alt { position:absolute; left:0; right:0; bottom:66px; display:flex; justify-content:center; }
.adim { position:absolute; left:0; right:0; display:flex; justify-content:center; gap:14px; }
.adim i { width:16px; height:16px; border-radius:50%; background:var(--cizgi); display:block; }
.adim i.on { background:var(--yesil); width:44px; border-radius:8px; }
.kart { position:absolute; box-sizing:border-box; border-radius:30px; background:#fffdf6; border:3px solid var(--cizgi);
  box-shadow:0 16px 44px rgba(90,70,10,.12); }
.hap { display:inline-flex; align-items:center; gap:16px; border-radius:999px; font-weight:700; }
.yesil { background:var(--yesil); color:#fbf7ec; }
.lbl { font-size:24px; font-weight:700; letter-spacing:.16em; text-transform:uppercase; color:var(--soluk); }
.liste { position:absolute; left:90px; right:90px; display:flex; flex-direction:column; gap:26px; }
.satir { display:flex; align-items:center; gap:26px; background:#fffdf6; border:3px solid var(--cizgi); border-radius:24px;
  padding:26px 32px; font-size:36px; font-weight:600; box-shadow:0 8px 22px rgba(90,70,10,.08); }
.satir .no { flex:0 0 52px; height:52px; border-radius:50%; background:var(--yesil); color:#fbf7ec; display:flex;
  align-items:center; justify-content:center; font-family:Figtree; font-weight:800; font-size:28px; }
.ar { text-align:center; line-height:1.6; color:var(--yazi); }
.halka svg { width:120px; height:120px; display:block; }
"""

TIK = ('<svg width="{s}" height="{s}" viewBox="0 0 46 46"><circle cx="23" cy="23" r="22" fill="#1f7a4d"/>'
       '<path d="M13 23.5 L20 30.5 L33 16.5" fill="none" stroke="#fbf7ec" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CARPI = ('<svg width="{s}" height="{s}" viewBox="0 0 46 46"><circle cx="23" cy="23" r="22" fill="#b58c24"/>'
         '<path d="M15.5 15.5 L30.5 30.5 M30.5 15.5 L15.5 30.5" stroke="#fbf7ec" stroke-width="4.5" stroke-linecap="round"/></svg>')


def ikon(yol, s=84, renk="#1f7a4d"):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{renk}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{yol}</svg>')


def noktalar(n, ust=1190):
    return '<div class="adim" style="top:%dpx">%s</div>' % (ust, "".join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, 6)))


def soru(no, baslik, cizim, cevap, cevap_ust=800):
    return f"""<div class="etiket" style="top:80px">Soru {no} / 5</div>
<div class="baslik" style="top:126px">{baslik.replace(" dedim, ne ", " dedim,<br>ne ")}</div>
{cizim}
<div class="cevap" style="top:{cevap_ust}px">{cevap}</div>
{noktalar(no)}
<div class="alt">{logo()}</div>"""


SORULAR = [
    "Üye olmam gerekiyor mu?",
    "“Okudum”a neden hemen basamıyorum?",
    "Yalnızca meali okusam olur mu?",
    "Başka cihazda katkım neden görünmüyor?",
    "Yanlışlıkla “Okudum” dedim, ne yapabilirim?",
]


def slaytlar():
    s = {}
    # 1 · kapak
    liste = '<div class="liste" style="top:390px">' + "".join(
        f'<div class="satir"><span class="no">{i}</span><span>{q}</span></div>' for i, q in enumerate(SORULAR, 1)) + "</div>"
    s[1] = f"""<div class="etiket" style="top:84px">Ayet Hatim</div>
<div class="baslik" style="top:132px; font-size:92px">Sık sorulanlar</div>
<div class="cevap" style="top:262px; color:var(--soluk)">5 soru, kısa cevaplar</div>
{liste}
<div class="cevap" style="top:1186px; font-size:28px; color:var(--soluk); letter-spacing:.06em">KAYDIRIN →</div>
<div class="alt">{logo()}</div>"""

    # 2 · üyelik
    kutular = [("Üyelik", '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>'),
               ("Ücret", '<circle cx="12" cy="12" r="9"/><path d="M9 9.5c0-1.4 1.3-2.2 3-2.2s3 .8 3 2.1c0 3-6 1.6-6 4.7 0 1.3 1.3 2.2 3 2.2s3-.9 3-2.2M12 5.5v1.8M12 16.7v1.8"/>'),
               ("Reklam", '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>')]
    k = "".join(f"""<div class="kart" style="left:{130 + i*285}px; top:360px; width:250px; height:250px; display:flex; flex-direction:column;
 align-items:center; justify-content:center; gap:18px">{ikon(y, 90, "#786c46")}<span style="font-size:34px; font-weight:700">{ad}</span>
 <div style="position:absolute; right:-16px; top:-16px">{CARPI.format(s=56)}</div></div>""" for i, (ad, y) in enumerate(kutular))
    k += '<div style="position:absolute; left:0; right:0; top:660px; display:flex; justify-content:center"><span class="hap yesil" style="padding:20px 44px; font-size:36px">Siteyi açın, okuyun</span></div>'
    s[2] = soru(1, SORULAR[0], k,
                "<b>Hayır.</b> Üyelik, ücret ve reklam yoktur; siteyi açan herkes hemen okumaya başlayabilir. Kaç ayet okuduğunuz, tarayıcınıza verilen bir çerezle hatırlanır.")

    # 3 · Okudum süresi
    halka = lambda p, renk: (f'<svg width="62" height="62" viewBox="0 0 62 62"><circle cx="31" cy="31" r="25" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="6"/>'
                             f'<circle cx="31" cy="31" r="25" fill="none" stroke="{renk}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{157.08*p:.1f} 157.08" transform="rotate(-90 31 31)"/>'
                             f'<path d="M20 31.5 L27.5 39 L42 24" fill="none" stroke="#fbf7ec" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    c = f"""<div class="kart" style="left:110px; top:340px; width:860px; height:410px; padding:44px 50px">
 <div class="lbl">Ses kaydı · 30 sn</div>
 <div style="margin-top:14px; height:26px; border-radius:13px; background:var(--cizgi)"></div>
 <div class="lbl" style="margin-top:34px; color:var(--yesil)">En kısa okuma · 20 sn</div>
 <div style="margin-top:14px; height:26px; border-radius:13px; background:var(--cizgi); overflow:hidden"><div style="width:66.7%; height:100%; background:var(--yesil); border-radius:13px"></div></div>
 <div style="margin-top:46px; display:flex; align-items:center; justify-content:center; gap:34px">
  <span class="hap" style="padding:14px 34px 14px 18px; font-size:36px; background:#9fc3ae; color:#fbf7ec">{halka(0.62, "#fbf7ec")}Okudum</span>
  <svg width="60" height="30" viewBox="0 0 60 30"><path d="M4 15 H50 M38 4 L52 15 L38 26" fill="none" stroke="#b58c24" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <span class="hap yesil" style="padding:14px 34px 14px 18px; font-size:36px">{halka(1, "#fbf7ec")}Okudum</span>
 </div></div>"""
    s[3] = soru(2, SORULAR[1], c,
                "Her ayetin okunabileceği en kısa süre, ses kaydının yaklaşık <b>üçte ikisidir</b> (30 saniyelik bir ayet için 20 saniye). Süre dolunca düğme yeşile döner. Böylece hatme yalnızca gerçekten okunan ayetler işlenir.")

    # 4 · meal
    c = f"""<div class="kart" style="left:110px; top:330px; width:860px; height:420px; padding:36px 50px">
 <div style="display:flex; align-items:center; gap:16px">{TIK.format(s=42)}<span class="lbl" style="color:var(--yesil)">Hatme sayılan: Arapça metin</span></div>
 <div class="ar" style="font-size:84px; margin-top:6px">{a(112, 1)}</div>
 <div style="margin-top:6px; padding-top:24px; border-top:2px solid var(--cizgi)">
  <div class="lbl">Meal: anlamayı kolaylaştırır</div>
  <div style="margin-top:12px; font-size:34px; font-weight:600; color:var(--soluk)">{m(112, 1)} <span style="font-size:28px">(İhlâs, 1)</span></div>
 </div></div>"""
    s[4] = soru(3, SORULAR[2], c,
                "Hatim, Kur'ân'ın Arapça metninin okunmasıdır; <b>yalnızca meali okuduysanız “Okudum”a basmayın.</b> Kur'ân'ı mealinden okumak isterseniz Hatimlerim'den bir meal hatmi başlatabilirsiniz.")

    # 5 · başka cihaz
    tel = ikon('<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>', 130)
    pc = ikon('<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M1.5 19.5h21"/>', 150, "#786c46")
    c = f"""<div class="kart" style="left:110px; top:340px; width:390px; height:330px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:16px">
 {tel}<span style="font-size:32px; font-weight:700">Bu cihaz</span><span style="font-size:27px; color:var(--yesil); font-weight:700">katkınız çerezde</span></div>
<div class="kart" style="left:580px; top:340px; width:390px; height:330px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:16px">
 {pc}<span style="font-size:32px; font-weight:700">Başka cihaz</span><span style="font-size:27px; color:var(--soluk); font-weight:700">sayı sıfırdan başlar</span></div>
<div style="position:absolute; left:0; right:0; top:700px; display:flex; justify-content:center; align-items:center; gap:16px; font-size:32px; font-weight:700">{TIK.format(s=42)}<span>Okuduğunuz ayetler hatimde kalır</span></div>"""
    s[5] = soru(4, SORULAR[3], c,
                "Katkınız üyelikle değil, <b>cihazınızdaki çerezle</b> tutulur. Çerez silinirse ya da başka bir cihaz kullanırsanız sayı sıfırdan başlar; okuduğunuz ayetler hatimde kalır.", 790)

    # 6 · Geri al
    geri = ikon('<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>', 44)
    c = f"""<div class="kart" style="left:110px; top:340px; width:860px; height:400px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:34px">
 <span class="hap yesil" style="padding:16px 40px 16px 20px; font-size:38px">{TIK.format(s=58).replace('fill="#1f7a4d"', 'fill="#134d31"')}Okudum</span>
 <div style="position:relative">
  <span class="hap" style="padding:16px 40px 16px 26px; font-size:38px; background:#fffdf6; border:3px solid var(--cizgi); color:var(--yazi)">{geri}Geri al</span>
  <div style="position:absolute; left:-17px; top:-17px; right:-17px; bottom:-17px; border:5px solid var(--yesil); border-radius:999px; box-shadow:0 0 0 8px rgba(31,122,77,.14)"></div>
 </div></div>"""
    s[6] = soru(5, SORULAR[4], c,
                "“Okudum”dan sonra okuma alanının altında çıkan <b>“Geri&nbsp;al”</b> son okumanızı geri alır. Daha öncekileri İstatistikler'deki <b>“Okuduklarım”</b> bağlantısından “Okunmadı&nbsp;say” ile geri alabilirsiniz.")

    # 7 · kapanış
    s[7] = f"""<div class="halka" style="position:absolute; left:480px; top:250px">{isaret()}</div>
<div class="baslik" style="top:420px; font-size:84px">Bir ayet de<br><i>siz okuyun.</i></div>
<div style="position:absolute; left:0; right:0; top:660px; display:flex; justify-content:center"><span class="hap yesil" style="padding:22px 54px; font-size:44px">ayethatim.com</span></div>
<div class="cevap" style="top:800px; color:var(--soluk)">Üyelik yok, ücret yok, reklam yok.</div>
<div class="cevap" style="top:930px; font-size:31px">Başka bir sorunuz mu var? Yorumlara yazın.<br>Sitedeki <b>Hakkında</b> sayfasında da sık sorulanlar var.</div>
<div class="alt">{logo()}</div>"""
    return s


if __name__ == "__main__":
    ciftler = []
    for n, govde in slaytlar().items():
        html = KOK / f"{AD}-{n}.html"
        html.write_text(sayfa(gren(op=0.06) + govde, STIL), encoding="utf-8")
        ciftler.append((html, KOK / f"{AD}-{n}.png"))
    cek(ciftler)
    CIKTI.mkdir(exist_ok=True)
    for _, png in ciftler:
        shutil.copy(png, CIKTI / png.name)
    print("tamam", len(ciftler))
