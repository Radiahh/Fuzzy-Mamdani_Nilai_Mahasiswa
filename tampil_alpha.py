"""Menampilkan alpha-predikat tiap rule aktif pada kasus uji (Tabel 6).
Nilai diambil dari variabel alpha saat inference() berjalan; kode inferensi tidak diubah.
Jalankan: python tampil_alpha.py [folder_repo_sugeno]"""
import sys, os, importlib, linecache

KASUS = [(70, 65, 80, 55), (30, 40, 30, 40), (0, 0, 0, 0), (90, 90, 90, 90)]


def telusuri(folder, label):
    sys.path.insert(0, folder)
    for m in ("fuzzy", "rules", "inference"):
        sys.modules.pop(m, None)
    inf = importlib.import_module("inference")
    sys.path.pop(0)
    for x in KASUS:
        hasil = []

        def baris(frame, event, arg):
            kode = linecache.getline(frame.f_code.co_filename, frame.f_lineno).strip()
            if event == "line" and kode.startswith("kategori = rules"):
                v = frame.f_locals
                hasil.append((",".join(v[h] for h in ("h1", "h2", "h3", "h4")), v["alpha"]))
            return baris

        def panggil(frame, event, arg):
            return baris if os.path.dirname(frame.f_code.co_filename) == os.path.abspath(folder) else None

        sys.settrace(panggil)
        skor = inf.inference(*x)
        sys.settrace(None)
        print(f"{label} {x}: skor {skor:.2f}")
        for himpunan, a in hasil:
            print(f"   {himpunan:<12} alpha = {a:.4f}")


telusuri(os.path.dirname(os.path.abspath(__file__)), "Mamdani (MIN)")
if len(sys.argv) > 1:
    telusuri(os.path.abspath(sys.argv[1]), "Sugeno (PRODUCT)")
