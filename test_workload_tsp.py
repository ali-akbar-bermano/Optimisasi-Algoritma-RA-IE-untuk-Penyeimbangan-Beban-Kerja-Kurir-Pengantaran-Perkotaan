"""
Pengujian Unit — Modul Perhitungan Jarak, Rute TSP, & Beban Kerja
Penanggung Jawab : Muhammad Abel Cakrawangsa (G1A024077)
Peran            : Penghitung Jarak & Rute Kurir, Menyusun Laporan
Tugas            : Memverifikasi fungsi jarak Euclidean, total jarak rute,
                   heuristik TSP Nearest Neighbor + 2-opt, dan perhitungan
                   5 komponen waktu kerja kurir pada workload_tsp.py.

Jalankan dengan:  python -m unittest -v test_workload_tsp
"""

import unittest

import numpy as np

from config_data import T_EXT_PER_PKG, T_INT_PER_PKG, WORKER_SPEED
from workload_tsp import (
    compute_worker_workload,
    euclidean_distance,
    route_total_distance,
    solve_tsp_nn_2opt,
)


def nearest_neighbor_route(point_indices, points, depot):
    """Rute Nearest Neighbor tanpa perbaikan 2-opt (pembanding pada pengujian)."""
    unvisited = list(point_indices)
    route = []
    current_pos = depot
    while unvisited:
        nearest_idx = min(
            unvisited,
            key=lambda idx: euclidean_distance(current_pos, points[idx]),
        )
        route.append(nearest_idx)
        current_pos = points[nearest_idx]
        unvisited.remove(nearest_idx)
    return route


class TestEuclideanDistance(unittest.TestCase):
    def test_jarak_titik_yang_sama_adalah_nol(self):
        titik = np.array([1000.0, 1000.0])
        self.assertAlmostEqual(euclidean_distance(titik, titik), 0.0)

    def test_segitiga_siku_siku_3_4_5(self):
        a = np.array([0.0, 0.0])
        b = np.array([3.0, 4.0])
        self.assertAlmostEqual(euclidean_distance(a, b), 5.0)


class TestRouteTotalDistance(unittest.TestCase):
    def setUp(self):
        self.depot = np.array([0.0, 0.0])
        self.points = np.array([[1.0, 0.0], [1.0, 1.0], [0.0, 1.0]])

    def test_rute_kosong_berjarak_nol(self):
        self.assertAlmostEqual(route_total_distance([], self.points, self.depot), 0.0)

    def test_rute_dihitung_pulang_pergi_ke_depot(self):
        # Depot -> P1 -> P2 -> Depot = 1 + 1 + sqrt(2)
        harapan = 1.0 + 1.0 + np.sqrt(2.0)
        self.assertAlmostEqual(
            route_total_distance([0, 1], self.points, self.depot),
            harapan,
        )


class TestSolveTsp(unittest.TestCase):
    def setUp(self):
        self.depot = np.array([0.0, 0.0])
        self.points = np.array([
            [2.0, 0.0],
            [4.0, 0.0],
            [6.0, 0.0],
            [8.0, 0.0],
        ])

    def test_semua_titik_dikunjungi_tepat_sekali(self):
        rute = solve_tsp_nn_2opt([0, 1, 2, 3], self.points, self.depot)
        self.assertEqual(sorted(rute), [0, 1, 2, 3])

    def test_titik_kolinear_menghasilkan_urutan_berurutan(self):
        rute = solve_tsp_nn_2opt([3, 1, 0, 2], self.points, self.depot)
        self.assertEqual(rute, [0, 1, 2, 3])

    def test_2opt_tidak_memperburuk_jarak_nearest_neighbor(self):
        points = np.array([
            [5.0, 0.0], [4.0, 3.0], [1.0, 1.0],
            [0.0, 5.0], [1.0, 4.0], [4.0, 4.0],
        ])
        depot = np.array([0.0, 0.0])
        indices = list(range(len(points)))

        rute_nn = nearest_neighbor_route(indices, points, depot)
        rute_2opt = solve_tsp_nn_2opt(indices, points, depot)

        jarak_nn = route_total_distance(rute_nn, points, depot)
        jarak_2opt = route_total_distance(rute_2opt, points, depot)

        self.assertLessEqual(jarak_2opt, jarak_nn + 1e-9)


class TestComputeWorkerWorkload(unittest.TestCase):
    def setUp(self):
        self.depot = np.array([0.0, 0.0])
        self.points = np.array([[0.0, 0.0], [0.0, 0.0]])

    def test_kurir_tanpa_paket_semua_komponen_nol(self):
        beban = compute_worker_workload([], self.points, self.depot)
        self.assertEqual(beban["n_packages"], 0)
        self.assertEqual(beban["route"], [])
        for kunci in ("t_int", "t_ow", "t_tra", "t_ext", "t_ret", "t_total"):
            self.assertAlmostEqual(beban[kunci], 0.0)

    def test_satu_paket_dihitung_sesuai_komponen_waktu(self):
        beban = compute_worker_workload([1], self.points, self.depot)
        self.assertEqual(beban["n_packages"], 1)
        self.assertEqual(beban["route"], [1])
        self.assertAlmostEqual(beban["t_int"], T_INT_PER_PKG)
        self.assertAlmostEqual(beban["t_ext"], T_EXT_PER_PKG)
        self.assertAlmostEqual(beban["t_tra"], 0.0)
        self.assertAlmostEqual(beban["t_ow"], 0.0)
        self.assertAlmostEqual(beban["t_ret"], 0.0)
        self.assertAlmostEqual(beban["t_total"], T_INT_PER_PKG + T_EXT_PER_PKG)

    def test_total_sama_dengan_jumlah_lima_komponen(self):
        beban = compute_worker_workload([0, 1], self.points, self.depot)
        jumlah_komponen = (
            beban["t_int"] + beban["t_ow"] + beban["t_tra"]
            + beban["t_ext"] + beban["t_ret"]
        )
        self.assertAlmostEqual(beban["t_total"], jumlah_komponen)

    def test_komponen_perjalanan_memakai_kecepatan_kurir(self):
        points = np.array([[300.0, 400.0]])
        beban = compute_worker_workload([0], points, self.depot)
        # Jarak berangkat = jarak kembali = 500 m
        self.assertAlmostEqual(beban["d_ow"], 500.0)
        self.assertAlmostEqual(beban["d_ret"], 500.0)
        self.assertAlmostEqual(beban["t_ow"], 500.0 / WORKER_SPEED)
        self.assertAlmostEqual(beban["t_ret"], 500.0 / WORKER_SPEED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
