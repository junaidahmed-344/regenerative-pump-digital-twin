"""Recompute the project's validation numbers and redraw the figures in figures/.

    python analysis/validation_analysis.py

Inputs (all in data/):
    cfd_validation.csv          measured vs CFD mass flow at seven speeds (thesis Table 4)
    mesh_convergence.csv        mesh-independence study (thesis Table 3)
    rig_operating_points.csv    test-rig readings at eight supply voltages
    twin_inputs/*.csv           400 s of RPM, inlet and outlet pressure fed to the twin
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT / "data", ROOT / "figures"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
NAVY, ORANGE, TEAL, GREY = "#1f3b73", "#e07b39", "#2a9d8f", "#8d99ae"


def load(name):
    return np.genfromtxt(DATA / name, delimiter=",", names=True)


def validation():
    d = load("cfd_validation.csv")
    rpm, meas, cfd = d["rpm"], d["measured_flow_kg_s"], d["cfd_flow_kg_s"]
    rel = (cfd - meas) / meas * 100
    mape = np.mean(np.abs(rel))
    r2 = 1 - np.sum((meas - cfd) ** 2) / np.sum((meas - meas.mean()) ** 2)
    k_meas, k_cfd = np.polyfit(rpm, meas, 1), np.polyfit(rpm, cfd, 1)

    print("CFD vs measured mass flow rate")
    for r, m, c, e in zip(rpm, meas, cfd, rel):
        print(f"  {r:6.0f} rpm  measured {m:.3f}  CFD {c:.4f}  error {e:+5.2f} %")
    print(f"  mean absolute error {mape:.2f} %, max {np.abs(rel).max():.2f} %, R^2 = {r2:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    ax.plot(rpm, meas, "o", ms=8, color=NAVY, label="experiment (flow sensor)")
    ax.plot(rpm, cfd, "s", ms=7, mfc="none", mew=2, color=ORANGE, label="CFD (ANSYS Fluent, MRF)")
    xx = np.linspace(rpm.min(), rpm.max(), 50)
    ax.plot(xx, np.polyval(k_meas, xx), color=NAVY, lw=1, alpha=0.5)
    ax.set_xlabel("pump speed [rpm]"); ax.set_ylabel("mass flow rate [kg/s]")
    ax.set_title("CFD validation against the test rig"); ax.legend(frameon=False)
    ax.grid(alpha=0.25)
    ax = axes[1]
    ax.bar(rpm.astype(int).astype(str), rel, color=TEAL)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xlabel("pump speed [rpm]"); ax.set_ylabel("CFD error [%]")
    ax.set_title(f"Relative error (mean {mape:.1f} %, max {np.abs(rel).max():.1f} %)")
    ax.grid(alpha=0.25, axis="y")
    fig.tight_layout(); fig.savefig(FIG / "cfd_validation.png", dpi=170); plt.close(fig)
    return mape, np.abs(rel).max(), r2


def mesh():
    d = load("mesh_convergence.csv")
    n, q = d["elements"], d["flow_kg_s"]
    change = np.abs(np.diff(q)) / q[1:] * 100
    print("Mesh independence")
    for a, b, c in zip(n[:-1], n[1:], change):
        print(f"  {a:>9.0f} -> {b:>9.0f} elements: change {c:.2f} %")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.semilogx(n, q, "o-", color=NAVY, lw=2, ms=8)
    for x, y in zip(n, q):
        ax.annotate(f"{y:.4f}", (x, y), textcoords="offset points", xytext=(0, 9), ha="center")
    ax.set_xlabel("number of cells"); ax.set_ylabel("predicted mass flow [kg/s]")
    ax.set_title(f"Mesh independence (last change {change[-1]:.2f} %)")
    ax.set_ylim(0.18, 0.245); ax.grid(alpha=0.25, which="both")
    fig.tight_layout(); fig.savefig(FIG / "mesh_convergence.png", dpi=170); plt.close(fig)


# Outlet-pressure boundary condition used in Fluent, written in the project's CFD notes
# as a polynomial in pump speed (Pa, rpm). Coefficients copied as written.
P_OUT_POLY = [-1.9741e-08, 9.3266e-05, -0.11107, 62.6795, 62.6795]


def rig():
    d = load("rig_operating_points.csv")
    v, q, rpm, p = d["supply_voltage_v"], d["mass_flow_kg_s"], d["rpm"], d["outlet_pressure_pa"]
    p_fit = np.polyval(P_OUT_POLY, rpm)
    print("Test rig operating points and the Fluent outlet-pressure polynomial")
    for a, b, c, e in zip(v, rpm, p, p_fit):
        print(f"  {a:4.0f} V  {b:6.0f} rpm  measured {c:8.0f} Pa  polynomial {e:8.0f} Pa")

    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    ax = axes[0]
    ax.plot(v, rpm, "o-", color=NAVY, lw=2, ms=7)
    ax.set_xlabel("supply voltage set by PWM [V]"); ax.set_ylabel("pump speed [rpm]")
    ax.set_title("Speed control through the motor driver")
    ax = axes[1]
    ax.plot(rpm, q, "o-", color=TEAL, lw=2, ms=7)
    ax.set_xlabel("pump speed [rpm]"); ax.set_ylabel("mass flow rate [kg/s]")
    ax.set_title("Flow rate (YF-S201 flow sensor)")
    ax = axes[2]
    ax.plot(rpm, p / 1e3, "o", color=NAVY, ms=8, label="measured")
    xx = np.linspace(rpm.min(), rpm.max(), 100)
    ax.plot(xx, np.polyval(P_OUT_POLY, xx) / 1e3, color=ORANGE, lw=2,
            label="polynomial used as Fluent BC")
    ax.set_xlabel("pump speed [rpm]"); ax.set_ylabel("outlet pressure [kPa]")
    ax.set_title("Outlet pressure (HK1100C sensor)"); ax.legend(frameon=False)
    for a in axes:
        a.grid(alpha=0.25)
    fig.tight_layout(); fig.savefig(FIG / "rig_operating_points.png", dpi=170); plt.close(fig)


def twin_inputs():
    t, rpm = load("twin_inputs/rpm.csv")["time_s"], load("twin_inputs/rpm.csv")["rpm"]
    p_in = load("twin_inputs/inlet_pressure.csv")["inlet_pressure_pa"]
    p_out = load("twin_inputs/outlet_pressure.csv")["outlet_pressure_pa"]
    run = t > 0
    print("Live input series fed to the twin (t > 0 s)")
    for name, x in [("RPM", rpm), ("inlet pressure [Pa]", p_in), ("outlet pressure [Pa]", p_out)]:
        print(f"  {name:22s} mean {x[run].mean():10.1f}  min {x[run].min():10.1f}  max {x[run].max():10.1f}")

    fig, axes = plt.subplots(2, 1, figsize=(11, 6), sharex=True)
    axes[0].plot(t, rpm, color=NAVY, lw=1.2)
    axes[0].set_ylabel("pump speed [rpm]"); axes[0].set_title("Sensor data fed to the digital twin")
    axes[1].plot(t, p_out / 1e3, color=ORANGE, lw=1.2, label="outlet")
    axes[1].plot(t, p_in / 1e3, color=TEAL, lw=1.2, label="inlet")
    axes[1].set_ylabel("pressure [kPa]"); axes[1].set_xlabel("time [s]")
    axes[1].legend(frameon=False, loc="center right")
    for a in axes:
        a.grid(alpha=0.25)
    fig.tight_layout(); fig.savefig(FIG / "twin_inputs.png", dpi=170); plt.close(fig)


def architecture():
    fig, ax = plt.subplots(figsize=(12, 4.6)); ax.axis("off")
    bw, bh = 0.2, 0.24

    def box(x, y, text, c):
        ax.add_patch(FancyBboxPatch((x, y), bw, bh, boxstyle="round,pad=0,rounding_size=0.025",
                                    fc=c, ec="none", transform=ax.transAxes))
        ax.text(x + bw / 2, y + bh / 2, text, ha="center", va="center", color="white",
                fontsize=9.5, transform=ax.transAxes)

    def arrow(p0, p1, label=None, dy=0.035, style="-|>", rad=0.0):
        ax.annotate("", xy=p1, xytext=p0, xycoords="axes fraction",
                    arrowprops=dict(arrowstyle=style, lw=1.6, color="#333",
                                    connectionstyle=f"arc3,rad={rad}"))
        if label:
            ax.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + dy, label, ha="center",
                    fontsize=8.5, color="#333", transform=ax.transAxes)

    xs = [0.02, 0.27, 0.52, 0.77]
    yt, yb = 0.62, 0.12
    ax.text(0.02, 0.92, "OFFLINE, built once", weight="bold", color=TEAL, transform=ax.transAxes)
    ax.text(0.02, 0.42, "ONLINE, real time", weight="bold", color=ORANGE, transform=ax.transAxes)
    box(xs[0], yt, "Reverse-engineered\n3D pump model", TEAL)
    box(xs[1], yt, "CFD in ANSYS Fluent\nMRF, k-epsilon,\ncavitation", TEAL)
    box(xs[2], yt, "Design points\nover RPM and\npressure", TEAL)
    box(xs[3], yt, "SVD static ROM\n54 modes", TEAL)
    box(xs[0], yb, "Regenerative pump\nLSWQB-12 on\nclosed-loop rig", NAVY)
    box(xs[1], yb, "Arduino Uno\nsensors + HW-039 driver", NAVY)
    box(xs[2], yb, "Twin Builder model\nROM fed with\nRPM, P_in, P_out", ORANGE)
    box(xs[3], yb, "Dashboard\nprobe pressures,\ncontours", ORANGE)
    for i in range(3):
        arrow((xs[i] + bw + 0.005, yt + bh / 2), (xs[i + 1] - 0.005, yt + bh / 2))
    arrow((xs[0] + bw + 0.005, yb + bh / 2 + 0.04), (xs[1] - 0.005, yb + bh / 2 + 0.04), "signals")
    arrow((xs[1] + bw + 0.005, yb + bh / 2 + 0.04), (xs[2] - 0.005, yb + bh / 2 + 0.04), "live data")
    arrow((xs[2] - 0.005, yb + bh / 2 - 0.05), (xs[1] + bw + 0.005, yb + bh / 2 - 0.05),
          "speed command", dy=-0.13)
    arrow((xs[2] + bw + 0.005, yb + bh / 2), (xs[3] - 0.005, yb + bh / 2))
    arrow((xs[3] + bw / 2, yt - 0.005), (xs[2] + bw / 2, yb + bh + 0.005), "deploy ROM",
          dy=0.0, rad=0.0)
    fig.tight_layout(); fig.savefig(FIG / "digital_twin_architecture.png", dpi=170); plt.close(fig)


if __name__ == "__main__":
    validation(); mesh(); rig(); twin_inputs(); architecture()
    print("figures written to", FIG)
