# Ringkasan hasil pelatihan

Dibuat: 2026-12-12T14:04:07 | scikit-learn 1.9.1 | sumber stopword: file
Data: latih 1513, validasi 290, uji_v1 100, ood_latih 1074, uji_v2 100, uji_v3 246; 10 intent.
PERINGATAN: bila data masih draf buatan AI, angka di sini bukan hasil untuk skripsi. Jalankan ulang dengan data tim.

## 1. Stratified 5-Fold Cross-Validation (data latih, 10 intent; metode: Group (per kelompok topik))
| fold | n_latih | n_validasi | accuracy | precision_macro | recall_macro | f1_macro |
|---|---|---|---|---|---|---|
| 1 | 1210 | 303 | 0.9076 | 0.8771 | 0.7784 | 0.7884 |
| 2 | 1210 | 303 | 0.9505 | 0.9689 | 0.8724 | 0.8947 |
| 3 | 1210 | 303 | 0.9241 | 0.9257 | 0.8573 | 0.8813 |
| 4 | 1211 | 302 | 0.9536 | 0.9711 | 0.8830 | 0.8951 |
| 5 | 1211 | 302 | 0.9272 | 0.9365 | 0.8643 | 0.8821 |
| Rata-rata |  |  | 0.9326 | 0.9359 | 0.8511 | 0.8683 |

Rata-rata ± std: accuracy 0.9326 ± 0.0193; F1 macro 0.8683 ± 0.0452

## 2. Validasi threshold (rancangan awal Bab 3: probabilitas saja)
| threshold | penerimaan_in_domain | penolakan_ood | f1_macro | dipilih |
|---|---|---|---|---|
| 0.3000 | 1.0000 | 0.0337 | 0.4445 |  |
| 0.3500 | 1.0000 | 0.0562 | 0.4668 |  |
| 0.4000 | 1.0000 | 0.2584 | 0.6348 |  |
| 0.4500 | 0.9900 | 0.2809 | 0.6444 |  |
| 0.5000 | 0.9652 | 0.3371 | 0.6654 |  |
| 0.5500 | 0.9502 | 0.3596 | 0.6697 |  |
| 0.6000 | 0.9303 | 0.3820 | 0.6703 |  |
| 0.6500 | 0.9055 | 0.4270 | 0.6796 |  |
| 0.7000 | 0.8706 | 0.4719 | 0.6812 |  |
| 0.7500 | 0.8557 | 0.5281 | 0.6993 | ya |
| 0.8000 | 0.8308 | 0.5393 | 0.6890 |  |
| 0.8500 | 0.7761 | 0.5843 | 0.6755 |  |
| 0.9000 | 0.7065 | 0.6292 | 0.6522 |  |
| 0.9500 | 0.6119 | 0.6517 | 0.6043 |  |

Threshold terpilih untuk V0: **0.75** (nilai awal rancangan 0.60).

## 3. Perbandingan cara menolak pertanyaan di luar domain
Ambang tiap varian dipilih HANYA dari baris `validasi`; baris uji hanya untuk pelaporan.
| data | varian | tau_p | tau_s | terima_in | tolak_ood | f1_in_vs_ood | akurasi_11kelas |
|---|---|---|---|---|---|---|---|
| validasi | V0 prob. saja (rancangan Bab 3) | 0.7500 | - | 0.8557 | 0.5281 | 0.6993 | 0.7138 |
| uji_v1 | V0 prob. saja (rancangan Bab 3) | 0.7500 | - | 0.8800 | 0.3200 | 0.5660 | 0.5700 |
| uji_v2 | V0 prob. saja (rancangan Bab 3) | 0.7500 | - | 0.9000 | 0.3800 | 0.6139 | 0.6200 |
| uji_v3 | V0 prob. saja (rancangan Bab 3) | 0.7500 | - | 0.8641 | 0.5500 | 0.6872 | 0.7683 |
| validasi | V1 prob. + kemiripan | 0.7500 | 0.30 | 0.7910 | 0.6292 | 0.7040 | 0.7034 |
| uji_v1 | V1 prob. + kemiripan | 0.7500 | 0.30 | 0.8200 | 0.4800 | 0.6396 | 0.6200 |
| uji_v2 | V1 prob. + kemiripan | 0.7500 | 0.30 | 0.8600 | 0.5000 | 0.6693 | 0.6600 |
| uji_v3 | V1 prob. + kemiripan | 0.7500 | 0.30 | 0.8058 | 0.6250 | 0.6670 | 0.7398 |
| validasi | V2 kelas OOD + prob. | 0.3000 | - | 0.9851 | 0.9326 | 0.9632 | 0.8828 |
| uji_v1 | V2 kelas OOD + prob. | 0.3000 | - | 0.9800 | 0.9800 | 0.9800 | 0.9300 |
| uji_v2 | V2 kelas OOD + prob. | 0.3000 | - | 1.0000 | 0.9400 | 0.9700 | 0.9300 |
| uji_v3 | V2 kelas OOD + prob. | 0.3000 | - | 1.0000 | 0.9750 | 0.9925 | 0.9024 |
| validasi | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9851 | 0.9438 | 0.9674 | 0.8862 |
| uji_v1 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9800 | 0.9800 | 0.9800 | 0.9300 |
| uji_v2 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 1.0000 | 0.9400 | 0.9700 | 0.9300 |
| uji_v3 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 1.0000 | 0.9750 | 0.9925 | 0.9024 |

Varian dipakai: **V3 kelas OOD + prob. + kemiripan** (tau_p = 0.30, tau_s = 0.15), dipilih otomatis dari F1 in-vs-OOD pada validasi.

## 4. Uji akhir (uji_v3 = angka utama)
| data | skenario | accuracy | precision_macro | recall_macro | f1_macro |
|---|---|---|---|---|---|
| uji_v1 | A. Intent in-domain (tanpa penolakan) | 0.8600 | 0.9181 | 0.8600 | 0.8456 |
| uji_v1 | B. End-to-end 11 kelas (varian V3) | 0.9300 | 0.9078 | 0.8891 | 0.8838 |
| uji_v2 | A. Intent in-domain (tanpa penolakan) | 0.8600 | 0.8996 | 0.8600 | 0.8557 |
| uji_v2 | B. End-to-end 11 kelas (varian V3) | 0.9300 | 0.8939 | 0.9218 | 0.9001 |
| uji_v3 | A. Intent in-domain (tanpa penolakan) | 0.8738 | 0.8855 | 0.8467 | 0.8392 |
| uji_v3 | B. End-to-end 11 kelas (varian V3) | 0.9024 | 0.8793 | 0.9019 | 0.8804 |

In-domain vs out-of-domain pada uji_v3: penerimaan in-domain 1.0000, penolakan OOD 0.9750, F1 0.9925; akurasi intent pada pertanyaan yang diterima 0.8883.

Catatan: `uji_v1` dan `uji_v2` sudah pernah dilihat saat pengembangan; `uji_v3` ditulis tangan dan tidak pernah dipakai melatih/memilih/menyetel. Data latih bertemplat membuat validasi silang cenderung optimis; rujuk `uji_v3`.

Berkas pendukung di folder results/: confusion matrix (.csv/.png), daftar salah prediksi, laporan per intent.
