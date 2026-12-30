
import matplotlib.pyplot as plt
from fuzzy import membership_output

nilai = range(101)
himpunan = ["E", "D", "C", "B", "A"]

plt.figure(figsize=(9, 5))

for h in himpunan:
    derajat = [
        membership_output(x)[h]
        for x in nilai
    ]
    plt.plot(list(nilai), derajat, label=h)

plt.title("Fungsi Keanggotaan Output Fuzzy Mamdani")
plt.xlabel("Skor Output")
plt.ylabel("Derajat Keanggotaan")
plt.xlim(0, 100)
plt.ylim(0, 1.05)
plt.xticks(range(0, 101, 10))
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("grafik_output_mamdani.png")
plt.show()
