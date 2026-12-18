# Ringkasan hasil pelatihan

Dibuat: 2026-12-18T19:44:31 | scikit-learn 1.9.1 | sumber stopword: file
Data: latih 2242, validasi 309, uji_v1 100, ood_latih 1144, uji_v2 100, uji_v3 266, uji_v4 205; 10 intent.
PERINGATAN: bila data masih draf buatan AI, angka di sini bukan hasil untuk skripsi. Jalankan ulang dengan data tim.

## 1. Stratified 5-Fold Cross-Validation (data latih, 10 intent; metode: Group (per kelompok topik))
| fold | n_latih | n_validasi | accuracy | precision_macro | recall_macro | f1_macro |
|---|---|---|---|---|---|---|
| 1 | 1792 | 450 | 0.8622 | 0.8660 | 0.8635 | 0.8634 |
| 2 | 1794 | 448 | 0.8750 | 0.8897 | 0.8898 | 0.8831 |
| 3 | 1794 | 448 | 0.8795 | 0.8997 | 0.8891 | 0.8920 |
| 4 | 1794 | 448 | 0.8237 | 0.8403 | 0.8329 | 0.8277 |
| 5 | 1794 | 448 | 0.8750 | 0.8970 | 0.8837 | 0.8821 |
| Rata-rata |  |  | 0.8631 | 0.8785 | 0.8718 | 0.8697 |

Rata-rata ± std: accuracy 0.8631 ± 0.0230; F1 macro 0.8697 ± 0.0257

## 2. Validasi threshold (rancangan awal Bab 3: probabilitas saja)
| threshold | penerimaan_in_domain | penolakan_ood | f1_macro | dipilih |
|---|---|---|---|---|
| 0.3000 | 1.0000 | 0.0225 | 0.4394 |  |
| 0.3500 | 1.0000 | 0.0449 | 0.4621 |  |
| 0.4000 | 0.9955 | 0.0674 | 0.4820 |  |
| 0.4500 | 0.9909 | 0.0787 | 0.4907 |  |
| 0.5000 | 0.9773 | 0.1573 | 0.5512 |  |
| 0.5500 | 0.9545 | 0.3034 | 0.6411 |  |
| 0.6000 | 0.9318 | 0.3258 | 0.6407 |  |
| 0.6500 | 0.9136 | 0.3708 | 0.6554 |  |
| 0.7000 | 0.8818 | 0.4157 | 0.6597 |  |
| 0.7500 | 0.8727 | 0.4270 | 0.6598 |  |
| 0.8000 | 0.8409 | 0.4607 | 0.6569 |  |
| 0.8500 | 0.7955 | 0.5393 | 0.6651 | ya |
| 0.9000 | 0.7682 | 0.5618 | 0.6580 |  |
| 0.9500 | 0.6500 | 0.6292 | 0.6134 |  |

Threshold terpilih untuk V0: **0.85** (nilai awal rancangan 0.60).

