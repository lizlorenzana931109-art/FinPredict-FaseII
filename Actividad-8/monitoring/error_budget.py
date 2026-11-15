
from pathlib import Path
import json
from datetime import datetime, timezone

import yaml
from alerts import registrar_alerta

ROOT = Path(__file__).resolve().parents[1]
MONITORING = ROOT / "monitoring"
OUTPUT = MONITORING / "outputs"

OUTPUT.mkdir(parents=True, exist_ok=True)

with open(MONITORING / "config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)

budget_config = config["monitoring"]["error_budget"]

# Ventana simulada de operaciones, no tráfico productivo
total_operaciones = budget_config["window_requests"]
tasa_maxima_error = budget_config["max_error_rate"]

# Escenario controlado: 15 operaciones fallidas
errores_simulados = 15

errores_permitidos = total_operaciones * tasa_maxima_error
tasa_error = errores_simulados / total_operaciones
budget_consumido = (
    errores_simulados / errores_permitidos
    if errores_permitidos > 0 else 0
)

budget_excedido = errores_simulados > errores_permitidos

resultado = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "scenario": "SIMULATED_ERROR_BUDGET",
    "total_operations": total_operaciones,
    "failed_operations": errores_simulados,
    "allowed_failures": errores_permitidos,
    "observed_error_rate": tasa_error,
    "max_error_rate": tasa_maxima_error,
    "budget_consumed_pct": budget_consumido * 100,
    "budget_exceeded": budget_excedido,
    "severity": "CRITICAL" if budget_excedido else "OK",
}

with open(
    OUTPUT / "error_budget.json",
    "w",
    encoding="utf-8",
) as f:
    json.dump(resultado, f, indent=2, ensure_ascii=False)

print("\nFINPREDICT | ERROR BUDGET")
print("=" * 50)
print("Escenario: SIMULACION")
print(f"Operaciones evaluadas: {total_operaciones:,}")
print(f"Errores permitidos: {errores_permitidos:,.0f}")
print(f"Errores simulados: {errores_simulados:,}")
print(f"Tasa de error observada: {tasa_error:.2%}")
print(f"Presupuesto consumido: {budget_consumido:.2%}")
print(
    "Estado:",
    "CRITICAL - PRESUPUESTO EXCEDIDO"
    if budget_excedido else "OK"
)


# Alerta vinculada al presupuesto de error
if budget_excedido:
    alerta = registrar_alerta(
        indicador="error_budget_consumed_pct",
        valor=resultado["budget_consumed_pct"],
        severidad="CRITICAL",
        runbook="RB03_error_budget.md",
    )

    if alerta:
        print(
            f"Incidente generado: {alerta['incident_id']}"
        )
    else:
        print("Alerta previamente registrada.")
