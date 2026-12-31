"""Uji tambahan. Jalankan: python uji_akurasi.py <folder_repo_mamdani> <folder_repo_sugeno>"""
import sys, importlib, random, csv

def muat(path):
    sys.path.insert(0, path)
    for m in ("fuzzy", "rules", "inference"):
        sys.modules.pop(m, None)
    mods = [importlib.import_module(m) for m in ("fuzzy", "rules", "inference")]
    sys.path.pop(0)
    return mods

def huruf(s):
    return "A" if s >= 85 else "B" if s >= 65 else "C" if s >= 50 else "D" if s >= 40 else "E"

def crisp(a, b, c, d):
    return a*0.3 + b*0.3 + c*0.2 + d*0.2

KAT = "ABCDE"

def evaluasi(inf, data):
    cm = {i: {j: 0 for j in KAT} for i in KAT}
    err = []
    for x in data:
        s = inf(*x)
        cm[huruf(crisp(*x))][huruf(s)] += 1
        err.append(abs(s - crisp(*x)))
    benar = sum(cm[k][k] for k in KAT)
    return benar, len(data), sum(err)/len(err), cm

def centroid(F, R, x4, n):
    """Centroid Mamdani dengan n titik sampel homogen pada 0..100."""
    mus = [F.membership_nilai(v) for v in x4]
    alpha = {}
    import itertools
    for combo in itertools.product(*[[h for h in m if m[h] > 0] for m in mus]):
        a = min(m[h] for m, h in zip(mus, combo))
        k = R.rules[combo]
        alpha[k] = max(alpha.get(k, 0), a)
    num = den = 0
    for i in range(n):
        x = i*100/(n-1)
        o = F.membership_output(x)
        mu = max(min(a, o[k]) for k, a in alpha.items())
        num += x*mu; den += mu
    return num/den

if __name__ == "__main__":
    pm, ps = sys.argv[1], sys.argv[2]
    diag = [(n, n, n, n) for n in range(101)]
    rng = random.Random(42)
    acak = [tuple(rng.randint(0, 100) for _ in range(4)) for _ in range(10000)]
    for nama, p in (("Mamdani", pm), ("Sugeno", ps)):
        F, R, I = muat(p)
        for label, data in (("dataset 101", diag), ("acak 10000 seed=42", acak)):
            b, t, mae, cm = evaluasi(I.inference, data)
            print(nama, label, f"akurasi={b}/{t}={b/t*100:.2f}% MAE={mae:.2f}")
            for k in KAT:
                print("  asli", k, [cm[k][j] for j in KAT])
    hit = [huruf(crisp(*x)) for x in diag]
    print("distribusi crisp dataset", {k: hit.count(k) for k in KAT})
    F, R, I = muat(pm)
    for x in [(70,65,80,55), (30,40,30,40), (0,0,0,0), (90,90,90,90)]:
        print(x, [round(centroid(F, R, x, n), 4) for n in (101, 1001, 10001)])
