# Digital Twin of a Regenerative Pump

<img src="docs/report/poster.jpg" width="800" />

This repository is

* The complete **digital twin** of a 12 V regenerative pump, built as a BS Mechanical Engineering
final-year project at NUST College of E&ME (2024).
A reverse-engineered CAD model feeds a **CFD model in ANSYS Fluent**, which is validated on a test rig,
compressed into a **54-mode reduced-order model**, and driven live by the pump's measured **speed,
inlet pressure and outlet pressure** in **ANSYS Twin Builder**.
* A record of every step, with the data, scripts, firmware and figures needed to follow or reproduce it.
One CFD operating point took about **50 minutes**; the twin answers in **under 1 second**.

## Flow inside the pump

<table>
<tr>
<td align="center" width="50%"><img src="docs/media/cfd_streamlines_impeller.gif" width="100%"><br><sub>Velocity streamlines through the impeller and volute (0 to 9.7 m/s)</sub></td>
<td align="center" width="50%"><img src="docs/media/cfd_velocity_streamlines_casing.gif" width="100%"><br><sub>Velocity streamlines around the casing</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/media/cfd_static_pressure_casing.gif" width="100%"><br><sub>Static pressure on the casing walls</sub></td>
<td align="center"><img src="docs/media/cfd_streamlines_inlet.gif" width="100%"><br><sub>Velocity streamlines, earlier run</sub></td>
</tr>
</table>

<table>
<tr>
<td align="center" width="33%"><img src="docs/images/results/cfd_static_pressure_casing_a.jpg" width="100%"><br><sub>Static pressure contour, casing</sub></td>
<td align="center" width="33%"><img src="docs/images/results/cfd_pathlines.png" width="100%"><br><sub>Pathlines coloured by static pressure</sub></td>
<td align="center" width="33%"><img src="docs/images/results/cfd_static_pressure_casing_b.jpg" width="100%"><br><sub>Static pressure contour, second view</sub></td>
</tr>
</table>

## How the twin works

<img src="figures/digital_twin_architecture.png" width="800" />

<table>
<tr>
<td align="center" width="25%"><img src="figures/thesis/pump_3d_model.png" width="100%"><br><sub><b>1. CAD</b><br>reverse-engineered pump</sub></td>
<td align="center" width="25%"><img src="figures/thesis/cfd_velocity_streamlines.png" width="100%"><br><sub><b>2. CFD</b><br>Fluent, MRF, k-ε, cavitation</sub></td>
<td align="center" width="25%"><img src="figures/thesis/rom_static_pressure.png" width="100%"><br><sub><b>3. ROM</b><br>SVD, 54 modes</sub></td>
<td align="center" width="25%"><img src="figures/thesis/twin_builder_dashboard.png" width="100%"><br><sub><b>4. Live twin</b><br>Twin Builder dashboard</sub></td>
</tr>
</table>

## Validation and results

<img src="figures/cfd_validation.png" width="800" />

The CFD mass flow matches the rig's flow sensor at seven speeds from 1,120 to 2,300 rpm:
**mean error 3.1 %**, max 5.3 %, R² = 0.98.

<table>
<tr>
<td align="center" width="50%"><img src="figures/rig_operating_points.png" width="100%"><br><sub>Rig readings at 4 to 12 V: speed, flow and outlet pressure, with the outlet-pressure polynomial used in Fluent</sub></td>
<td align="center" width="50%"><img src="figures/twin_inputs.png" width="100%"><br><sub>400 s of measured speed and pressure fed to the twin</sub></td>
</tr>
<tr>
<td align="center"><img src="figures/thesis/rom_vs_cfd_difference.png" width="100%"><br><sub>CFD (reference) vs ROM static pressure, and their difference</sub></td>
<td align="center"><img src="figures/mesh_convergence.png" width="100%"><br><sub>Mesh independence: 0.43 % change between 204 k and 1.08 M cells</sub></td>
</tr>
</table>

<table>
<tr>
<td align="center" width="25%"><img src="docs/images/results/probe_points.png" width="100%"><br><sub>Probe points on the casing</sub></td>
<td align="center" width="25%"><img src="docs/images/results/probe_point_0.png" width="100%"><br><sub>Point 0</sub></td>
<td align="center" width="25%"><img src="docs/images/results/probe_point_1.png" width="100%"><br><sub>Point 1</sub></td>
<td align="center" width="25%"><img src="docs/images/results/probe_point_2.png" width="100%"><br><sub>Point 2</sub></td>
</tr>
</table>
<sub>Pressure at three points on the casing, computed by the twin from the live inputs.</sub>

| Result | Value |
|---|---|
| CFD vs experiment, mass flow (7 speeds) | mean 3.1 %, max 5.3 %, R² = 0.98 |
| Mesh independence, 204 k → 1.08 M cells | 0.43 % change in flow |
| Rig range, 4 V → 12 V | 910 → 2,300 rpm, 0.08 → 0.23 kg/s |
| ROM | 54 SVD modes; RMS error 2.0 × 10⁻³ % (reduction), 2.7 × 10⁻³ % (leave-one-out) |
| Time per operating point | about 50 min (CFD) → under 1 s (ROM) |

