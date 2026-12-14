"""Kaynak metinler (AyetHatim deposundan): a(sure, ayet) Arapça (Abay), m(sure, ayet) meal (tr.vakfi).
parca(sure, ayet, bas, son, kirilma) Arapçadan kelime aralığı alır; kirilma: ardından <br> konacak kelime sıraları."""
import json, sys
import os, pathlib
K = os.environ.get("AYETHATIM_KAYNAK", str(pathlib.Path(__file__).resolve().parents[2] / "ayethatim/data/kaynak")) + "/"
d = json.load(open(K + "diyanet-kuran.json"))
ar = {}
for line in open(K + "abay-quran-diyanet-ist_v2026.4.txt", encoding="utf-8"):
    if line.startswith("#") or line.startswith("ayahId"): continue
    i, t = line.rstrip("\n").split("\t", 1); ar[int(i)] = t
tr = {}
for line in open(K + "tr.vakfi.txt", encoding="utf-8"):
    p = line.rstrip("\n").split("|", 2)
    if len(p) == 3: tr[(int(p[0]), int(p[1]))] = p[2]
_bas = {}; _n = 0
for s in d["surahs"]:
    _bas[s["number"]] = _n; _n += s["ayah_count"]
AD = {s["number"]: s["name_turkish"] for s in d["surahs"]}
def a(s, v): return ar[_bas[s] + v]
def m(s, v): return tr[(s, v)]
if __name__ == "__main__":
    for x in sys.argv[1:]:
        s, v = map(int, x.split(":")); print(f"== {AD[s]} {s}/{v}\n{a(s,v)}\n{m(s,v)}\n")


def parca(s, v, bas, son, kirilma=()):
    k = a(s, v).split()
    out = ""
    for i in range(bas, son + 1):
        out += k[i] + ("<br>" if i in kirilma else (" " if i < son else ""))
    return out
