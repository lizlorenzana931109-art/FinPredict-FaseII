
# RB01 — Respuesta a Data Drift

## FinPredict | Actividad 8

**Incidente:** INC-43026719  
**Severidad:** CRITICAL  
**Modelo:** FinPredict-FaseII-v1  
**Indicador:** PSI  
**Umbral crítico:** 0.20  
**Valor observado:** 0.4039  

## 1. Detección

El sistema identificó una desviación crítica en la
distribución de `antiguedad_meses`.

Se generó automáticamente una alerta CRITICAL
mediante `monitoring/alerts.py`.

## 2. Diagnóstico

Comparación entre desarrollo y evaluación:

| Indicador | Desarrollo | Evaluación |
|---|---:|---:|
| Promedio | 18.80 | 28.22 |
| Mediana | 16 | 28 |
| Percentil 25 | 8 | 14 |
| Percentil 75 | 27 | 42 |

La distribución de antigüedad presenta diferencias
significativas entre ambos conjuntos.

## 3. Evaluación del impacto

Se revisaron los indicadores predictivos:

| Métrica | Resultado | SLO | Estado |
|---|---:|---:|---|
| ROC-AUC | 0.9248 | >= 0.90 | OK |
| Recall | 0.7564 | >= 0.70 | OK |

No se detectó incumplimiento de los SLO predictivos
en la evaluación disponible.

## 4. Respuesta operativa

Acciones definidas:

1. Registrar la alerta crítica.
2. Identificar la variable afectada.
3. Verificar los indicadores predictivos.
4. Marcar el incidente para revisión técnica.
5. Mantener el modelo actual bajo monitorización.
6. Solicitar evaluación antes de cualquier reentrenamiento.

## 5. Automatización

La detección y clasificación del incidente se
realizan automáticamente mediante `alerts.py`.

La acción correctiva propuesta es generar una
solicitud de revisión técnica del modelo.

El reentrenamiento requiere validación previa.

## 6. Recuperación y cierre

El incidente permanecerá abierto hasta que:

- Se determine la causa de la desviación.
- Se valide la representatividad de los datos.
- Se compruebe la estabilidad predictiva.
- Se autorice el cierre del incidente.

## 7. Postmortem preliminar

**Hallazgo:** desviación crítica en antigüedad.

**Impacto observado:** sin degradación demostrada
en ROC-AUC y Recall.

**Causa raíz:** pendiente de confirmación.

**Mejora propuesta:** incorporar monitorización
periódica de PSI y evaluación del desempeño.
