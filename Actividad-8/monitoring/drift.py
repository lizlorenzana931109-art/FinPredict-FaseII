
from pathlib import Path
import json
import logging
from datetime import datetime, timezone

import joblib
import mlflow
import numpy as np
import pandas as pd
import yaml

# Rutas
ROOT = Path(__file__).resolve().parents[2]
ACTIVITY_ROOT = ROOT / "Actividad-8"
MONITORING = ACTIVITY_ROOT / "monitoring"
OUTPUT = MONITORING / "outputs"

OUTPUT.mkdir(parents=True, exist_ok=True)

# Configuración
with open(MONITORING / "config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)

warning = config["monitoring"]["alerts"]["warning"]["psi"]
critical = config["monitoring"]["alerts"]["critical"]["psi"]

# Modelo y datos
artifact = joblib.load(ROOT / "model" / "finpredict_modelo.joblib")
columnas = artifact["columnas_predictoras"]

desarrollo = pd.read_parquet(
    ROOT / "data" / "finpredict_desarrollo_v2.parquet"
)
evaluacion = pd.read_parquet(
    ROOT / "data" / "finpredict_evaluacion_v2.parquet"
)

def calcular_psi(referencia, actual, bins=10):
    """Calcula PSI usando cuantiles de los datos de referencia."""
    ref = np.asarray(referencia, dtype=float)
    act = np.asarray(actual, dtype=float)

    ref = ref[np.isfinite(ref)]
    act = act[np.isfinite(act)]

    if len(ref) == 0 or len(act) == 0:
        raise ValueError("La variable no contiene datos válidos.")

    limites = np.unique(
        np.quantile(ref, np.linspace(0, 1, bins + 1))
    )

    if len(limites) < 2:
        return 0.0 if np.all(act == ref[0]) else float("inf")

    limites[0] = -np.inf
    limites[-1] = np.inf

    ref_hist = np.histogram(ref, bins=limites)[0]
    act_hist = np.histogram(act, bins=limites)[0]

    ref_pct = np.maximum(ref_hist / len(ref), 0.0001)
    act_pct = np.maximum(act_hist / len(act), 0.0001)

    return float(
        np.sum((act_pct - ref_pct) * np.log(act_pct / ref_pct))
    )

# Evaluación
resultados = []

for columna in columnas:
    psi = calcular_psi(desarrollo[columna], evaluacion[columna])

    if psi >= critical:
        estado = "CRITICAL"
    elif psi >= warning:
        estado = "WARNING"
    else:
        estado = "OK"

    resultados.append({
        "variable": columna,
        "psi": psi,
        "estado": estado,
    })

df_resultados = pd.DataFrame(resultados)
df_resultados = df_resultados.sort_values("psi", ascending=False)

# Guardar resultados
csv_path = OUTPUT / "drift_results.csv"
json_path = OUTPUT / "drift_summary.json"

df_resultados.to_csv(csv_path, index=False)

resumen = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "model_version": artifact["version"],
    "reference_records": len(desarrollo),
    "evaluation_records": len(evaluacion),
    "max_psi": float(df_resultados["psi"].max()),
    "critical_variables": int(
        (df_resultados["estado"] == "CRITICAL").sum()
    ),
    "warning_variables": int(
        (df_resultados["estado"] == "WARNING").sum()
    ),
}

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(resumen, f, indent=2, ensure_ascii=False)

# Registrar logs
logging.basicConfig(
    filename=OUTPUT / "monitor.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
)

logging.info(
    "Data drift evaluado | max_psi=%.4f | critical=%d | warning=%d",
    resumen["max_psi"],
    resumen["critical_variables"],
    resumen["warning_variables"],
)

# Registrar en MLflow
mlflow.set_tracking_uri(
    f"sqlite:///{(ROOT / 'mlflow.db').as_posix()}"
)
mlflow.set_experiment("FinPredict_Actividad8_Monitoring")

with mlflow.start_run(run_name="baseline_data_drift"):
    mlflow.log_param("model_version", artifact["version"])
    mlflow.log_param("drift_method", "PSI")
    mlflow.log_param("reference_dataset", "desarrollo_v2")
    mlflow.log_param("current_dataset", "evaluacion_v2")

    mlflow.log_metric("max_psi", resumen["max_psi"])
    mlflow.log_metric(
        "critical_variables", resumen["critical_variables"]
    )
    mlflow.log_metric(
        "warning_variables", resumen["warning_variables"]
    )

    mlflow.log_artifact(str(csv_path))
    mlflow.log_artifact(str(json_path))

# Resultados en terminal
print("\nFINPREDICT | DATA DRIFT")
print("=" * 55)
print(f"Referencia: {len(desarrollo):,} registros")
print(f"Evaluación: {len(evaluacion):,} registros")

for _, fila in df_resultados.iterrows():
    print(
        f"{fila['variable']:<35} "
        f"PSI={fila['psi']:.4f}  "
        f"{fila['estado']}"
    )

print("\nRESUMEN")
print(f"PSI máximo: {resumen['max_psi']:.4f}")
print(f"Variables WARNING: {resumen['warning_variables']:,}")
print(f"Variables CRITICAL: {resumen['critical_variables']:,}")
print("Resultados guardados correctamente.")
