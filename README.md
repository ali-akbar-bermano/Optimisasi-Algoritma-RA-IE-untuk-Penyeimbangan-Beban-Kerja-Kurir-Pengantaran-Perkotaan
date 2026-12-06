# Proyek Simulasi RA-IE (Versi Modular untuk 4 Anggota Kelompok)

Folder ini berisi pemecahan kode `ra_ie_simulation.py` menjadi 5 file Python modular yang dibagi ke **4 anggota kelompok**, dengan porsi tugas inti dan integrasi terbesar dipegang oleh **Anggota 1 (Lead Developer)**.

## Pembagian Tugas Kelompok (4 Orang)

| Anggota | Peran | File yang Dikerjakan | Porsi & Rincian Tugas |
| :--- | :--- | :--- | :--- |
| **Anggota 1 (Anda)** | **Lead Developer & Core Algorithm** *(Porsi Terbanyak)* | `ra_ie_algorithm.py` & `main.py` | Mengimplementasikan **algoritma inti RA-IE** (inisialisasi centroid *k-Means*, loop pembagian tugas, *exclusion strategy*, *trace log*), baseline *k-Means*, evaluasi fungsi objektif $g(x)$, persentase penurunan beban, serta mengintegrasikan seluruh modul di `main.py`. |
| **Anggota 2** | Dataset & Konfigurasi | `config_data.py` | Mendefinisikan parameter operasional Tabel 3 jurnal asli ($t_i^{In}, t_i^{Ex}, s_W$, Depot), merancang 15 koordinat titik pengantaran, dan mencetak ringkasan parameter. |
| **Anggota 3** | Rute TSP & Beban Kerja | `workload_tsp.py` | Membuat fungsi jarak Euclidean, penyelesai rute TSP (*Nearest Neighbor* + perbaikan *2-opt Local Search*), dan perhitungan 5 komponen waktu kerja kurir ($t_{Int}, t_{OW}, t_{Tra}, t_{Ext}, t_{Ret}$). |
| **Anggota 4** | Pelaporan & Visualisasi | `reporting_viz.py` | Membuat tampilan *Trace Table* & tabel perbandingan di terminal, serta membuat 2 grafik resolusi 300 DPI (`fig1_clusters.png` & `fig2_workload_bar.png`). |

## Cara Menjalankan Program

### Di Git Bash:
```bash
cd "/d/SEMESTER 5/daa UAS/ra_ie_project"
python main.py
```

### Di PowerShell / CMD:
```powershell
cd "d:\SEMESTER 5\daa UAS\ra_ie_project"
python main.py
```

### Mencetak *Trace Table*-nya Saja (Git Bash):
```bash
cd "/d/SEMESTER 5/daa UAS/ra_ie_project"
python -c "import config_data as c, ra_ie_algorithm as a, reporting_viz as r; _, _, tr = a.ra_ie(c.POINTS, c.DEPOT, c.N_WORKERS); r.print_trace_table(tr)"
```
