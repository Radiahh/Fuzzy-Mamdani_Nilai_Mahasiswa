
import matplotlib.pyplot as plt
from fuzzy import membership_nilai

nilai = range(101)
himpunan = ["SR", "R", "S", "T", "ST"]

nama_input = ["UTS", "UAS", "Kuis 1", "Kuis 2"]

for nama in nama_input:
    plt.figure(figsize=(9, 5))

    for h in himpunan:
        derajat = [
            membership_nilai(x)[h]
            for x in nilai
        ]
        plt.plot(list(nilai), derajat, label=h)

    plt.title("Fungsi Keanggotaan " + nama)
    plt.xlabel("Nilai")
    plt.ylabel("Derajat Keanggotaan")
    plt.xlim(0, 100)
    plt.ylim(0, 1.05)
    plt.xticks(range(0, 101, 10))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig("grafik_" + nama.lower().replace(" ", "_") + ".png")
    plt.show()
