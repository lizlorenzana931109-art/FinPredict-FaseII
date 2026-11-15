
from pathlib import Path
from datetime import datetime, timezone
import json
import time
import uuid

import joblib
import numpy as np
import pandas as pd
import yaml

from alerts import evaluar_alerta, registrar_alerta

# Rutas del proyecto
ROOT = Path(__file__).resolve().parents[2]
ACTIVITY_ROOT = ROOT / "Actividad-8"
MONITORING = ACTIVITY_ROOT / "monitoring"
OUTPUT = MONITORING / "outputs"

OUTPUT.mkdir(parents=True, exist_ok=True)

# Cargar configuración
with open(MONITORING / "config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)

warning = config["monitoring"]["alerts"]["warning"]["latency_p95_ms"]
critical = config["monitoring"]["alerts"]["critical"]["latency_p95_ms"]

# Cargar modelo original
artifact = joblib.load(ROOT / "model" / "finpredict_modelo.joblib")
modelo = artifact["modelo"]
columnas = artifact["columnas_predictoras"]

# Muestra para simulación
df = pd.read_parquet(
    ROOT / "data" / "finpredict_evaluacion_v2.parquet"
)
X = df[columnas].head(256)

simulation_id = str(uuid.uuid4())

def medir_inferencia(delay_seconds=0):
    inicio = time.perf_counter()

    modelo.predict_proba(X)

    # Inyección controlada de latencia
    if delay_seconds:
        time.sleep(delay_seconds)

    return (time.perf_counter() - inicio) * 1000


print("\nFINPREDICT | SIMULACION DE INCIDENTE")
print("=" * 55)
print(f"Modelo: {artifact['version']}")
print(f"Simulation ID: {simulation_id}")

# 1. Estado inicial
baseline = [
    medir_inferencia()
    for _ in range(10)
]
latencia_inicial = float(np.percentile(baseline, 95))

print(f"\nLatencia inicial p95: {latencia_inicial:,.2f} ms")

# 2. Inyección de falla
fallas = [
    medir_inferencia(delay_seconds=0.60)
    for _ in range(10)
]
latencia_falla = float(np.percentile(fallas, 95))

severidad = evaluar_alerta(
    "latency_p95_ms",
    latencia_falla,
    warning,
    critical,
)

print(f"Latencia con falla p95: {latencia_falla:,.2f} ms")
print(f"Severidad detectada: {severidad}")

# 3. Generación de alerta
alerta = registrar_alerta(
    indicador="latency_p95_ms",
    valor=latencia_falla,
    severidad=severidad,
    runbook="RB02_latency.md",
)

# 4. Respuesta automática: revertir falla inyectada
# No modifica el modelo ni ejecuta rollback de versiones.
respuesta = "NOT_REQUIRED"
latencia_recuperada = None

if severidad == "CRITICAL":
    respuesta = "SIMULATED_DELAY_DISABLED"

    recuperacion = [
        medir_inferencia(delay_seconds=0)
        for _ in range(10)
    ]
    latencia_recuperada = float(
        np.percentile(recuperacion, 95)
    )

    print(f"Acción automática: {respuesta}")
    print(
        f"Latencia recuperada p95: "
        f"{latencia_recuperada:,.2f} ms"
    )

# 5. Registrar resultados
resultado = {
    "simulation_id": simulation_id,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "model_version": artifact["version"],
    "incident_id": alerta["incident_id"] if alerta else None,
    "incident_type": "LATENCY_SPIKE",
    "latency_baseline_p95_ms": latencia_inicial,
    "latency_failure_p95_ms": latencia_falla,
    "latency_recovered_p95_ms": latencia_recuperada,
    "severity": severidad,
    "runbook": "RB02_latency.md",
    "automated_response": respuesta,
    "recovered_within_slo": (
        latencia_recuperada is not None
        and latencia_recuperada <= critical
    ),
}

with open(
    OUTPUT / "latency_incident.json",
    "w",
    encoding="utf-8",
) as f:
    json.dump(resultado, f, indent=2, ensure_ascii=False)

print("\nRESULTADO FINAL")
print("=" * 55)
print(
    "Recuperación dentro del SLO:",
    "SI" if resultado["recovered_within_slo"] else "NO"
)
print("Registro: monitoring/outputs/latency_incident.json")
