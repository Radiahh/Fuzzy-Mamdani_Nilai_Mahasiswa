# Klasifikasi Nilai Mahasiswa - Fuzzy Mamdani

Tugas Besar Kecerdasan Buatan. Input: UTS, UAS, Kuis 1, Kuis 2 (0-100). Output: skor dan kategori A-E.

## Kebutuhan
Python 3 dan Matplotlib: `pip install matplotlib`

## Menjalankan
| Perintah | Fungsi |
|---|---|
| `python buat_dataset.py` | Membuat `dataset_nilai.csv` (101 data sintetis) |
| `python main.py` | Menu 1: klasifikasi dataset; menu 2: cek satu nilai |
| `python grafik_fuzzy.py` | Grafik keanggotaan input |
| `python grafik_output.py` | Grafik keanggotaan output |
| `python grafik_hasil.py` | Grafik agregasi dan centroid |
| `python tampil_alpha.py <folder_sugeno>` | Alpha-predikat empat kasus uji |
| `python uji_akurasi.py . <folder_sugeno>` | Akurasi, confusion matrix, distribusi crisp, uji titik centroid |

`<folder_sugeno>` adalah hasil clone https://github.com/Radiahh/Fuzzy-Sugeno_Nilai_Mahasiswa

Uji data acak memakai 10.000 data dengan random seed 42.

## Struktur
- `fuzzy.py`: fungsi keanggotaan
- `rules.py`: 625 rule
- `inference.py`: inferensi (MIN, MAX) dan defuzzifikasi centroid
- `Perhitungan_Manual_Fuzzy.pdf`: perhitungan manual
