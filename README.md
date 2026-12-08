# Optimisasi Algoritma RA-IE untuk Penyeimbangan Beban Kerja Kurir Pengantaran Perkotaan

Proyek Tugas Akhir (UAS) Mata Kuliah **Desain dan Analisis Algoritma (DAA)**  
**Program Studi Informatika, Fakultas Teknik, Universitas Bengkulu**

---

## 1. Penjelasan Tugas & Latar Belakang

Pada layanan pengiriman paket jarak akhir (*last-mile urban delivery*), pembagian tugas harian kurir yang hanya mengandalkan kedekatan jarak (*clustering* biasa seperti *k-Means* murni) sering menghasilkan beban kerja yang tidak adil. Kurir di area perumahan padat dekat kantor pusat membawa banyak paket dengan jarak tempuh pendek, sedangkan kurir di area pinggiran menghabiskan banyak waktu di jalan meski jumlah paketnya sedikit.

Proyek ini mengadaptasi dan menyimulasikan algoritma **RA-IE** (*Recursive Algorithm with k-Means Initialization and Integer Encoding*) dari jurnal internasional:

> L. M. Moreno-Saavedra, S. Jiménez-Fernández, J. A. Portilla-Figueras, D. Casillas-Pérez, dan S. Salcedo-Sanz, *"A multi-algorithm approach for operational human resources workload balancing in a last mile urban delivery system,"* **Computers & Operations Research**, vol. 163, Art. no. 106516, Elsevier, 2024.  
> DOI: `https://doi.org/10.1016/j.cor.2023.106516`

### Apa yang Dilakukan Program Ini?
1. **Memodelkan studi kasus mini** berisi **3 kurir** ($W_1, W_2, W_3$) dan **15 titik paket** ($P_1 \dots P_{15}$) yang tersebar timpang pada area $2000\text{ m} \times 2000\text{ m}$ dengan kantor pusat (*delivery center*) di $(1000, 1000)$, menggunakan parameter Tabel 3 jurnal asli ($t_i^{In} = 57{,}64\text{ s}$, $t_i^{Ex} = 132{,}76\text{ s}$, kecepatan jalan kurir $s_W = 5\text{ km/jam}$).
2. **Menghitung beban waktu kerja nyata** tiap kurir dari 5 komponen: waktu persiapan di kantor ($t_{Int}$), berangkat dari kantor ke titik pertama ($t_{OW}$), keliling antar titik menggunakan heuristik TSP *Nearest Neighbor* + *2-opt Local Search* ($t_{Tra}$), serah terima ke pelanggan ($t_{Ext}$), dan kembali ke kantor ($t_{Ret}$).
3. **Membandingkan *k-Means* Murni vs RA-IE** menggunakan fungsi objektif selisih beban kerja:
   $$g(x) = \max_{1 \le k \le N_W}(t_W^k) - \min_{1 \le j \le N_W}(t_W^j)$$
4. **Mencetak hasil lengkap & menghasilkan grafik 300 DPI:**
   - *Trace table* langkah demi langkah untuk pembagian paket RA-IE (termasuk mekanisme *exclusion strategy*).
   - Tabel perbandingan 5 komponen waktu kerja antara *k-Means* Murni dan RA-IE.
   - Grafik `fig1_clusters.png` (peta klaster & rute kurir) dan `fig2_workload_bar.png` (*stacked bar chart* 5 komponen waktu).

### Ringkasan Hasil Simulasi
- ***k-Means* Murni:** $g(x) = 1234{,}79\text{ detik}$ ($20{,}58\text{ menit}$)
- **Algoritma RA-IE:** $g(x) = 326{,}65\text{ detik}$ ($5{,}44\text{ menit}$)
- **Penurunan Selisih Beban Kerja:** **73,55%**

---

## 2. Pembagian Tugas Anggota Kelompok

