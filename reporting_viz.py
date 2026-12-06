"""
Modul 4 — Output Tabel Terminal & Visualisasi Grafik (300 DPI)
Penanggung Jawab : Afifah Chairunnisya (G1A024082)
Peran            : Pembuat Tabel & Grafik, Menyusun Laporan
Tugas            : Membuat tampilan tabel langkah kerja (trace table) dan tabel
                   perbandingan hasil di terminal, serta membuat 2 grafik gambar
                   beresolusi 300 DPI (fig1_clusters.png dan fig2_workload_bar.png).
"""

import numpy as np
import matplotlib.pyplot as plt

from config_data import N_WORKERS, POINT_NAMES, WORKER_NAMES


def print_trace_table(trace_log: list[dict]):
    """Mencetak Trace Table jejak langkah pembagian paket RA-IE ke terminal."""
    print("\n" + "=" * 100)
    print("TRACE TABLE PROSES PEMBAGIAN TUGAS ALGORITMA RA-IE")
    print("=" * 100)
    header = (
        f"{'Putaran':<8} {'Kurir':<6} {'t_Wi Awal':>10} {'t_mean Awal':>12} "
        f"{'Status':<10} {'Paket':<6} {'Jarak ke mu':>12} {'t_Wi Baru':>10} {'t_mean Baru':>12}"
    )
    print(header)
    print("-" * 100)
    for row in trace_log:
        dist_str = f"{row['dist_centroid']:.1f} m" if row["dist_centroid"] is not None else "-"
        print(
            f"{row['round']:<8} {row['worker']:<6} {row['t_before']:>10.2f} {row['t_mean_before']:>12.2f} "
            f"{row['status']:<10} {row['point']:<6} {dist_str:>12} {row['t_after']:>10.2f} {row['t_mean_after']:>12.2f}"
        )


def print_comparison_table(res_km: dict, res_ra: dict, reduction_pct: float):
    """Mencetak tabel perbandingan 5 komponen waktu kerja antara k-Means Murni dan RA-IE."""
    print("\n" + "=" * 108)
    print("TABEL PERBANDINGAN HASIL: k-MEANS MURNI vs RA-IE (Satuan Waktu: Detik)")
    print("=" * 108)
    header = (
        f"{'Metode':<14} {'Kurir':<6} {'Jml Pkt':>7} {'t_Int':>9} {'t_OW':>9} "
        f"{'t_Tra':>9} {'t_Ext':>9} {'t_Ret':>9} {'Total t_W':>11} {'Rute Paket'}"
    )
    print(header)
    print("-" * 108)

    for method_name, res in [("k-Means Murni", res_km), ("RA-IE", res_ra)]:
        for w_idx, wd in enumerate(res["workers"]):
            route_str = "->".join(POINT_NAMES[p] for p in wd["route"])
            print(
                f"{method_name:<14} {WORKER_NAMES[w_idx]:<6} {wd['n_packages']:>7d} "
                f"{wd['t_int']:>9.2f} {wd['t_ow']:>9.2f} {wd['t_tra']:>9.2f} "
                f"{wd['t_ext']:>9.2f} {wd['t_ret']:>9.2f} {wd['t_total']:>11.2f}  {route_str}"
            )
        print(
            f"  >> Ringkasan {method_name:<13}: t_max = {res['t_max']:.2f} s | "
            f"t_min = {res['t_min']:.2f} s | g(x) = {res['g_x']:.2f} s | "
            f"Total seluruh kurir = {res['t_sum']:.2f} s"
        )
        print("-" * 108)

    print(f"Penurunan Selisih Beban Kerja g(x) oleh RA-IE : {reduction_pct:.2f}%")
    print(f"  k-Means Murni g(x) = {res_km['g_x']:.2f} detik ({res_km['g_x']/60:.2f} menit)")
    print(f"  RA-IE         g(x) = {res_ra['g_x']:.2f} detik ({res_ra['g_x']/60:.2f} menit)")
    print("=" * 108)


