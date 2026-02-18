from __future__ import annotations

import os
from pathlib import Path


# Optional override for external profile directory.
# Example (PowerShell): $env:V2H_PROFILE_DATA_DIR = "D:\\my\\profiles"
_PROFILE_ROOT_ENV = os.environ.get("V2H_PROFILE_DATA_DIR", "").strip()
_PROFILE_ROOT = Path(_PROFILE_ROOT_ENV) if _PROFILE_ROOT_ENV else None

# Legacy external folder used in older setups.
_LEGACY_ROOT = Path(r"C:\Users\Philipp Thunshirn\Desktop\PhD\Papers\Journals\SOO paper\Datenimport python")


def _candidate_paths(*parts: str) -> list[Path]:
    cands: list[Path] = []
    if _PROFILE_ROOT is not None:
        cands.append(_PROFILE_ROOT.joinpath(*parts))
    cands.append(_LEGACY_ROOT.joinpath(*parts))
    return cands


def _pick_existing_path(*parts: str) -> str:
    cands = _candidate_paths(*parts)
    for p in cands:
        if p.exists():
            return str(p)
    # Keep deterministic fallback (first candidate) so callers can still show a clear file-not-found.
    return str(cands[0])


# Legacy path variables (kept 1:1 names).
location_loadprofiles = {
    "Vienna": _pick_existing_path("loadprofiles.xlsx"),
    "VilaReal": _pick_existing_path("loadprofiles.xlsx"),
    "Kemi": _pick_existing_path("loadprofiles.xlsx"),
}

location_PVprofiles = {
    "Vienna": _pick_existing_path("Vienna", "PV_Erzeugung.csv"),
    "VilaReal": _pick_existing_path("VilaReal", "PV_Erzeugung.csv"),
    "Kemi": _pick_existing_path("Kemi", "PV_Erzeugung.csv"),
}

location_temp_profiles = {
    "Vienna": _pick_existing_path("Vienna", "Tempearturdaten_Felixgasse_22.csv"),
    "VilaReal": _pick_existing_path("VilaReal", "Temperaturdaten.csv"),
    "Kemi": _pick_existing_path("Kemi", "Temperaturdaten.csv"),
}

location_solarirradiation_profiles = {
    "Vienna": _pick_existing_path("Vienna", "Strahlungsdaten_Felixgasse22.csv"),
    "VilaReal": _pick_existing_path("VilaReal", "Strahlungsdaten.csv"),
    "Kemi": _pick_existing_path("Kemi", "Strahlungsdaten.csv"),
}

location_solargains_profiles = {
    "Vienna": _pick_existing_path("Vienna", "Solar_gains.csv"),
    "VilaReal": _pick_existing_path("VilaReal", "Solar_gains.csv"),
    "Kemi": _pick_existing_path("Kemi", "Solar_gains.csv"),
}

# Additional legacy path variables (kept in Data/data.py before; now centralized here)
location_usage_profiles = _pick_existing_path("usage_profiles.xlsx")
location_V2H_profiles = _pick_existing_path("V2H profiles.xlsx")
