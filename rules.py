from itertools import product

representatif = {
    "SR": 17.5,
    "R": 40,
    "S": 57.5,
    "T": 75,
    "ST": 92.5
}

bobot = {
    "UTS": 0.3,
    "UAS": 0.3,
    "Kuis1": 0.2,
    "Kuis2": 0.2
}

himpunan = ["SR", "R", "S", "T", "ST"]


def tentukan_kategori(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 65:
        return "B"
    elif nilai >= 50:
        return "C"
    elif nilai >= 40:
        return "D"
    else:
        return "E"


rules = {}

for kombinasi in product(himpunan, repeat=4):
    nilai = (
        representatif[kombinasi[0]] * bobot["UTS"] +
        representatif[kombinasi[1]] * bobot["UAS"] +
        representatif[kombinasi[2]] * bobot["Kuis1"] +
        representatif[kombinasi[3]] * bobot["Kuis2"]
    )

    rules[kombinasi] = tentukan_kategori(nilai)