"""Kod komponentu (symulacja)."""
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


def get_status() -> dict:
    """Operacja getStatus (api.json)."""
    return {"component": "app-api", "version": version(), "status": "ok"}


if __name__ == "__main__":
    print(get_status())
