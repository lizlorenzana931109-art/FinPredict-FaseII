# FinPredict | Actividad 8

**Monitorización proactiva, alertas inteligentes y gobernanza operativa de modelos de Machine Learning**

**FinComercial, S.A.** · Riesgo Hipotecario  
Gestión de Proyectos de Inteligencia Artificial · Noviembre de 2026

---

## 1. Descripción del proyecto

La Actividad 8 representa la evolución operativa de **FinPredict Fase II**, una solución de inteligencia artificial diseñada para estimar el riesgo de incumplimiento hipotecario.

A partir del modelo previamente desarrollado, se implementó un sistema de monitorización que permite evaluar su desempeño, detectar desviaciones en los datos, generar alertas inteligentes y ejecutar respuestas automatizadas ante incidentes.

La solución conserva el modelo original `FinPredict-FaseII-v1`, basado en regresión logística, y utiliza datos sintéticos con fines académicos.

**Objetivo:** demostrar la aplicación de prácticas de MLOps, observabilidad y gobernanza operativa para mejorar la confiabilidad y trazabilidad del servicio.

## 2. Arquitectura de monitorización

El sistema incorpora los siguientes componentes:

| Componente | Funcionalidad |
|---|---|
| MLflow | Seguimiento de métricas y experimentos |
| Monitorización | ROC-AUC, PR-AUC, Precision, Recall y latencia |
| Observabilidad | Logs y trazas estructuradas de ejecución |
| Data Drift | Detección mediante Population Stability Index (PSI) |
| Alertas inteligentes | Priorización por severidad y deduplicación |
| Error Budget | Evaluación del presupuesto de error operativo |
| Runbooks | Procedimientos estandarizados de respuesta |
| Automatización | Solicitudes de revisión y mitigación de fallas simuladas |

La implementación utiliza Python y MLflow en un entorno local de simulación, reutilizando los datos y el artefacto predictivo de Fase II.

## 3. Resultados de monitorización

La evaluación del modelo se realizó sobre **33,603 registros**.

| Indicador | Resultado | Estado |
|---|---:|---|
| ROC-AUC | 0.9248 | SLO cumplido |
| PR-AUC | 0.3469 | Monitorizado |
| Precision | 0.2547 | Monitorizado |
| Recall | 0.7564 | SLO cumplido |
| Latencia p95 por lote | 1.47 ms | SLO cumplido |
| PSI máximo | 0.4039 | CRITICAL |

Se detectó una desviación significativa en la variable `antiguedad_meses`, sin evidencia de incumplimiento de los objetivos predictivos definidos en la evaluación.

## 4. Gestión de incidentes

Se ejecutaron dos escenarios principales:

### INC-43026719 — Data Drift crítico

- **Indicador:** PSI = 0.4039.
- **Variable afectada:** `antiguedad_meses`.
- **Severidad:** CRITICAL.
- **Runbook:** `RB01_data_drift.md`.
- **Respuesta automatizada:** `MODEL_REVIEW_REQUESTED`.
- **Estado:** pendiente de revisión técnica.

La respuesta conserva la supervisión humana y evita un reentrenamiento automático no validado.

### INC-A7A39465 — Latencia elevada

- **Latencia inicial:** 4.32 ms.
- **Latencia durante la falla:** 605.16 ms.
- **Severidad:** CRITICAL.
- **Runbook:** `RB02_latency.md`.
- **Respuesta automatizada:** `SIMULATED_DELAY_DISABLED`.
- **Latencia recuperada:** 2.69 ms.
- **Resultado:** recuperación dentro del SLO.

También se simuló el consumo del presupuesto de error, generando el incidente `INC-2DCA0C6C` tras alcanzar un consumo del 150 % del presupuesto permitido.

## 5. Documentación y evidencias

**Informe técnico integral**

[Consultar informe técnico de Actividad 8](docs/FinPredict_Actividad8_LBL.pdf)

