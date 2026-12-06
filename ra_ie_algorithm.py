"""
Modul 3 (INTI) — Algoritma k-Means Baseline, RA-IE, & Evaluasi Fungsi Objektif
Penanggung Jawab : [ISI NAMA ANDA / ANGGOTA 1] ([ISI NPM 1]) — Lead Developer
Tugas            : Mengimplementasikan logika inti penelitian, yaitu:
                   1. Inisialisasi centroid & baseline k-Means murni.
                   2. Algoritma RA-IE (Recursive Algorithm with k-Means
                      Initialization and Integer Encoding) beserta mekanisme
                      exclusion strategy dan pencatatan trace log tiap putaran.
                   3. Evaluasi vektor Integer Encoding x dan fungsi objektif g(x).
                   4. Perhitungan persentase penurunan selisih beban kerja.
"""

import numpy as np
from sklearn.cluster import KMeans

from config_data import POINT_NAMES, WORKER_NAMES
from workload_tsp import euclidean_distance, compute_worker_workload


def run_kmeans_baseline(points: np.ndarray, n_workers: int, random_state: int = 42):
    """Menjalankan k-Means murni untuk mendapatkan label klaster dan centroid awal."""
    kmeans = KMeans(n_clusters=n_workers, random_state=random_state, n_init=10)
    labels = kmeans.fit_predict(points)
    centroids = kmeans.cluster_centers_
    return labels, centroids


def evaluate_solution(encoding: np.ndarray, points: np.ndarray, depot: np.ndarray, n_workers: int) -> dict:
    """
    Mengevaluasi vektor Integer Encoding x = (x_1, ..., x_Np) dan menghitung
    fungsi objektif g(x) = max(t_W^k) - min(t_W^j).
    """
    workers_data = []
    for w in range(n_workers):
        assigned = [idx for idx, owner in enumerate(encoding) if owner == w]
        workers_data.append(compute_worker_workload(assigned, points, depot))

    totals = [wd["t_total"] for wd in workers_data]
    g_x = max(totals) - min(totals)

    return {
        "encoding": encoding.copy(),
        "workers": workers_data,
        "g_x": g_x,
        "t_max": max(totals),
        "t_min": min(totals),
        "t_mean": float(np.mean(totals)),
        "t_sum": float(np.sum(totals)),
    }


def ra_ie(points: np.ndarray, depot: np.ndarray, n_workers: int, random_state: int = 42):
    """
    Algoritma RA-IE (Recursive Algorithm with k-Means Initialization
    and Integer Encoding) sesuai Algorithm 2 pada Moreno-Saavedra et al. (2024).

    Mengembalikan:
      - encoding  : vektor Integer Encoding (0-indexed untuk tiap kurir)
      - centroids : koordinat centroid awal hasil k-Means
      - trace_log : riwayat langkah penugasan/pengecualian di setiap putaran
    """
    # Langkah 1: Inisialisasi centroid dengan k-Means
    _, centroids = run_kmeans_baseline(points, n_workers, random_state=random_state)

    # Langkah 2: Inisialisasi daftar paket tiap pekerja & waktu kerja awal = 0
    n_points = len(points)
    encoding = np.full(n_points, -1, dtype=int)
    assigned_points = [[] for _ in range(n_workers)]
    work_times = np.zeros(n_workers, dtype=float)
    available = set(range(n_points))

    trace_log = []
    round_num = 0

    # Langkah 3: Loop pembagian tugas sampai semua paket habis
    while available:
        round_num += 1
        t_mean = float(np.mean(work_times))

        for i in range(n_workers):
            if not available:
                break

            t_before = work_times[i]
            mean_before = t_mean

            # Exclusion Strategy: hanya pekerja dengan t_Wi <= t_Wmean yang menerima paket
            if work_times[i] <= t_mean + 1e-9:
                # Cari titik kosong terdekat ke centroid mu_i (jarak Euclidean)
                nearest_pt = min(
                    available,
                    key=lambda p: euclidean_distance(points[p], centroids[i])
                )
                dist_to_centroid = euclidean_distance(points[nearest_pt], centroids[i])

                # Tugaskan titik ke pekerja i (Integer Encoding)
                encoding[nearest_pt] = i
                assigned_points[i].append(nearest_pt)
                available.remove(nearest_pt)

                # Hitung ulang waktu kerja kurir i memakai 5 komponen waktu
                wd = compute_worker_workload(assigned_points[i], points, depot)
                work_times[i] = wd["t_total"]

                # Perbarui rata-rata t_Wmean
                t_mean = float(np.mean(work_times))

                trace_log.append({
                    "round": round_num,
                    "worker": WORKER_NAMES[i],
                    "status": "Assigned",
                    "point": POINT_NAMES[nearest_pt],
                    "dist_centroid": dist_to_centroid,
                    "t_before": t_before,
                    "t_mean_before": mean_before,
                    "t_after": work_times[i],
                    "t_mean_after": t_mean,
                })
            else:
                # Pekerja i dilewati (excluded) karena bebannya di atas rata-rata
                trace_log.append({
                    "round": round_num,
                    "worker": WORKER_NAMES[i],
                    "status": "Excluded",
                    "point": "-",
                    "dist_centroid": None,
                    "t_before": t_before,
                    "t_mean_before": mean_before,
                    "t_after": t_before,
                    "t_mean_after": mean_before,
                })

    return encoding, centroids, trace_log


def compute_improvement_percentage(g_baseline: float, g_ra_ie: float) -> float:
    """Menghitung persentase penurunan fungsi objektif g(x) oleh RA-IE."""
    if g_baseline <= 0:
        return 0.0
    return ((g_baseline - g_ra_ie) / g_baseline) * 100.0
