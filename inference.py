
from fuzzy import membership_nilai, membership_output
from rules import rules


def get_output_curve(uts, uas, kuis1, kuis2):
    mu_uts = membership_nilai(uts)
    mu_uas = membership_nilai(uas)
    mu_kuis1 = membership_nilai(kuis1)
    mu_kuis2 = membership_nilai(kuis2)

    hasil_agregasi = [0.0] * 101

    output_membership = {
        kategori: [
            membership_output(x)[kategori]
            for x in range(101)
        ]
        for kategori in ["E", "D", "C", "B", "A"]
    }

    for h1 in mu_uts:
        for h2 in mu_uas:
            for h3 in mu_kuis1:
                for h4 in mu_kuis2:

                    alpha = min(
                        mu_uts[h1],
                        mu_uas[h2],
                        mu_kuis1[h3],
                        mu_kuis2[h4]
                    )

                    if alpha == 0:
                        continue

                    kategori = rules[(h1, h2, h3, h4)]

                    for x in range(101):
                        hasil = min(
                            alpha,
                            output_membership[kategori][x]
                        )

                        hasil_agregasi[x] = max(
                            hasil_agregasi[x],
                            hasil
                        )

    return hasil_agregasi


def inference(uts, uas, kuis1, kuis2):
    hasil_agregasi = get_output_curve(
        uts, uas, kuis1, kuis2
    )

    pembilang = sum(
        x * hasil_agregasi[x]
        for x in range(101)
    )

    penyebut = sum(hasil_agregasi)

    if penyebut == 0:
        return 0

    return pembilang / penyebut
