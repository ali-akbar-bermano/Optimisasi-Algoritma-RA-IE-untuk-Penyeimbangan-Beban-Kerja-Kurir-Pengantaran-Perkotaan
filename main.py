"""
Program Utama (Entry Point & Integrasi Seluruh Modul)
Penanggung Jawab : Ali Akbar Bermano (G1A024041)
Peran            : Membuat Algoritma Utama, Menyusun Laporan
Tugas            : Menggabungkan seluruh file anggota (config_data,
                   workload_tsp, ra_ie_algorithm, reporting_viz), menghitung
                   selisih beban kerja dan persentase penurunannya, serta
                   menjalankan program utama dan mengekspor grafik 300 DPI.
"""

import os

from config_data import (
    N_WORKERS,
    DEPOT,
    POINTS,
    WORKER_NAMES,
    RANDOM_STATE,
    print_dataset_summary,
)
from ra_ie_algorithm import (
    run_kmeans_baseline,
    evaluate_solution,
    ra_ie,
    compute_improvement_percentage,
)
from reporting_viz import (
    print_trace_table,
    print_comparison_table,
    plot_clusters,
    plot_workload_bars,
)


def main():
    # 1. Cetak parameter dataset mini
    print_dataset_summary()

    # 2. Jalankan k-Means Murni sebagai baseline
    km_labels, centroids = run_kmeans_baseline(POINTS, N_WORKERS, random_state=RANDOM_STATE)
    res_km = evaluate_solution(km_labels, POINTS, DEPOT, N_WORKERS)

    print("\nCentroid Awal Hasil k-Means (random_state=42):")
    for i, c in enumerate(centroids):
        print(f"  mu_{i + 1} ({WORKER_NAMES[i]}) = ({c[0]:.2f}, {c[1]:.2f})")

    # 3. Jalankan algoritma RA-IE
    ra_encoding, _, trace_log = ra_ie(POINTS, DEPOT, N_WORKERS, random_state=RANDOM_STATE)
    res_ra = evaluate_solution(ra_encoding, POINTS, DEPOT, N_WORKERS)

    # 4. Hitung persentase penurunan selisih beban kerja g(x)
    reduction_pct = compute_improvement_percentage(res_km["g_x"], res_ra["g_x"])

    # 5. Cetak Trace Table & Tabel Perbandingan ke terminal
    print_trace_table(trace_log)
    print_comparison_table(res_km, res_ra, reduction_pct)

    print(f"\nInteger Encoding k-Means Murni : {[int(v) + 1 for v in km_labels]}")
    print(f"Integer Encoding RA-IE         : {[int(v) + 1 for v in ra_encoding]}")

    # 6. Simpan 2 grafik hasil eksperimen (300 DPI) di folder proyek ini
    base_dir = os.path.dirname(os.path.abspath(__file__))
    plot_clusters(
        POINTS, DEPOT, centroids, res_km, res_ra,
        filename=os.path.join(base_dir, "fig1_clusters.png"),
    )
    plot_workload_bars(
        res_km, res_ra,
        filename=os.path.join(base_dir, "fig2_workload_bar.png"),
    )


if __name__ == "__main__":
    main()
