
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json
import uuid

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "monitoring" / "config.yaml"
OUTPUT_PATH = ROOT / "monitoring" / "outputs"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

with open(CONFIG_PATH, encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)

ALERTAS_PATH = OUTPUT_PATH / "alerts.json"
COOLDOWN = CONFIG["monitoring"]["noise_reduction"]["cooldown_minutes"]


def cargar_alertas():
    if ALERTAS_PATH.exists():
        with open(ALERTAS_PATH, encoding="utf-8") as f:
            return json.load(f)
    return []


def evaluar_alerta(indicador, valor, warning, critical):
    """Clasifica indicadores donde un valor alto representa riesgo."""
    if valor >= critical:
        return "CRITICAL"
    if valor >= warning:
        return "WARNING"
    return "OK"


def registrar_alerta(indicador, valor, severidad, runbook):
    """Registra incidentes y evita alertas duplicadas durante el cooldown."""

    if severidad == "OK":
        return None

    ahora = datetime.now(timezone.utc)
    alertas = cargar_alertas()

    # Deduplicación por indicador y severidad
    for alerta in reversed(alertas):
        if (
            alerta["indicador"] == indicador
            and alerta["severidad"] == severidad
        ):
            ultima = datetime.fromisoformat(alerta["timestamp"])

            if ahora - ultima < timedelta(minutes=COOLDOWN):
                print(
                    f"Alerta duplicada suprimida: {indicador}"
                )
                return None

            break

    nueva_alerta = {
        "incident_id": f"INC-{uuid.uuid4().hex[:8].upper()}",
        "timestamp": ahora.isoformat(),
        "indicador": indicador,
        "valor": float(valor),
        "severidad": severidad,
        "runbook": runbook,
        "estado": "OPEN",
    }

    alertas.append(nueva_alerta)

    with open(ALERTAS_PATH, "w", encoding="utf-8") as f:
        json.dump(alertas, f, indent=2, ensure_ascii=False)

    print(
        f"[{severidad}] {nueva_alerta['incident_id']} | "
        f"{indicador}={valor:.4f}"
    )

    return nueva_alerta


if __name__ == "__main__":

    # Lectura del resultado real de data drift
    resumen_path = OUTPUT_PATH / "drift_summary.json"

    with open(resumen_path, encoding="utf-8") as f:
        resumen = json.load(f)

    psi = resumen["max_psi"]

    warning = CONFIG["monitoring"]["alerts"]["warning"]["psi"]
    critical = CONFIG["monitoring"]["alerts"]["critical"]["psi"]

    severidad = evaluar_alerta(
        "max_psi", psi, warning, critical
    )

    print("\nFINPREDICT | ALERTAS INTELIGENTES")
    print("=" * 45)

    alerta = registrar_alerta(
        indicador="max_psi",
        valor=psi,
        severidad=severidad,
        runbook="RB01_data_drift.md",
    )

    if alerta:
        print(f"Runbook asignado: {alerta['runbook']}")
        print("Respuesta requerida: revisar data drift.")
    elif severidad == "OK":
        print("Sin incidentes. Indicador dentro del SLO.")
