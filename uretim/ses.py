"""Reels sesi: hafif, sözsüz fon müziği (yumuşak zemin + keçeli piyano tonu) ve arkada doğa sesi.
Kullanıcı 29 Aralık 2026'da bu sesi onayladı ("örnek 2"); tilavet istemedi. Sesler burada sıfırdan
sentezlenir, hazır kayıt kullanılmaz. Her videonun sesi benzer ama farklıdır (kullanıcı, 29 Aralık): çalgı,
sakinlik ve düzey aynı kalır; ton, akor sırası ve ezgi `tohum`dan (gönderinin tarihi, ör. "2027-01-04-0700") türetilir.
tohum="onayli-ornek" kullanıcının dinleyip seçtiği örneğin kendisidir (30 Aralık Duhâ).

Doğa sesi kartın konusuna göre seçilir (kullanıcı, 29 Aralık): "kus", "ruzgar", "su" (çağlayan dere), "gece" (cırcır böceği).

fon(wav, tohum, doga, sure=9)
sesli_uret(kart_png, mp4, tohum, doga, sure=9)   karttan sesli Reels (hareket.uret + fon)

Komut satırı: python3 ses.py kart.png cikti.mp4 2027-01-04-0700 [kus|ruzgar|su|gece]"""
import os, subprocess, sys, tempfile, zlib
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(7)


def _yaz(x, wav, lufs):
    ham = wav + ".ham.wav"
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    wavfile.write(ham, SR, (x * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ham, "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", wav], check=True)
    os.remove(ham)


def _suz(x, tur, f, n=2):
    return sosfilt(butter(n, f, tur, fs=SR, output="sos"), x)


def _yanki(x, sure=2.6, oran=0.35):
    n = int(sure * SR); t = np.arange(n) / SR
    cik = []
    for k in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / sure)
        ir = _suz(ir, "low", 3800); ir[: int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        cik.append(x[:, k] * (1 - oran) + fftconvolve(x[:, k], ir)[: len(x)] * oran)
    return np.stack(cik, 1)


def _nota(f, sure, vurus=1.0):
    """Keçeli piyanoya yakın yumuşak ton."""
    t = np.arange(int(sure * SR)) / SR
    y = sum(a * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .9 * h)) for h, a in ((1, 1), (2, .32), (3, .12), (4, .05)))
    return y * np.minimum(1, t / .012) * vurus


D, BM, G, A = (146.83, 220.0, 293.66, 369.99), (123.47, 185.0, 246.94, 293.66), (98.0, 196.0, 246.94, 293.66), (110.0, 164.81, 220.0, 329.63)
ONAYLI = (1.0, (D, BM, G, A), [(.35, 587.33), (1.35, 739.99), (2.35, 659.26), (3.85, 587.33), (5.05, 440.0), (6.05, 493.88), (7.25, 587.33), (8.6, 554.37), (9.8, 587.33)])
SIRA = [(D, BM, G, D), (BM, G, D, A), (G, BM, D, G), (D, G, D, BM), (G, D, BM, G), (BM, D, G, D), (D, BM, G, A)]
GAM = [440.0, 493.88, 587.33, 659.26, 739.99, 880.0]  # A B D E Fa# A (beş sesli)
KALIP = [(.35, 1.35, 2.35), (.35, 1.6), (.35, 1.1, 2.2), (.6, 1.85), (.35, 1.35)]


