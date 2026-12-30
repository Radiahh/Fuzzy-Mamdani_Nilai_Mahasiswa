
import matplotlib.pyplot as plt
from inference import get_output_curve, inference

print("=== GRAFIK HASIL INFERENSI MAMDANI ===")

uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))
kuis1 = float(input("Masukkan nilai Kuis 1: "))
kuis2 = float(input("Masukkan nilai Kuis 2: "))

if not all(0 <= x <= 100 for x in [uts, uas, kuis1, kuis2]):
    print("Nilai harus berada pada rentang 0 sampai 100.")
else:
    hasil = get_output_curve(uts, uas, kuis1, kuis2)
    skor = inference(uts, uas, kuis1, kuis2)

    plt.figure(figsize=(9, 5))

    plt.plot(
        range(101),
        hasil,
        label="Hasil Agregasi Mamdani"
    )

    plt.axvline(
        skor,
        linestyle="--",
        label=f"Centroid = {skor:.2f}"
    )

    plt.title("Agregasi dan Defuzzifikasi Mamdani")
    plt.xlabel("Skor Output")
    plt.ylabel("Derajat Keanggotaan")
    plt.xlim(0, 100)
    plt.ylim(0, 1.05)
    plt.xticks(range(0, 101, 10))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig("grafik_hasil_agregasi.png")
    plt.show()

    print(f"Skor Mamdani: {skor:.2f}")
