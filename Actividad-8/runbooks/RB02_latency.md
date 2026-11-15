
# RB02 — Respuesta a latencia elevada

## FinPredict | Actividad 8

**Incidente:** LATENCY_SPIKE  
**Modelo:** FinPredict-FaseII-v1  
**SLO:** latencia p95 <= 500 ms  
**Severidad:** CRITICAL cuando p95 >= 500 ms  

## 1. Detección
Monitorizar la latencia p95 de inferencia por lote.

## 2. Diagnóstico
Comparar la latencia inicial con la latencia
obtenida después de inyectar una demora artificial.

## 3. Respuesta automatizada
Desactivar la demora simulada y ejecutar
nuevamente la inferencia sin modificar el modelo.

## 4. Recuperación
Calcular nuevamente la latencia p95 y verificar
que cumple el objetivo de 500 ms.

## 5. Registro y cierre
Documentar el incidente, las métricas anteriores
y posteriores y el resultado de recuperación.

## 6. Postmortem
Causa conocida: demora artificial introducida
en un entorno controlado.

Mejora propuesta: incorporar pruebas periódicas
de latencia para detectar degradaciones operativas.