def besteler(tohum):
    """(ton çarpanı, akorlar, ezgi). Aynı tohum hep aynı ezgiyi verir."""
    if tohum == "onayli-ornek": return ONAYLI
    r = np.random.default_rng(zlib.crc32(tohum.encode()))
    carpan = 2 ** (r.choice([-3, -2, 0, 1, 2]) / 12); akor = SIRA[r.integers(len(SIRA))]; ezgi = []; i = None
    for k in range(4):
        uygun = [j for j, f in enumerate(GAM) if any(abs((12 * np.log2(f / c)) % 12 - 12 * (round((12 * np.log2(f / c)) % 12) == 12)) < .2 for c in akor[k])]
        kalip = KALIP[r.integers(len(KALIP))]
        for q, m in enumerate(kalip):
            if q == 0:  # akorun ilk notası akor sesinden, öncekine yakın
                i = int(r.choice(uygun)) if i is None else int(min(uygun, key=lambda j: abs(j - i) + r.uniform(0, 1.2) + (j == i)))
            else:
                i = int(np.clip(i + r.choice([-2, -1, -1, 1, 1, 2]), 0, len(GAM) - 1))
            if ezgi and ezgi[-1][1] == GAM[i]: i = i - 1 if i else 1
            ezgi.append((k * 3 + m + (.1 if k else 0), GAM[i]))
    return carpan, akor, ezgi


def _muzik(sure, tohum):
    n = int(sure * SR); x = np.zeros((n, 2)); t = np.arange(n) / SR
    carpan, akor, ezgi = besteler(tohum)
    adim = max(3.0, sure / 4)
    for i in range(int(np.ceil(sure / adim)) + 1):  # yumuşak zemin
        a = [f * carpan for f in akor[i % 4]]; m = i * adim
        zarf = np.clip((t - m + 1.4) / 1.6, 0, 1) * np.clip((m + adim + .6 - t) / 1.6, 0, 1)
        for f in a:
            for k in range(2):
                for d in (-.9, .7):
                    x[:, k] += .05 * zarf * np.sin(2 * np.pi * (f + d * (1 if k else -1) * .35) * t + rng.uniform(0, 6)) * (1 + .15 * np.sin(2 * np.pi * .17 * t + k))
    for m, f in ezgi:
        if m > sure - 1.2: break
        y = _nota(f * carpan, 3.2, .20 * rng.uniform(.85, 1)); b = int(m * SR); s = min(len(y), n - b); p = rng.uniform(.35, .65)
        x[b:b + s, 0] += y[:s] * (1 - p) * 1.4; x[b:b + s, 1] += y[:s] * p * 1.4
    return _yanki(x, 3.0, .42)


def _esinti(sure):
    n = int(sure * SR); t = np.arange(n) / SR; k = []
    for i in range(2):
        g = _suz(rng.standard_normal(n), "low", 700); g = _suz(g, "high", 120)
        k.append(g / g.std() * (.6 + .4 * np.sin(2 * np.pi * .11 * t + i * .6 + 1)))
    return np.stack(k, 1)


def _kus(sure, adet):
    n = int(sure * SR); x = np.zeros((n, 2))
    for m in np.sort(rng.uniform(.2, max(.3, sure - 1.2), adet)):
        taban, p, uz = rng.uniform(2700, 4300), rng.uniform(.15, .85), rng.uniform(.25, 1)
        for h in range(rng.integers(2, 6)):
            d = rng.uniform(.06, .13); tt = np.arange(int(d * SR)) / SR; q = tt / d
            f = taban * (1 + rng.uniform(-.06, .1)) * (1 + rng.uniform(.05, .22) * np.sin(np.pi * q) * rng.choice([-1, 1]))
            y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q) ** 1.5 * .5 * uz
            b = int((m + h * rng.uniform(.13, .19)) * SR); s = min(len(y), n - b)
            if s > 0: x[b:b + s, 0] += y[:s] * (1 - p); x[b:b + s, 1] += y[:s] * p
    return _yanki(x, 1.6, .45)


def _circir(sure):
    n = int(sure * SR); t = np.arange(n) / SR; x = np.zeros((n, 2))
    for f, hiz, p, a in ((4150, 2.1, .3, .5), (4520, 1.7, .75, .35)):
        vur = np.clip(np.sin(2 * np.pi * hiz * t + p * 5), 0, 1) ** 3 * (.5 + .5 * np.sin(2 * np.pi * 32 * t))
        y = a * np.sin(2 * np.pi * f * t) * vur
        x[:, 0] += y * (1 - p); x[:, 1] += y * p
    return _yanki(x, 1.2, .4)


