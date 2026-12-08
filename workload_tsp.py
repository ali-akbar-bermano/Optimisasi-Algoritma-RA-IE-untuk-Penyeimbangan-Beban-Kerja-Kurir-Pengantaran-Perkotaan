"""
Modul 2 — Perhitungan Jarak, Rute TSP (Nearest Neighbor + 2-opt), & Beban Kerja
Penanggung Jawab : Muhammad Abel Cakrawangsa (G1A024077)
Peran            : Penghitung Jarak & Rute Kurir, Menyusun Laporan
Tugas            : Membuat fungsi penghitung jarak antar titik, mencari urutan
                   rute pengantaran terpendek untuk tiap kurir (Nearest Neighbor
                   + perbaikan 2-opt Local Search), dan menghitung total 5
                   komponen waktu kerja kurir (t_Int, t_OW, t_Tra, t_Ext, t_Ret).
"""

import numpy as np
from config_data import T_INT_PER_PKG, T_EXT_PER_PKG, WORKER_SPEED


def euclidean_distance(a: np.ndarray, b: np.ndarray) -> float:
    """Menghitung jarak garis lurus (Euclidean) antara dua titik 2D."""
    return float(np.linalg.norm(a - b))


def route_total_distance(route_indices: list[int], points: np.ndarray, depot: np.ndarray) -> float:
    """Menghitung total jarak rute: Depot -> p_0 -> ... -> p_{m-1} -> Depot."""
    if not route_indices:
        return 0.0
    total = euclidean_distance(depot, points[route_indices[0]])
    for k in range(len(route_indices) - 1):
        total += euclidean_distance(points[route_indices[k]], points[route_indices[k + 1]])
    total += euclidean_distance(points[route_indices[-1]], depot)
    return total


def solve_tsp_nn_2opt(point_indices: list[int], points: np.ndarray, depot: np.ndarray) -> list[int]:
    """
    Menyusun urutan kunjungan paket memakai heuristik Nearest Neighbor
    dimulai dari kantor pusat, diikuti perbaikan Local Search 2-opt.
    """
    if len(point_indices) <= 1:
        return list(point_indices)

    # Tahap 1: Nearest Neighbor mulai dari kantor pusat (Depot)
    unvisited = list(point_indices)
    route = []
    current_pos = depot

    while unvisited:
        nearest_idx = min(
            unvisited,
            key=lambda idx: euclidean_distance(current_pos, points[idx])
        )
        route.append(nearest_idx)
        current_pos = points[nearest_idx]
        unvisited.remove(nearest_idx)

    # Tahap 2: Perbaikan 2-opt Local Search (memperhitungkan jarak dari & ke Depot)
    improved = True
    best_dist = route_total_distance(route, points, depot)
    while improved:
        improved = False
        n = len(route)
        for i in range(n - 1):
            for j in range(i + 1, n):
                candidate = route[:i] + route[i:j + 1][::-1] + route[j + 1:]
                cand_dist = route_total_distance(candidate, points, depot)
                if cand_dist + 1e-9 < best_dist:
                    route = candidate
                    best_dist = cand_dist
                    improved = True
                    break
            if improved:
                break

    return route


def compute_worker_workload(point_indices: list[int], points: np.ndarray, depot: np.ndarray) -> dict:
    """
    Menghitung 5 komponen waktu kerja kurir (dalam detik):
    t_W = t_Int + t_OW + t_Tra + t_Ext + t_Ret
    """
    n_pkg = len(point_indices)
    if n_pkg == 0:
        return {
            "n_packages": 0,
            "route": [],
            "t_int": 0.0,
            "t_ow": 0.0,
            "t_tra": 0.0,
            "t_ext": 0.0,
            "t_ret": 0.0,
            "t_total": 0.0,
            "d_ow": 0.0,
            "d_tra": 0.0,
            "d_ret": 0.0,
        }

    route = solve_tsp_nn_2opt(point_indices, points, depot)

    t_int = n_pkg * T_INT_PER_PKG
    t_ext = n_pkg * T_EXT_PER_PKG

    d_ow = euclidean_distance(depot, points[route[0]])
    d_ret = euclidean_distance(points[route[-1]], depot)
    d_tra = sum(
        euclidean_distance(points[route[k]], points[route[k + 1]])
        for k in range(len(route) - 1)
    )

    t_ow = d_ow / WORKER_SPEED
    t_tra = d_tra / WORKER_SPEED
    t_ret = d_ret / WORKER_SPEED
    t_total = t_int + t_ow + t_tra + t_ext + t_ret

    return {
        "n_packages": n_pkg,
        "route": route,
        "t_int": t_int,
        "t_ow": t_ow,
        "t_tra": t_tra,
        "t_ext": t_ext,
        "t_ret": t_ret,
        "t_total": t_total,
        "d_ow": d_ow,
        "d_tra": d_tra,
        "d_ret": d_ret,
    }
