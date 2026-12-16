# What came from the Google Drive folder, and what was left out

The project folder in Google Drive holds everything the team produced, including large
ANSYS and SolidWorks working files. This repository keeps the files someone needs to
understand and check the work. The rest stays in Drive.

## Included

| In this repo | From Drive |
|---|---|
| `docs/report/poster.jpg` | Project poster |
| `cad/` | `volute-casing.STEP`, `full-pump-assembly-simplified-version.STEP`, `pump drawing.PDF` |
| `cfd/README.md`, `cfd/fluent_setup_screenshots/` | CFD setup notes (`fyp-cfd.docx`) and their Fluent screenshots, thesis sections 3.3 to 3.6 |
| `cfd/udf/turbine_motion.c` | `turbine_motion.m` (a Fluent UDF saved with a `.m` extension) |
| `rom/README.md` | Thesis section 3.7 and the ROM builder report screenshot |
| `data/` | Thesis Tables 3 and 4; rig readings (`New Text Document (2).txt`); twin input series `data.csv`, `data2.csv`, `data3.csv` |
| `firmware/` | Arduino sketches from the hardware notes and `New Text Document (3).txt` |
| `twin_builder/` | `PythonComp3.py`, `import logging.py`, `dtrg_log.txt`, Twin Runtime log |
| `connectivity/` | `client1.py`, `client.py`, `virtual_sensor.py`, `azure-functions.py`, `tcpipserver.py` (access keys removed) |
| `figures/thesis/`, `docs/images/results/` | Result images from the thesis, the CFD folder and the ROM viewer |
| `docs/media/*.gif` | The ANSYS result animations (`FFF 3 ... .wmv`, both `FLU 1.wmv` versions, `FLU 2.wmv`), converted to looping GIFs. The originals are under one second long, so they are slowed down. |

## Left out, and why

| Left out | Why |
|---|---|
| Exported twins `TwinModel_TwinBuilder2.twin` / `5.twin`, `rom3.fmu`, `*.tbrom.mod` | About 113 MB each; GitHub refuses files over 100 MB. They also need ANSYS Twin Runtime. |
| Workbench projects (`*.wbpj` and `_files` folders), Fluent case/data, `svcache` | Hundreds of MB, need an ANSYS licence. Described in `cfd/README.md` instead. |
| Twin Builder `.asol` projects, `PythonComp*.dll` | Need Twin Builder; the DLLs are compiled output. |
| SolidWorks `.SLDPRT/.SLDASM/.SLDDRW`, IGES and other STEP copies, `FFF.agdb` | Native or duplicate CAD; the STEP files and drawing cover the geometry. |
| Final thesis report (PDF and Word) | Held back for now: the thesis states that its intellectual property rests with NUST College of E&ME. Its numbers and figures are used throughout this repository. |
| `FYP-presentation.pptx` (15 MB) | Its content is covered by the thesis figures and this README. |
| `FLU 3.wmv`, and an exact copy of one `FLU 1.wmv` | Same scene as `FLU 2.wmv` / a duplicate. |
| ANSYS datasheets, REST API spec, `rv04_momoi` papers | Third-party documents, not the team's work. |
| `DesignPointLog.csv` files | Early exploratory Workbench runs; their numbers do not match the final model. |
| `*-rfile.out` monitors, `min.pdf`, `velocity_contours.png`, `pressure_contours.png` | From runs that diverged (inf/NaN) or files that do not open. |
| `New folder/data.csv` | Uniform random numbers used to test the data feed, not measurements. |
| `New Text Document (1).txt` | Three numbers with no label; their meaning is unclear. |
| `newcode.py`, `import socket.py`, `import random.py`, `tcpserver.py`, `function_app.py` | Near-duplicates of the connectivity scripts that are included. |
| Console and Fluent error logs, duplicate folders | Not needed to understand or reproduce the work. |
