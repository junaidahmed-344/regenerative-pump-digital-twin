# CFD model (ANSYS Fluent)

Everything below is taken from the thesis (sections 3.3 to 3.6), the team's CFD notes and
the Fluent setup screenshots in [`fluent_setup_screenshots/`](fluent_setup_screenshots).
Where these sources disagree, both versions are given.

## Geometry and domains

- The pump (LSWQB-12) was taken apart and measured; the volute casing, peripheral impeller,
  motor body and cooling fan were modelled in **SolidWorks** (see [`cad/`](../cad)). The
  impeller blades were defined in **ANSYS BladeGen**.
- The CFD model keeps only the **volute casing and impeller**.
- **SpaceClaim** was used to build two fluid domains: a static fluid domain (inside of the
  casing, inlet to outlet) and a rotating ("deforming") domain around the impeller.

## Mesh independence

| Cells | Predicted mass flow [kg/s] |
|---|---|
| 5 k | 0.1885 |
| 204 k | 0.232 |
| 1.081 M | 0.233 |

The change between the two finest meshes is 0.43 % (the thesis gives 0.42 %), so the solution
was taken as mesh-independent. Data: [`data/mesh_convergence.csv`](../data/mesh_convergence.csv).
The early mesh trials in the notes were 5 mm elements (9,621 cells, head 8.8984 m) and 1 mm
elements (82,884 cells).

## Flow regime

At 0.23 kg/s the thesis computes Re ≈ 9,750 at the inlet (area 7.07 × 10⁻⁴ m², 0.325 m/s) and
Re ≈ 6,525 at the outlet (mean diameter 0.045 m, 0.145 m/s). Both are above 4,000, so the
flow is treated as turbulent.

## Solver setup

| Setting | Value |
|---|---|
| Solver | pressure-based, steady, gravity on |
| Rotation | multiple reference frame (frame motion on the rotating domain), speed set from RPM |
| Turbulence | standard k-ε (C_μ 0.09, C1 1.44, C2 1.92), standard wall functions |
| Multiphase | mixture model, 2 phases (water, vapour), no slip velocity, implicit volume fraction, dispersed interface |
| Cavitation | Zwart-Gerber-Belamri: vaporisation pressure 3574 Pa, bubble diameter 2 × 10⁻⁶ m, nucleation site volume fraction 5 × 10⁻⁴, evaporation coefficient 50, condensation coefficient 0.01 |
| Pressure-velocity coupling | **Coupled** with pseudo-transient (screenshots and notes); the thesis text says SIMPLE |
| Discretisation | Green-Gauss node based gradients, PRESTO! pressure, first-order upwind for momentum, volume fraction, k and ε |
| Pseudo-transient relaxation | pressure 0.5, momentum 0.5, density 1, body forces 1, vaporisation mass 1, volume fraction 0.5, k 0.5, ε 0.75 |
| High-order term relaxation | on (0.25 for all variables in the notes) |
| Multigrid | AMG, ILU smoother, F-cycle |
| Initialisation | hybrid; reference zone = rotating domain |
| Convergence | residuals below 1 × 10⁻⁵ |

## Boundary conditions

- **Inlet:** pressure inlet, direction normal to boundary, 5 % turbulence intensity, hydraulic
  diameter 0.03 m, vapour fraction 0. The notes say 0 Pa gauge; the saved inlet screenshot
  shows a gauge total pressure of 117,302.06 Pa for one case.
- **Outlet:** pressure outlet, vapour fraction 0, with the pressure set from the pump speed by a
  polynomial fitted to the rig measurements (notes):

  p_out = −1.9741×10⁻⁸·n⁴ + 9.3266×10⁻⁵·n³ − 0.11107·n² + 62.6795·n + 62.6795  [Pa, n in rpm]

  [`analysis/validation_analysis.py`](../analysis/validation_analysis.py) plots this against
  the measured outlet pressure (`figures/rig_operating_points.png`).
- **Input:** pump speed (RPM). **Output:** mass flow rate, plus pressure, velocity, head,
  NPSH and cavitation contours.

Section 3.6 of the thesis also says flow rate was given at the inlet and outlet; the setup
notes, the slides and section 3.4 describe pressure boundaries with RPM as input, and that is
what this page follows.

## Validation

The CFD mass flow was compared with the test rig at seven speeds (thesis Table 4,
[`data/cfd_validation.csv`](../data/cfd_validation.csv)). Mean absolute error is 3.1 %,
largest 5.3 % at 1,120 rpm, R² = 0.98. The project slides quote 2.65 %, which is the error at
2,300 rpm.

<p align="center"><img src="../figures/cfd_validation.png" width="85%"></p>

## Results

<p align="center">
<img src="../docs/images/results/cfd_static_pressure_casing_a.jpg" width="40%">
<img src="../docs/images/results/cfd_pathlines.png" width="40%">
</p>

Static pressure on the casing rises from the inlet towards the outer periphery and outlet, up
to about 10,000 Pa in the thesis figure; velocities run from 0 to about 9.7 m/s.

## UDF

[`udf/turbine_motion.c`](udf/turbine_motion.c) is an early `DEFINE_CG_MOTION` UDF that spins
the impeller at 50 rad/s about x. It is from an earlier moving-mesh attempt; the final model
uses MRF and does not need it.

## Not included

The Fluent case and data files and the Workbench projects (`.wbpj` and their folders) stay in
Google Drive. They need an ANSYS licence and are several hundred MB.
