# Twin Builder model

The live model was assembled in **ANSYS Twin Builder 2023 R1 (23.1)**. The ANSYS project files
and exported runtimes are not in this repository (see [docs/project_files.md](../docs/project_files.md));
this folder holds the scripts and logs that were in the Drive folder.

## How the model is wired

<p align="center"><img src="../figures/thesis/twin_builder_dashboard.png" width="70%"></p>

1. Three **Python components** (DataRPM, DataPressureInlet, DataPressureOutlet on the project
   poster) read the measured time series of pump speed, inlet pressure and outlet pressure
   from CSV files. The series used in the thesis are in [`data/twin_inputs/`](../data/twin_inputs).
2. Their outputs drive the **static ROM** (SVD, 54 modes) built from the Fluent design points.
3. The ROM returns the pressure field. Three probe points on the volute casing (points 0, 1
   and 2) are plotted against time, and the **dashboard** shows the inputs, the probe
   pressure and the contour on the casing.
4. The model was packaged as a **Twin Runtime** and exported with **Twin Deployer**
   (`.twin`, also FMU and DTDL for Azure Digital Twins).

## Files

| File | What it is |
|---|---|
| `python_component_template.py` | Twin Builder's Python component template (`PreProcess`, `Step`, `PostProcess`). The data components were built from this template. |
| `check_twin_runtime.py` | Loads an exported `.twin` with PyAnsys `pytwin` and prints its version and variables. |
| `logs/twin_deployer_export.log` | Twin Deployer export of `TwinModel_TwinBuilder2` to `.twin`, ending "Export Successful". |
| `logs/twin_runtime.log` | Twin Runtime 23.1 start-up log. It ends with an empty `[ERROR]` line at t = 0 s. |

The filled-in Python components themselves (`PythonComp*.dll` and their source) were compiled
inside the Twin Builder project and their source was not in the Drive folder.
