# Pembagian Tugas Kelompok (4 Orang)

Berikut pembagian pengerjaan kode simulasi algoritma RA-IE di folder `ra_ie_project`:

| Nama | NPM | Peran | Rincian |
| :--- | :---: | :--- | :--- |
| Muhammad Fikran Al Fariz | G1A024025 | Penyiap Data & Parameter, Menyusun Laporan | Menyiapkan data 15 titik lokasi paket, posisi kantor pusat, jumlah kurir, kecepatan jalan, serta waktu persiapan dan serah terima paket pada `config_data.py`. |
| Ali Akbar Bermano | G1A024041 | Membuat Algoritma Utama, Menyusun Laporan | Membuat inti algoritma RA-IE (pembagian paket per putaran, aturan melewati kurir yang bebannya sudah tinggi, dan pencatatan langkah kerja) serta metode *k-Means* pembanding pada `ra_ie_algorithm.py`. Menggabungkan seluruh file anggota, menghitung selisih beban kerja dan persentase penurunannya, serta menjalankan program utama pada `main.py`. |
| Muhammad Abel Cakrawangsa | G1A024077 | Penghitung Jarak & Rute Kurir, Menyusun Laporan | Membuat fungsi penghitung jarak antar titik, mencari urutan rute pengantaran terpendek untuk tiap kurir, dan menghitung total 5 komponen waktu kerja kurir pada `workload_tsp.py`. |
| Afifah Chairunnisya | G1A024082 | Pembuat Tabel & Grafik, Menyusun Laporan | Membuat tampilan tabel langkah kerja (*trace table*) dan tabel perbandingan hasil di terminal, serta membuat 2 grafik gambar (`fig1_clusters.png` dan `fig2_workload_bar.png`) pada `reporting_viz.py`. |