## The physical twin

<table>
<tr>
<td align="center" width="50%"><img src="figures/thesis/hardware_setup.png" width="100%"><br><sub>Pump on the rig with the inlet and outlet pressure sensors and the IR speed sensor</sub></td>
<td align="center" width="50%"><img src="figures/thesis/validation_rig.png" width="100%"><br><sub>Validation setup: flow-rate sensor at the pump outlet, logged on a laptop</sub></td>
</tr>
</table>

**LSWQB-12** 12 V DC regenerative pump: 180 W, 15 A, max head 15 m, max suction 5 m,
max flow 1.5 m³/h. Speed is set by PWM through the motor driver; two HK1100C sensors read
inlet and outlet pressure, an IR sensor reads speed from a marked fan blade, and a YF-S201
flow sensor is used for validation.

## Code Structure

* The README in each folder explains that step in full, with its sources.
* `analysis/validation_analysis.py` recomputes every number above from `data/` and redraws `figures/`.

<pre style="white-space: pre-wrap;"><code>regenerative-pump-digital-twin/

├── cad/            STEP geometry of the casing and full pump, assembly drawing

├── cfd/            Fluent setup and boundary conditions, setup screenshots, UDF

├── rom/            SVD reduced-order model and its error checks

├── twin_builder/   Twin Builder model, Python component template, pytwin check, logs

├── connectivity/   Azure IoT Hub → Twin Builder Data Connector prototype

├── hardware/       test-rig build, components and speed control

├── firmware/       Arduino sketches: IR speed sensor, flow sensor + PWM control

├── data/           validation, mesh study, rig readings, 400 s twin inputs

├── analysis/       validation_analysis.py

├── figures/        generated plots; figures/thesis/ holds figures from the report

└── docs/
    ├── media/      CFD animations (GIF)
    ├── images/     CFD, ROM and probe-point results
    ├── report/     BE thesis report (PDF) and project poster
    └── project_files.md   what came from Google Drive and what was left out</code></pre>

## Walkthrough

* [CAD from reverse engineering](cad/README.md)  
    **Focus:** SolidWorks model of the casing, impeller, motor body and fan; impeller blades in BladeGen
* [CFD model in ANSYS Fluent](cfd/README.md)  
    **Focus:** MRF rotation, k-ε turbulence, Zwart-Gerber-Belamri cavitation, mesh independence, validation
* [Reduced-order model](rom/README.md)  
    **Focus:** SVD snapshot compression, 54 modes, leave-one-out cross-validation, probe points
* [Twin Builder model and deployment](twin_builder/README.md)  
    **Focus:** Python data components, ROM block, dashboard, Twin Runtime and Twin Deployer export
* [Test rig hardware](hardware/README.md) and [Arduino firmware](firmware/README.md)  
    **Focus:** Closed-loop rig, sensors, PWM speed control
* [Cloud connectivity prototype](connectivity/README.md)  
    **Focus:** Azure IoT Hub, Azure Function, Twin Builder Data Connector socket
* [Data](data/README.md)  
    **Focus:** Where every number comes from

## Run the analysis

```bash
python -m pip install -r requirements.txt
python analysis/validation_analysis.py
```

The Arduino sketches open in the Arduino IDE. The Twin Builder and Azure scripts need ANSYS
Twin Builder 23.1 or an Azure IoT Hub; see the README in each folder.

## Not included

The exported twin, ROM and FMU files are about 113 MB each, over GitHub's 100 MB file limit,
and the Workbench, Fluent, Twin Builder and SolidWorks project files need commercial licences.
They stay in the team's Google Drive; [docs/project_files.md](docs/project_files.md) lists each
one and why.

## Notes and limitations

* The thesis text names the SIMPLE scheme, while the saved Fluent setup uses the coupled solver;
the project slides quote 2.65 % error, which is the error at 2,300 rpm, not the mean.
* The ROM is linear (SVD), so it is reliable only inside the sampled range of speed and pressure.
* Validation compares one global quantity, mass flow; the probe-point pressures were not checked
against a sensor at the same point.
* The ROM viewer shows much higher peak pressure and velocity than the CFD contours; this was not
resolved in the project (see [rom/README.md](rom/README.md)).
* The cloud link was tested with placeholder data, not with the rig.

## Team

Muhammad Abdullah Amin Mufti, Muhammad Haseem Khan, **Junaid Ahmed**, Sarim Farqaleet Khan.  
Supervisor: Brig. Dr. Imran Akhtar, NUST College of Electrical and Mechanical Engineering.

The full BE thesis is in [docs/report/Digital_Twin_Final_Thesis_Report.pdf](docs/report/Digital_Twin_Final_Thesis_Report.pdf).

The code is released under the MIT licence. The thesis, poster, CAD, figures and animations are the
team's work; the thesis states that its intellectual property rests with NUST College of E&ME.
