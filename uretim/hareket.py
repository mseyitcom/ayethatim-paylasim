"""Kart PNG'sinden (1080×1350) 7 saniyelik dikey Reels (1080×1920) üretir.
Kart ortada durur (Instagram akışında 4:5 kırpım tam kartı gösterir); üst ve alt boşluk kartın kenarından
bulanıklaştırılarak doldurulur. Hareket: ilk karede kart tam görünür, 7 sn boyunca %5 yavaş yakınlaşma.
Ses: sessiz AAC izi (bazı platformlar ses izi bekler).

Kullanım: python3 hareket.py kart.png cikti.mp4 [sure_sn]"""
import subprocess, sys
import cv2
import numpy as np

W, H, KW, KH, FPS = 1080, 1920, 1080, 1350, 30


def taban(kart):
    ust = (H - KH) // 2
    alt = H - KH - ust
    k = cv2.imread(kart, cv2.IMREAD_COLOR)
    assert k.shape[:2] == (KH, KW), k.shape
    # kenar satırını uzatarak doldur, sonra yalnızca dolgu bölgesini bulanıklaştır
    b = cv2.copyMakeBorder(k, ust, alt, 0, 0, cv2.BORDER_REPLICATE)
    kucuk = cv2.resize(b, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    kucuk = cv2.GaussianBlur(kucuk, (0, 0), 9)
    bul = cv2.resize(kucuk, (W, H), interpolation=cv2.INTER_LINEAR)
    pass
    b[:ust] = bul[:ust]
    b[ust + KH:] = bul[ust + KH:]
    # kart kenarında yumuşak geçiş (16 px)
    for i in range(16):
        a = i / 16
        b[ust + i] = cv2.addWeighted(k[i], a, bul[ust + i], 1 - a, 0).reshape(b[ust + i].shape)
        b[ust + KH - 1 - i] = cv2.addWeighted(k[KH - 1 - i], a, bul[ust + KH - 1 - i], 1 - a, 0).reshape(b[ust].shape)
    return b


def uret(kart, cikti, sure=7.0):
    t = taban(kart)
    n = int(sure * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                          "-c:a", "aac", "-b:a", "64k", cikti], stdin=subprocess.PIPE)
    rgb = cv2.cvtColor(t, cv2.COLOR_BGR2RGB)
    for i in range(n):
        x = i / (n - 1)
        s = 1 + 0.05 * (x * x * (3 - 2 * x))  # yumuşak başlayıp yumuşak biten yakınlaşma
        M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]])
        f = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        p.stdin.write(f.tobytes())
    p.stdin.close()
    assert p.wait() == 0


if __name__ == "__main__":
    uret(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 7.0)
