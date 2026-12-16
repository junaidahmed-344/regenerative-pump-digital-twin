# Data

All values are copied from the project's files in Google Drive; nothing here is generated.

| File | Columns | Source |
|---|---|---|
| `cfd_validation.csv` | rpm, measured and CFD mass flow [kg/s] | Thesis Table 4 (seven speeds) |
| `mesh_convergence.csv` | cell count, predicted mass flow [kg/s] | Thesis Table 3 |
| `rig_operating_points.csv` | supply voltage [V], mass flow [kg/s], rpm, outlet pressure [Pa] | Test-rig readings at eight PWM set-points (team notes) |
| `twin_inputs/rpm.csv` | time [s], pump speed [rpm] | Input series fed to the twin (thesis Fig. 26) |
| `twin_inputs/inlet_pressure.csv` | time [s], inlet pressure [Pa] | Input series fed to the twin (thesis Fig. 27) |
| `twin_inputs/outlet_pressure.csv` | time [s], outlet pressure [Pa] | Input series fed to the twin (thesis Fig. 27) |

The three `twin_inputs` series run from 0 to 400 s at 1 s steps and start from zero at t = 0.
Over the run the speed averages about 2,165 rpm, the inlet pressure about 59.6 kPa and the
outlet pressure about 164 kPa (`python analysis/validation_analysis.py` prints these).
In the Drive folder they are `data3.csv`, `data2.csv` and `data.csv`, with no header; headers
were added here.

The rig table and the validation table share seven speeds; the rig table adds 910 rpm at 4 V
and the outlet pressure, which was used to fit the outlet boundary condition in Fluent
(see [`cfd/README.md`](../cfd/README.md)).
