
from pathlib import Path
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "monitoring" / "outputs"
RUNBOOKS = ROOT / "runbooks"

ALERTS_PATH = OUTPUT / "alerts.json"
ACTIONS_PATH = OUTPUT / "automated_responses.json"

def cargar_json(ruta, default):
    if not ruta.exists():
        return default

    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def ejecutar_respuesta(alerta, acciones):
    incidente = alerta["incident_id"]

    # Evitar acciones duplicadas
    if any(
        accion["incident_id"] == incidente
        for accion in acciones
    ):
        print(f"Respuesta ya registrada: {incidente}")
        return None

    runbook = RUNBOOKS / alerta["runbook"]

    if not runbook.exists():
        raise FileNotFoundError(
            f"No existe el runbook: {runbook}"
        )

    respuesta = {
        "incident_id": incidente,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "severity": alerta["severidad"],
        "indicator": alerta["indicador"],
        "detected_value": alerta["valor"],
        "runbook": alerta["runbook"],
        "action": "MODEL_REVIEW_REQUESTED",
        "retraining_required": False,
        "human_approval_required": True,
        "status": "PENDING_REVIEW",
        "execution_status": "SUCCESS",
    }

    acciones.append(respuesta)

    with open(ACTIONS_PATH, "w", encoding="utf-8") as f:
        json.dump(
            acciones,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(
        f"[AUTO-RESPONSE] {incidente} | "
        f"MODEL_REVIEW_REQUESTED"
    )

    return respuesta


if __name__ == "__main__":
    alertas = cargar_json(ALERTS_PATH, [])
    acciones = cargar_json(ACTIONS_PATH, [])

    print("\nFINPREDICT | RESPUESTA AUTOMATIZADA")
    print("=" * 50)

    procesadas = 0

    for alerta in alertas:
        if (
            alerta["estado"] == "OPEN"
            and alerta["severidad"] == "CRITICAL"
            and alerta["indicador"] == "max_psi"
        ):
            resultado = ejecutar_respuesta(alerta, acciones)

            if resultado:
                procesadas += 1

    print(f"\nNuevas respuestas ejecutadas: {procesadas:,}")
    print(f"Registro: {ACTIONS_PATH}")
