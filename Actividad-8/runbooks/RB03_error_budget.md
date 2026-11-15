
# RB03 — Presupuesto de error excedido

## FinPredict | Actividad 8

**Indicador:** Error budget consumido  
**Objetivo:** Máximo 1 % de errores  
**Escenario:** Simulación de 1,000 operaciones

## 1. Detección

El sistema calcula la tasa de errores y el
porcentaje consumido del presupuesto de error.

Cuando el consumo supera el 100 %, se genera
una alerta CRITICAL.

## 2. Diagnóstico

Revisar el volumen de operaciones fallidas,
los registros de ejecución y las posibles causas.

## 3. Respuesta

1. Registrar el incidente.
2. Priorizar su revisión.
3. Identificar la causa de los errores.
4. Escalar al responsable técnico.
5. Evaluar medidas correctivas.

## 4. Recuperación

Validar que las nuevas operaciones cumplan
el objetivo de confiabilidad.

## 5. Cierre

El incidente podrá cerrarse cuando se confirme
la recuperación y se documente la causa.

## 6. Gobernanza

No realizar despliegues ni modificaciones
críticas sin evaluación y autorización previa.