## 3. Perbandingan cara menolak pertanyaan di luar domain
Ambang tiap varian dipilih HANYA dari baris `validasi`; baris uji hanya untuk pelaporan.
| data | varian | tau_p | tau_s | terima_in | tolak_ood | f1_in_vs_ood | akurasi_11kelas |
|---|---|---|---|---|---|---|---|
| validasi | V0 prob. saja (rancangan Bab 3) | 0.8500 | - | 0.7955 | 0.5393 | 0.6651 | 0.6926 |
| uji_v1 | V0 prob. saja (rancangan Bab 3) | 0.8500 | - | 0.9000 | 0.4600 | 0.6637 | 0.6800 |
| uji_v2 | V0 prob. saja (rancangan Bab 3) | 0.8500 | - | 0.8600 | 0.4200 | 0.6217 | 0.6400 |
| uji_v3 | V0 prob. saja (rancangan Bab 3) | 0.8500 | - | 0.8097 | 0.6000 | 0.6549 | 0.7556 |
| uji_v4 | V0 prob. saja (rancangan Bab 3) | 0.8500 | - | 0.8364 | 0.5250 | 0.6672 | 0.7610 |
| validasi | V1 prob. + kemiripan | 0.5000 | 0.30 | 0.8864 | 0.4382 | 0.6743 | 0.6796 |
| uji_v1 | V1 prob. + kemiripan | 0.5000 | 0.30 | 0.9800 | 0.3000 | 0.5929 | 0.6100 |
| uji_v2 | V1 prob. + kemiripan | 0.5000 | 0.30 | 0.9400 | 0.3000 | 0.5766 | 0.6000 |
| uji_v3 | V1 prob. + kemiripan | 0.5000 | 0.30 | 0.8628 | 0.5000 | 0.6620 | 0.7744 |
| uji_v4 | V1 prob. + kemiripan | 0.5000 | 0.30 | 0.9576 | 0.4000 | 0.7093 | 0.7951 |
| validasi | V2 kelas OOD + prob. | 0.3000 | - | 0.9909 | 0.9551 | 0.9762 | 0.8867 |
| uji_v1 | V2 kelas OOD + prob. | 0.3000 | - | 0.9600 | 1.0000 | 0.9800 | 0.9600 |
| uji_v2 | V2 kelas OOD + prob. | 0.3000 | - | 0.9600 | 0.9400 | 0.9500 | 0.9200 |
| uji_v3 | V2 kelas OOD + prob. | 0.3000 | - | 0.9867 | 1.0000 | 0.9786 | 0.9361 |
| uji_v4 | V2 kelas OOD + prob. | 0.3000 | - | 0.9758 | 0.9500 | 0.9543 | 0.9171 |
| validasi | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9909 | 0.9663 | 0.9802 | 0.8900 |
| uji_v1 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9600 | 1.0000 | 0.9800 | 0.9600 |
| uji_v2 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9600 | 0.9400 | 0.9500 | 0.9200 |
| uji_v3 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9867 | 1.0000 | 0.9786 | 0.9361 |
| uji_v4 | V3 kelas OOD + prob. + kemiripan | 0.3000 | 0.15 | 0.9758 | 0.9500 | 0.9543 | 0.9171 |

Varian dipakai: **V3 kelas OOD + prob. + kemiripan** (tau_p = 0.30, tau_s = 0.15), dipilih otomatis dari F1 in-vs-OOD pada validasi.

## 4. Uji akhir (uji_v4 = angka utama)
| data | skenario | accuracy | precision_macro | recall_macro | f1_macro |
|---|---|---|---|---|---|
| uji_v1 | A. Intent in-domain (tanpa penolakan) | 0.9600 | 0.9667 | 0.9600 | 0.9596 |
| uji_v1 | B. End-to-end 11 kelas (varian V3) | 0.9600 | 0.9705 | 0.9273 | 0.9376 |
| uji_v2 | A. Intent in-domain (tanpa penolakan) | 0.9400 | 0.9500 | 0.9400 | 0.9414 |
| uji_v2 | B. End-to-end 11 kelas (varian V3) | 0.9200 | 0.9097 | 0.9036 | 0.8935 |
| uji_v3 | A. Intent in-domain (tanpa penolakan) | 0.9381 | 0.9518 | 0.9451 | 0.9469 |
| uji_v3 | B. End-to-end 11 kelas (varian V3) | 0.9361 | 0.9460 | 0.9375 | 0.9387 |
| uji_v4 | A. Intent in-domain (tanpa penolakan) | 0.9273 | 0.9400 | 0.9347 | 0.9363 |
| uji_v4 | B. End-to-end 11 kelas (varian V3) | 0.9171 | 0.9277 | 0.9258 | 0.9252 |

In-domain vs out-of-domain pada uji_v4: penerimaan in-domain 0.9758, penolakan OOD 0.9500, F1 0.9543; akurasi intent pada pertanyaan yang diterima 0.9317.

Catatan: `uji_v1` dan `uji_v2` sudah pernah dilihat saat pengembangan; `uji_v3` ditulis tangan tetapi satu kegagalannya mendorong penambahan data latih; `uji_v4` ditulis dan dibekukan sebelum pelatihan ulang dan tidak dipakai melatih/memilih/menyetel. Data latih bertemplat membuat validasi silang cenderung optimis; rujuk `uji_v3`.

Berkas pendukung di folder results/: confusion matrix (.csv/.png), daftar salah prediksi, laporan per intent.