def _ruzgar(sure):
    """Duyulur, yumuşak rüzgâr: merkezi yavaşça gezinen dar bant gürültü, iki dalga hâlinde."""
    n = int(sure * SR); t = np.arange(n) / SR; k = []
    for i in range(2):
        h = rng.standard_normal(n); f0 = rng.uniform(0, 6)
        bant = [_suz(_suz(h, "low", b), "high", a, 2) for a, b in ((160, 420), (320, 800), (600, 1500))]
        bant = [b / b.std() for b in bant]
        g = .5 + .5 * np.sin(2 * np.pi * t / (sure * .55) + f0 * .15 - 1.2)  # esinti dalgası
        ince = .5 + .5 * np.sin(2 * np.pi * .43 * t + f0)
        k.append((bant[0] * .7 + bant[1] * (.25 + .6 * g) + bant[2] * (.04 + .22 * g * ince)) * (.45 + .55 * g))
    x = np.stack(k, 1); return x / x.std()


def _su(sure):
    """Çağlayan küçük dere: yüzlerce kabarcık sesi ve hafif su hışırtısı."""
    n = int(sure * SR); t = np.arange(n) / SR; x = np.zeros((n + SR, 2))
    for m in rng.uniform(0, sure, int(sure * 95)):
        f = np.exp(rng.uniform(np.log(380), np.log(2600))); d = rng.uniform(.018, .075) * (900 / f) ** .35; tt = np.arange(int(d * 5 * SR)) / SR
        y = np.sin(2 * np.pi * f * (tt + rng.uniform(.5, 2.5) * tt ** 2)) * np.exp(-tt / d) * np.minimum(1, tt / .002) * rng.uniform(.1, 1) ** 2 * (700 / f) ** .4
        b = int(m * SR); p = rng.uniform(.1, .9); x[b:b + len(y), 0] += y * (1 - p); x[b:b + len(y), 1] += y * p
    x = np.stack([_suz(x[:n, k], "high", 260) for k in range(2)], 1); x /= x.std()
    for i in range(2):
        h = _suz(_suz(rng.standard_normal(n), "low", 3200), "high", 500)
        x[:, i] += h / h.std() * .33 * (.8 + .2 * np.sin(2 * np.pi * .31 * t + i * 1.7))
    x = _yanki(x, .9, .22); return x / x.std()


def _uclar(x, gir=.5, cik=1.4):
    n = len(x); g, c = int(gir * SR), int(cik * SR)
    x[:g] *= np.linspace(0, 1, g)[:, None] ** 1.2; x[n - c:] *= np.linspace(1, 0, c)[:, None] ** 1.3
    return x


DOGA = ("kus", "ruzgar", "su", "gece")


def fon(wav, tohum, doga="kus", sure=9.0):
    global rng
    assert doga in DOGA, doga
    rng = np.random.default_rng(7 if tohum == "onayli-ornek" else zlib.crc32(tohum.encode()) ^ 7)
    m = _muzik(sure, tohum)
    x = m / m.std() * .1 + _esinti(sure) * .012
    if doga == "kus": x += _kus(sure, max(3, int(sure * .7))) * .12
    if doga == "ruzgar": x += _ruzgar(sure) * .042
    if doga == "su": x += _su(sure) * .042
    if doga == "gece": x += _circir(sure) * .045
    _yaz(_uclar(x), wav, -19)


def sesli_uret(kart, mp4, tohum, doga="kus", sure=9.0):
    from hareket import uret
    with tempfile.TemporaryDirectory() as d:
        s, w = os.path.join(d, "s.mp4"), os.path.join(d, "s.wav")
        uret(kart, s, sure); fon(w, tohum, doga, sure)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", s, "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-t", f"{sure:.3f}", "-movflags", "+faststart", mp4], check=True)


if __name__ == "__main__":
    sesli_uret(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "kus")
