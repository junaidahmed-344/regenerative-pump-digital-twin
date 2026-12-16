# Reduced-order model (ROM)

One Fluent solution took about **50 minutes** per design point. The ROM gives the same fields
in **under 1 second** (thesis, section 3.7), which is what makes a live twin possible.

## How it was built

1. A set of Fluent **design points** was solved across the operating range, with pump speed
   and pressure as inputs (ANSYS Workbench parameter set).
2. The solution snapshots were compressed with **singular value decomposition (SVD)** in the
   Workbench / Twin Builder **Static ROM** builder. SVD splits the snapshot matrix into
   orthogonal spatial modes ranked by singular value; keeping the leading modes keeps the
   dominant flow patterns.
3. The ROM keeps **54 modes**.
4. Accuracy was checked two ways, both from the ROM builder report:

| Check | RMS error |
|---|---|
| Reduction error (ROM vs the snapshots it was built from) | 2.0 × 10⁻³ % |
| Leave-one-out cross-validation (each design point left out in turn) | 2.7 × 10⁻³ % |

<p align="center">
<img src="../figures/thesis/rom_mode_error.png" width="35%">
<img src="../figures/thesis/rom_vs_cfd_difference.png" width="60%">
</p>
<p align="center"><em>Left: ROM error against number of modes. Right: static pressure from CFD (reference),
the ROM, and their difference.</em></p>

The team's notes also describe the L² relative error used to compare ROM and full-order
solutions: E = ‖u_FOM − u_ROM‖₂ / ‖u_FOM‖₂.

## Results in the ROM viewer

<p align="center">
<img src="../figures/thesis/rom_static_pressure.png" width="40%">
<img src="../docs/images/results/rom_viewer_pressure_3d.png" width="40%">
</p>

The thesis (section 4.2) reports a maximum static pressure of about 6.83 × 10⁵ Pa and a
maximum velocity of about 59.87 m/s in the ROM results. These are much higher than the CFD
contours in section 4.1 (up to about 10,000 Pa and 9.7 m/s); the thesis does not explain the
difference, so treat the ROM magnitudes with care.

## In the live twin

The ROM sits inside the Twin Builder model (see [`twin_builder/`](../twin_builder)). Fed with
the 400 s series of speed and pressure in [`data/twin_inputs/`](../data/twin_inputs), it gives
the pressure at three probe points on the casing:

<p align="center"><img src="../docs/images/results/probe_points.png" width="30%"></p>

| Probe | Pressure after start-up (thesis 4.2.3) |
|---|---|
| Point 0 | about 300,000 |
| Point 1 | about 500,000 |
| Point 2 | about 350,000 |

The thesis gives these without units; the plots are in [`docs/images/results/`](../docs/images/results).

## Not included

The ROM files (`.tbrom.mod`, about 114 MB each), the ROM FMU (113 MB) and the exported
`.twin` runtimes (113 MB) are not in this repository; GitHub refuses files over 100 MB.