def plot_clusters(points, depot, centroids, res_km, res_ra, filename="fig1_clusters.png"):
    """Grafik 1: Scatter plot 2 panel (kiri: k-Means Murni, kanan: RA-IE)."""
    colors = ["#1f77b4", "#2ca02c", "#ff7f0e"]
    markers = ["o", "s", "^"]

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.2), dpi=300, sharex=True, sharey=True)
    panels = [
        (axes[0], res_km, f"(a) k-Means Murni\ng(x) = {res_km['g_x']:.2f} detik"),
        (axes[1], res_ra, f"(b) Algoritma RA-IE\ng(x) = {res_ra['g_x']:.2f} detik"),
    ]

    label_offsets = {
        0: (-10, -52),   # P1
        1: (25, -45),    # P2
        2: (-68, 25),    # P3
        3: (24, 24),     # P4
        4: (30, 20),     # P5
        5: (-25, 36),    # P6
        6: (30, 26),     # P7
        7: (-72, 22),    # P8
        8: (30, -35),    # P9
        9: (-18, 36),    # P10
        10: (-68, -42),  # P11
        11: (26, -32),   # P12
        12: (30, -35),   # P13
        13: (-32, 38),   # P14
        14: (-76, -38),  # P15
    }

    for ax, res, title in panels:
        ax.set_facecolor("#fafafa")
        ax.grid(True, linestyle="--", alpha=0.45, linewidth=0.7)

        for w_idx, wd in enumerate(res["workers"]):
            route = wd["route"]
            if route:
                path_coords = np.vstack([depot, points[route], depot])
                ax.plot(
                    path_coords[:, 0], path_coords[:, 1],
                    color=colors[w_idx], linestyle="-", linewidth=1.3, alpha=0.55, zorder=2
                )
                pts_w = points[route]
                ax.scatter(
                    pts_w[:, 0], pts_w[:, 1],
                    c=colors[w_idx], marker=markers[w_idx], s=85,
                    edgecolors="black", linewidths=0.7, zorder=4,
                    label=f"{WORKER_NAMES[w_idx]} ({wd['n_packages']} pkt, {wd['t_total']:.0f} s)"
                )

        for idx, (x_val, y_val) in enumerate(points):
            dx, dy = label_offsets.get(idx, (20, 25))
            ax.annotate(
                POINT_NAMES[idx],
                (x_val, y_val),
                xytext=(x_val + dx, y_val + dy),
                fontsize=7.8, fontweight="bold", color="#1a1a1a", zorder=5
            )

        ax.scatter(
            centroids[:, 0], centroids[:, 1],
            c="none", edgecolors="#444444", marker="D", s=105, linewidths=1.5,
            zorder=3, label="Centroid Awal (μ)"
        )

        ax.scatter(
            depot[0], depot[1],
            c="#d62728", marker="*", s=270, edgecolors="black", linewidths=0.9,
            zorder=6, label="Kantor Pusat (1000, 1000)"
        )

        ax.set_title(title, fontsize=10.5, fontweight="bold", pad=8)
        ax.set_xlabel("Koordinat X (meter)", fontsize=9.5)
        ax.set_xlim(280, 2020)
        ax.set_ylim(120, 1520)
        ax.legend(loc="lower left", fontsize=7.6, framealpha=0.93, edgecolor="#cccccc")

    axes[0].set_ylabel("Koordinat Y (meter)", fontsize=9.5)
    plt.tight_layout(pad=1.2)
    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[OK] Grafik 1 disimpan ke: {filename}")


def plot_workload_bars(res_km, res_ra, filename="fig2_workload_bar.png"):
    """Grafik 2: Stacked bar chart 5 komponen waktu kerja tiap pekerja."""
    comp_keys = ["t_ow", "t_int", "t_tra", "t_ext", "t_ret"]
    comp_labels = [
        r"$t_{OW}$ (Berangkat)",
        r"$t_{Int}$ (Persiapan)",
        r"$t_{Tra}$ (Antar Titik/TSP)",
        r"$t_{Ext}$ (Serah Terima)",
        r"$t_{Ret}$ (Kembali)",
    ]
    comp_colors = ["#8c569b", "#d62728", "#2ca02c", "#ff7f0e", "#1f77b4"]

    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9), dpi=300, sharey=True)
    y_max = max(res_km["t_max"], res_ra["t_max"]) * 1.18

    panels = [
        (axes[0], res_km, f"(a) k-Means Murni — g(x) = {res_km['g_x']:.2f} s"),
        (axes[1], res_ra, f"(b) Algoritma RA-IE — g(x) = {res_ra['g_x']:.2f} s"),
    ]

    x_pos = np.arange(N_WORKERS)
    bar_width = 0.52

    for ax, res, title in panels:
        ax.set_facecolor("#fafafa")
        ax.grid(axis="y", linestyle="--", alpha=0.45, linewidth=0.7, zorder=0)

        bottom = np.zeros(N_WORKERS)
        for key, label, color in zip(comp_keys, comp_labels, comp_colors):
            vals = np.array([wd[key] for wd in res["workers"]])
            ax.bar(
                x_pos, vals, width=bar_width, bottom=bottom,
                label=label, color=color, edgecolor="white", linewidth=0.6, zorder=3
            )
            bottom += vals

        ax.axhline(
            res["t_mean"], color="#222222", linestyle="--", linewidth=1.25, zorder=4
        )

        for idx, wd in enumerate(res["workers"]):
            ax.text(
                x_pos[idx], wd["t_total"] + y_max * 0.022,
                f"{wd['t_total']:.1f} s\n({wd['n_packages']} pkt)",
                ha="center", va="bottom", fontsize=8.3, fontweight="bold", color="#1a1a1a",
                zorder=5,
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.82)
            )

        ax.text(
            0.97, 0.95, f"Garis putus-putus = Rata-rata ({res['t_mean']:.1f} s)",
            transform=ax.transAxes, ha="right", va="top",
            fontsize=7.6, style="italic", color="#222222", zorder=6,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#bbbbbb", alpha=0.92)
        )

        ax.set_title(title, fontsize=10.2, fontweight="bold", pad=8)
        ax.set_xticks(x_pos)
        ax.set_xticklabels(WORKER_NAMES, fontsize=9.5, fontweight="bold")
        ax.set_ylim(0, y_max * 1.07)

    axes[0].set_ylabel("Total Waktu Kerja (detik)", fontsize=9.5)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels,
        loc="upper center", ncol=5, fontsize=8.3, frameon=True,
        bbox_to_anchor=(0.5, 1.03), edgecolor="#cccccc"
    )

    plt.tight_layout(rect=[0, 0, 1, 0.94], pad=1.0)
    plt.savefig(filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"[OK] Grafik 2 disimpan ke: {filename}")
