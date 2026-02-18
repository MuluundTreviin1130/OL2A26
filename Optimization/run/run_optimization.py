# Optimization/run/run_optimization.py
"""
Haupt-Script zur Durchfuehrung einer Optimierung.
"""

from __future__ import annotations

import sys
from pathlib import Path


def _find_repo_root(start: Path) -> Path:
    for p in [start] + list(start.parents):
        if (p / "Optimization").exists() and (p / "Data").exists() and (p / "Technical_model").exists():
            return p
    raise RuntimeError(
        "[run_optimization] Repo-Root nicht gefunden. "
        "Erwartet Ordner: Optimization, Data, Technical_model"
    )


current = Path(__file__).resolve()
repo_root = _find_repo_root(current.parent)
datafile_umstellung_dir = repo_root
workspace_root = repo_root.parent

# Beide Pfade hinzufuegen:
# 1. Workspace-Root (fuer vollstaendige Imports)
workspace_root_str = str(workspace_root.resolve())
if workspace_root_str not in sys.path:
    sys.path.insert(0, workspace_root_str)

# 2. datafile_Umstellung (fuer relative Imports wie Optimization.framework...)
# WICHTIG: Dieser muss VOR allen Imports gesetzt sein, damit Data und Technical_model gefunden werden
if datafile_umstellung_dir and datafile_umstellung_dir.exists():
    datafile_umstellung_str = str(datafile_umstellung_dir.resolve())
    if datafile_umstellung_str not in sys.path:
        sys.path.insert(0, datafile_umstellung_str)
else:
    raise RuntimeError(
        f"[run_optimization] datafile_Umstellung Ordner nicht gefunden!\n"
        f"  Gesucht in: {repo_root}\n"
        f"  Aktuelles Verzeichnis: {Path.cwd()}\n"
        f"  Script-Pfad: {current}"
    )

from Optimization.framework.Settings.get_settings import get_settings
from Optimization.framework.Orchestrator.optimize import run

import time

if __name__ == "__main__":
    s = get_settings()       # EINZIGE Quelle der Wahrheit

    t0 = time.perf_counter()           # Startzeit
    result = run(s)
    t1 = time.perf_counter()           # Endzeit

    total_s = t1 - t0
    print("Run fertig. Ergebnisse:", result.get("run_dir"))
    print(f"[timing] total_run_s = {total_s:.2f} s")
