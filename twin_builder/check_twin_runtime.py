"""Check that an exported Twin Runtime (.twin) loads, and print its version and variables.

Usage:
    python twin_builder/check_twin_runtime.py path/to/TwinModel_TwinBuilder2.twin

Needs PyAnsys Twin (`pip install pytwin`). The project's twin was exported with
Twin Builder / Twin Deployer 23.1 and is about 113 MB, so it is not in this repository.
"""
import os
import sys

from pytwin import TwinRuntime


def get_twin_version(file_path):
    """Return (True, version) if the file is a valid TWIN model, else (False, reason)."""
    if not os.path.exists(file_path):
        return False, "File does not exist"
    try:
        return True, TwinRuntime(file_path).get_version()
    except Exception as e:  # noqa: BLE001
        return False, str(e)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    twin_file = sys.argv[1]
    valid, version = get_twin_version(twin_file)
    if valid:
        print(f"The TWIN model is valid. Twin Builder version: {version}")
        TwinRuntime(twin_file).print_model_info(max_var_to_print=10)
    else:
        print(f"'{twin_file}' is not a valid TWIN model: {version}")
