"""
Modul 1 — Dataset & Parameter Simulasi
Penanggung Jawab : Muhammad Fikran Al Fariz (G1A024025)
Peran            : Penyiap Data & Parameter, Menyusun Laporan
Tugas            : Menyiapkan data 15 titik lokasi paket, posisi kantor pusat,
                   jumlah kurir, kecepatan jalan, serta waktu persiapan dan
                   serah terima paket (mengacu pada Tabel 3 jurnal
                   Moreno-Saavedra dkk., 2024).
"""

import numpy as np

# =============================================================================
# PARAMETER OPERASIONAL (Mengacu pada Tabel 3 Jurnal Asli)
# =============================================================================
N_WORKERS = 3
DEPOT = np.array([1000.0, 1000.0])  # Kantor pusat (Delivery Center) dalam meter

T_INT_PER_PKG = 57.64            # Waktu persiapan internal di kantor per paket (detik)
T_EXT_PER_PKG = 132.76           # Waktu serah terima eksternal per paket (detik)
WORKER_SPEED = 5000.0 / 3600.0   # Kecepatan jalan kurir: 5 km/jam (~1.3889 m/detik)
RANDOM_STATE = 42

# =============================================================================
# DATASET MINI: 15 TITIK PENGANTARAN PADA AREA 2000 m x 2000 m
# =============================================================================
# Sebaran dirancang timpang agar perbedaan k-Means murni vs RA-IE terlihat jelas:
# - P1..P9   : Zona padat dekat kantor pusat (sisi utara-timur laut)
# - P10..P12 : Zona sedang (sisi barat daya)
# - P13..P15 : Zona menyebar jauh (sisi tenggara)
POINTS = np.array([
    [1060, 1140],  # P1  - Area padat (dekat pusat)
    [1170, 1080],  # P2  - Area padat
    [980,  1250],  # P3  - Area padat
    [1150, 1240],  # P4  - Area padat
    [1290, 1150],  # P5  - Area padat
    [1080, 1370],  # P6  - Area padat
    [1280, 1340],  # P7  - Area padat
    [900,  1120],  # P8  - Area padat (tepi barat zona padat)
    [1360, 1020],  # P9  - Area padat (tepi timur zona padat)
    [560,  760],   # P10 - Area sedang (barat daya)
    [440,  610],   # P11 - Area sedang
    [680,  580],   # P12 - Area sedang
    [1720, 420],   # P13 - Area menyebar jauh (tenggara)
    [1860, 740],   # P14 - Area menyebar jauh (timur jauh)
    [1520, 240],   # P15 - Area menyebar jauh (selatan-tenggara)
], dtype=float)

POINT_NAMES = [f"P{i + 1}" for i in range(len(POINTS))]
WORKER_NAMES = [f"W{i + 1}" for i in range(N_WORKERS)]


def print_dataset_summary():
    """Mencetak ringkasan parameter simulasi ke terminal."""
    print("=" * 75)
    print("SIMULASI WORKLOAD BALANCING: k-MEANS MURNI vs RA-IE")
    print("=" * 75)
    print(f"Jumlah Kurir (N_W)     : {N_WORKERS}")
    print(f"Jumlah Paket (N_p)     : {len(POINTS)}")
    print(f"Kantor Pusat (Depot)   : ({DEPOT[0]:.0f}, {DEPOT[1]:.0f}) m")
    print(f"t_Int per paket        : {T_INT_PER_PKG:.2f} detik")
    print(f"t_Ext per paket        : {T_EXT_PER_PKG:.2f} detik")
    print(f"Kecepatan kurir (s_W)  : 5 km/jam ({WORKER_SPEED:.4f} m/detik)")
