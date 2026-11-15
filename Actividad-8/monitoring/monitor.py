
from pathlib import Path
from datetime import datetime, timezone
import json
import logging
import time
import uuid

import joblib
import mlflow
import numpy as np
import pandas as pd
import yaml

from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    precision_score,
    recall_score,
)

# Rutas del proyecto
ROOT = Path(__file__).resolve().parents[2]
ACTIVITY_ROOT = ROOT / "Actividad-8"

CONFIG_PATH = ACTIVITY_ROOT / "monitoring" / "config.yaml"
MODEL_PATH = ROOT / "model" / "finpredict_modelo.joblib"
DATA_PATH = ROOT / "data" / "finpredict_evaluacion_v2.parquet"
OUTPUT_PATH = ACTIVITY_ROOT / "monitoring" / "outputs"

# Configuración
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

logging.basicConfig(
    filename=OUTPUT_PATH / "monitor.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
)

# Modelo y datos
artifact = joblib.load(MODEL_PATH)
modelo = artifact["modelo"]
threshold = artifact["threshold"]
columnas = artifact["columnas_predictoras"]
target = artifact["variable_objetivo"]
version = artifact["version"]

df = pd.read_parquet(DATA_PATH)
X = df[columnas]
y = df[target]

execution_id = str(uuid.uuid4())
inicio = time.perf_counter()

logging.info(
    "Inicio monitorizacion | execution_id=%s | modelo=%s",
    execution_id,
    version,
)

# Inferencia y latencia por lote
batch_size = 256
probabilidades = []
latencias_ms = []

for inicio_lote in range(0, len(X), batch_size):
    lote = X.iloc[inicio_lote:inicio_lote + batch_size]

    t0 = time.perf_counter()
    prob = modelo.predict_proba(lote)[:, 1]
    duracion_ms = (time.perf_counter() - t0) * 1000

    probabilidades.extend(prob)
    latencias_ms.append(duracion_ms)

probabilidades = np.asarray(probabilidades)
predicciones = (probabilidades >= threshold).astype(int)

duracion_total_ms = (time.perf_counter() - inicio) * 1000

metricas = {
    "roc_auc": float(roc_auc_score(y, probabilidades)),
    "pr_auc": float(average_precision_score(y, probabilidades)),
    "precision": float(precision_score(y, predicciones, zero_division=0)),
    "recall": float(recall_score(y, predicciones, zero_division=0)),
    "latency_p95_ms": float(np.percentile(latencias_ms, 95)),
    "total_records": int(len(df)),
    "total_batches": int(len(latencias_ms)),
    "execution_duration_ms": float(duracion_total_ms),
}

# Evaluación de SLO
slo = config["monitoring"]["slo"]

estado_slo = {
    "roc_auc": metricas["roc_auc"] >= slo["roc_auc_min"],
    "recall": metricas["recall"] >= slo["recall_min"],
    "latency_p95": (
        metricas["latency_p95_ms"]
        <= slo["latency_p95_ms_max"]
    ),
}

# Registro en MLflow
# Base de datos SQLite para los experimentos de MLflow
MLFLOW_DB = ROOT / "mlflow.db"

mlflow.set_tracking_uri(f"sqlite:///{MLFLOW_DB.as_posix()}")
mlflow.set_experiment("FinPredict_Actividad8_Monitoring")

with mlflow.start_run(run_name="baseline_monitoring"):
    mlflow.log_param("model_version", version)
    mlflow.log_param("threshold", threshold)
    mlflow.log_param("batch_size", batch_size)
    mlflow.log_param("execution_id", execution_id)

    mlflow.log_metrics(metricas)

    for indicador, cumple in estado_slo.items():
        mlflow.log_metric(f"slo_{indicador}_ok", int(cumple))

    mlflow.log_artifact(str(CONFIG_PATH))

# Traza de ejecución
traza = {
    "execution_id": execution_id,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "model_version": version,
    "records": len(df),
    "batches": len(latencias_ms),
    "duration_ms": duracion_total_ms,
    "latency_p95_ms": metricas["latency_p95_ms"],
    "status": "SUCCESS",
}

with open(
    OUTPUT_PATH / "execution_trace.json",
    "w",
    encoding="utf-8",
) as f:
    json.dump(traza, f, indent=2, ensure_ascii=False)

logging.info(
    "Fin monitorizacion | execution_id=%s | duracion_ms=%.2f",
    execution_id,
    duracion_total_ms,
)

# Resultados
print("\nFINPREDICT | ACTIVIDAD 8")
print("=" * 45)
print(f"Modelo: {version}")
print(f"Registros evaluados: {len(df):,}")
print(f"Lotes procesados: {len(latencias_ms):,}")

print("\nMETRICAS")
for nombre, valor in metricas.items():
    if nombre in {"total_records", "total_batches"}:
        print(f"{nombre}: {valor:,.0f}")
    else:
        print(f"{nombre}: {valor:,.4f}")

print("\nCUMPLIMIENTO SLO")
for indicador, cumple in estado_slo.items():
    print(f"{indicador}: {'OK' if cumple else 'INCUMPLIDO'}")

print("\nMonitorizacion finalizada.")
print(f"Logs y trazas: {OUTPUT_PATH}")