| Nama | NPM | Peran | File Kode | Rincian |
| :--- | :---: | :--- | :--- | :--- |
| **Muhammad Fikran Al Fariz** | `G1A024025` | Penyiap Data & Parameter, Menyusun Laporan | `config_data.py` | Menyiapkan data 15 titik lokasi paket, posisi kantor pusat, jumlah kurir, kecepatan jalan, serta waktu persiapan dan serah terima paket pada `config_data.py`. |
| **Ali Akbar Bermano** | `G1A024041` | Membuat Algoritma Utama, Menyusun Laporan | `ra_ie_algorithm.py` & `main.py` | Membuat inti algoritma RA-IE (pembagian paket per putaran, aturan melewati kurir yang bebannya sudah tinggi, dan pencatatan langkah kerja) serta metode *k-Means* pembanding pada `ra_ie_algorithm.py`. Menggabungkan seluruh file anggota, menghitung selisih beban kerja dan persentase penurunannya, serta menjalankan program utama pada `main.py`. |
| **Muhammad Abel Cakrawangsa** | `G1A024077` | Penghitung Jarak & Rute Kurir, Menyusun Laporan | `workload_tsp.py` | Membuat fungsi penghitung jarak antar titik, mencari urutan rute pengantaran terpendek untuk tiap kurir, dan menghitung total 5 komponen waktu kerja kurir pada `workload_tsp.py`. |
| **Afifah Chairunnisya** | `G1A024082` | Pembuat Tabel & Grafik, Menyusun Laporan | `reporting_viz.py` | Membuat tampilan tabel langkah kerja (*trace table*) dan tabel perbandingan hasil di terminal, serta membuat 2 grafik gambar (`fig1_clusters.png` dan `fig2_workload_bar.png`) pada `reporting_viz.py`. |

---

## 3. Struktur Proyek

```text
.
├── main.py                # Program utama & integrasi seluruh modul (Ali Akbar Bermano)
├── ra_ie_algorithm.py     # Algoritma inti RA-IE, k-Means baseline & evaluasi g(x) (Ali Akbar Bermano)
├── config_data.py         # Parameter Tabel 3 & dataset mini 15 titik paket (Muhammad Fikran Al Fariz)
├── workload_tsp.py        # Jarak Euclidean, rute TSP NN + 2-opt & 5 komponen waktu (Muhammad Abel Cakrawangsa)
├── reporting_viz.py       # Pencetakan Trace Table, tabel perbandingan & grafik 300 DPI (Afifah Chairunnisya)
├── test_workload_tsp.py   # Pengujian unit modul jarak, rute TSP & beban kerja (Muhammad Abel Cakrawangsa)
├── requirements.txt       # Daftar dependensi Python (numpy, scikit-learn, matplotlib)
├── .mailmap               # Penyeragaman nama penulis commit di riwayat Git
├── fig1_clusters.png      # Output Grafik 1: Peta klaster & rute k-Means Murni vs RA-IE
├── fig2_workload_bar.png  # Output Grafik 2: Stacked bar chart 5 komponen waktu kerja
├── pembagian_tugas.md     # Rincian pembagian tugas (Markdown)
└── README.md              # Dokumentasi proyek
```

---

## 4. Cara Menjalankan Program

### Prasyarat Library Python 3
```bash
pip install -r requirements.txt
```
> Alternatif tanpa file `requirements.txt`: `pip install numpy scikit-learn matplotlib`

### Menjalankan Simulasi Lengkap
**Di Git Bash / Linux / macOS:**
```bash
python main.py
```

**Di PowerShell / CMD (Windows):**
```powershell
python main.py
```

### Menampilkan *Trace Table*-nya Saja di Terminal
```bash
python -c "import config_data as c, ra_ie_algorithm as a, reporting_viz as r; _, _, tr = a.ra_ie(c.POINTS, c.DEPOT, c.N_WORKERS); r.print_trace_table(tr)"
```

### Menjalankan Pengujian Unit
Pengujian ini memverifikasi fungsi jarak Euclidean, total jarak rute, heuristik TSP *Nearest Neighbor* + *2-opt*, serta perhitungan 5 komponen waktu kerja kurir pada `workload_tsp.py`.
```bash
python -m unittest -v test_workload_tsp
```