El informe incluye el diseño operativo, la descripción de indicadores, las seis evidencias de implementación, las simulaciones, los procedimientos de respuesta, los resultados y la declaración de uso de IA generativa.

**Evidencias individuales**

| Evidencia | Descripción |
|---|---|
| [01 — Métricas MLflow](evidence/01_mlflow_metricas.png) | Monitorización del modelo y cumplimiento de SLO |
| [02 — Data Drift](evidence/02_mlflow_data_drift.png) | Identificación de desviaciones mediante PSI |
| [03 — Deduplicación](evidence/03_alertas_deduplicacion.png) | Reducción del ruido operativo |
| [04 — Respuesta automatizada](evidence/04_respuesta_automatizada.png) | Solicitud de revisión técnica |
| [05 — Incidente de latencia](evidence/05_incidente_latencia.png) | Simulación, mitigación y recuperación |
| [06 — Error Budget](evidence/06_error_budget_alerta.png) | Presupuesto excedido y alerta crítica |

## 6. Archivos principales

| Archivo | Función |
|---|---|
| `monitoring/config.yaml` | Configuración de SLO, alertas y error budget |
| `monitoring/monitor.py` | Monitorización y registro en MLflow |
| `monitoring/drift.py` | Evaluación de PSI |
| `monitoring/alerts.py` | Generación y deduplicación de alertas |
| `monitoring/response.py` | Respuesta automatizada al data drift |
| `monitoring/incident_simulator.py` | Simulación de latencia elevada |
| `monitoring/error_budget.py` | Evaluación del presupuesto de error |
| `runbooks/RB01_data_drift.md` | Atención de data drift |
| `runbooks/RB02_latency.md` | Atención de latencia elevada |
| `runbooks/RB03_error_budget.md` | Atención de presupuesto excedido |

## 7. Reproducción de pruebas

Desde la raíz del repositorio `FinPredict-FaseII`, con el entorno Python y las dependencias instaladas, ejecutar:

```powershell
python Actividad-8/monitoring/monitor.py
python Actividad-8/monitoring/drift.py
python Actividad-8/monitoring/alerts.py
python Actividad-8/monitoring/response.py
python Actividad-8/monitoring/incident_simulator.py
python Actividad-8/monitoring/error_budget.py
```

Para consultar los experimentos registrados en la base SQLite local:

```powershell
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000 --workers 1
```

**Nota:** la interfaz de MLflow consulta los experimentos almacenados localmente. Las capturas y el informe permiten revisar los resultados documentados directamente desde GitHub, sin ejecutar el entorno.

Las simulaciones generan identificadores únicos y pueden producir valores de latencia distintos según el equipo.

## 8. Alcance y limitaciones

FinPredict Actividad 8 constituye un prototipo académico de monitorización y respuesta a incidentes.

Las pruebas se realizaron localmente utilizando datos sintéticos. La monitorización es ejecutada mediante scripts y no corresponde a un sistema continuo de observabilidad de infraestructura productiva.

La respuesta ante latencia consiste en revertir una demora artificial y no representa un rollback real de una versión del modelo desplegada.

El reentrenamiento requiere evaluación y autorización humana.

## 9. Uso de inteligencia artificial generativa

Se utilizó ChatGPT como herramienta de asistencia para la estructuración técnica, desarrollo y depuración de código Python, interpretación de métricas, exploración de estrategias MLOps y preparación de documentación.

Las pruebas y resultados fueron ejecutados y revisados durante el desarrollo del proyecto.

La declaración completa se encuentra en el informe técnico.

---

**FinPredict | FinComercial, S.A.**  
*Analítica inteligente para anticipar el riesgo hipotecario.*

**Responsable:** Lizbeth Bruno Lorenzana  
**Asignatura:** Gestión de Proyectos de Inteligencia Artificial  
**Fecha:** Noviembre de 2026
