"""Kod komponentu (symulacja)."""
from datetime import datetime, timezone
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


DEPENDENCIES = {"database": "ok", "payments-gateway": "ok",   # symulacja stanu zaleznosci
                "orders": "ok", "billing": "ok"}          # CCD-20: uslugi zespolu CCD2 (app-orders, app-billing)


def get_status(dependencies: dict = None) -> dict:
    """Operacja getStatus (api.json). Od 0.2: stan zaleznosci i flaga degraded (CCD-12) -
    app-web pokazuje na tej podstawie komunikat zamiast bledu. Od 0.3: checkedAt - kiedy sprawdzono zaleznosci (CCD-16)."""
    deps = dict(DEPENDENCIES if dependencies is None else dependencies)
    degraded = any(v != "ok" for v in deps.values())
    checked_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return {"component": "app-api", "version": version(), "status": "degraded" if degraded else "ok",
            "degraded": degraded, "dependencies": deps, "checkedAt": checked_at}


NOTIFY_CHANNELS = ("email", "sms")


def notify(channel: str, recipient: str, message: str) -> dict:
    """Operacja notify (api.json) - CCD-19. Wysylka powiadomienia (symulacja: kolejka).
    Konsumenci: app-web (ustawienia powiadomien), app-billing zespolu CCD2 (faktura e-mailem, CCD2-8)."""
    if channel not in NOTIFY_CHANNELS:
        raise ValueError(f"nieznany kanal {channel!r} (dostepne: {', '.join(NOTIFY_CHANNELS)})")
    if not recipient or not message:
        raise ValueError("wymagany odbiorca i tresc")
    import hashlib
    nid = "N-" + hashlib.sha1(f"{channel}|{recipient}|{message}".encode()).hexdigest()[:8]
    queued = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return {"id": nid, "channel": channel, "recipient": recipient, "status": "queued", "queuedAt": queued}


if __name__ == "__main__":
    print(get_status())
