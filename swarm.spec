# -*- mode: python ; coding: utf-8 -*-
import os
import sys
from PyInstaller.utils.hooks import collect_submodules, collect_dynamic_libs

# -----------------------------
# 1. Paths and virtual environment
# -----------------------------
project_root = os.path.abspath('.')  # folder containing swarm_tasks
venv_path = sys.prefix
site_packages = os.path.join(venv_path, "Lib", "site-packages")

# -----------------------------
# 2. Collect hidden imports
# -----------------------------
# All internal swarm_tasks modules
hidden_imports = collect_submodules("swarm_tasks")

# External packages used in your code
external_packages = [
    "dronekit",
    "pymavlink",
    "geopy",
    "simplekml",
    "numpy",
    "matplotlib",
    "lxml",
]

for pkg in external_packages:
    hidden_imports += collect_submodules(pkg)

# -----------------------------
# 3. Include all pymavlink dialects as data
# -----------------------------
pymavlink_dialects = os.path.join(site_packages, "pymavlink", "dialects")
datas = [
    (pymavlink_dialects, "pymavlink/dialects"),
    (os.path.join(project_root, "swarm_tasks", "Examples"), "swarm_tasks/Examples"),
    (os.path.join(project_root, "swarm_tasks", "envs", "worlds"), "swarm_tasks/envs/worlds"),
    (os.path.join(os.path.expanduser("~"), "Documents", "swarm_env"), "swarm_env"),
]

# -----------------------------
# 4. Collect dynamic libs for numpy/scipy
# -----------------------------
numpy_binaries = collect_dynamic_libs("numpy")
scipy_binaries = collect_dynamic_libs("scipy")

# -----------------------------
# 5. Analysis
# -----------------------------
a = Analysis(
    ['swarm_tasks/Examples/basic_tasks/copter_swarm_modified.py'],  # main script
    pathex=[project_root, site_packages],
    binaries=numpy_binaries + scipy_binaries,
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
)

# -----------------------------
# 6. PYZ and EXE
# -----------------------------
pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='copter_swarm',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
)

# -----------------------------
# 7. COLLECT
# -----------------------------
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='copter_swarm',
)
