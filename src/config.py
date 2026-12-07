"""Konfiguracja app-api - CCD-21: lista monitorowanych zaleznosci z status.yaml (PyYAML)."""
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / "status.yaml"


def parse_dependencies(data: dict) -> list:
    deps = (data or {}).get("dependencies") or []
    if not all(isinstance(d, str) and d for d in deps):
        raise ValueError("dependencies: oczekiwana lista nazw")
    return list(dict.fromkeys(deps))


def load_dependencies(path: Path = CONFIG) -> list:
    import yaml   # import leniwy: testy jednostkowe bez instalacji requirements.txt
    return parse_dependencies(yaml.safe_load(path.read_text(encoding="utf-8")))
