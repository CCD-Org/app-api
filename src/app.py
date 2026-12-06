"""Kod komponentu (symulacja)."""
from datetime import datetime, timezone
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


DEPENDENCIES = {"database": "ok", "payments-gateway": "ok"}   # symulacja stanu zaleznosci


def get_status(dependencies: dict = None) -> dict:
    """Operacja getStatus (api.json). Od 0.2: stan zaleznosci i flaga degraded (CCD-12) -
    app-web pokazuje na tej podstawie komunikat zamiast bledu. Od 0.3: checkedAt - kiedy sprawdzono zaleznosci (CCD-16)."""
    deps = dict(DEPENDENCIES if dependencies is None else dependencies)
    degraded = any(v != "ok" for v in deps.values())
    checked_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return {"component": "app-api", "version": version(), "status": "degraded" if degraded else "ok",
            "degraded": degraded, "dependencies": deps, "checkedAt": checked_at}


if __name__ == "__main__":
    print(get_status())
