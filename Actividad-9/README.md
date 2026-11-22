# FinPredict | Actividad 9

**Arquitectura AWS, optimización FinOps y gobernanza responsable de IA**  
**Organización simulada:** FinComercial, S.A. · **Responsable:** Lizbeth Bruno Lorenzana  
**Asignatura:** Gestión de Proyectos de Inteligencia Artificial · **Noviembre de 2026**

> **Alcance:** propuesta académica de rediseño sobre datos sintéticos. No representa un despliegue productivo de AWS ni una certificación de cumplimiento.

## Resumen ejecutivo

FinPredict estima la probabilidad de incumplimiento hipotecario a 90 días mediante un modelo de regresión logística. Esta actividad propone su evolución desde el entorno experimental de la [Actividad 8](../Actividad-8/) a una arquitectura AWS que separa: (1) **inferencia online bajo demanda**, con respuesta inmediata a consultas autorizadas, y (2) **actualización mensual de datos**, evaluación de drift y reentrenamiento condicionado a validación y aprobación.

El rediseño estudia escalabilidad vertical y horizontal, consumo de nube, objetivos de nivel de servicio, gestión de sesgos, privacidad, explicabilidad y aprobación humana.

## Entregables

| Entregable | Contenido |
|---|---|
| [Reporte técnico (PDF)](docs/FinPredict_Actividad9_LBL.pdf) | Diagnóstico, arquitectura AWS, FinOps, auditoría y plan responsable. |
| [Anexo técnico (Excel)](anexos/FinPredict_Anexo_Tecnico.xlsx) | Supuestos, costos, desempeño y SLA, fairness, escenarios, fuentes, auditoría y plan. |
| [Arquitectura actual (PNG)](arquitectura/arquitectura_actual.png) | Flujo lógico experimental documentado en la Actividad 8. |
| [Arquitectura propuesta AWS (PNG)](arquitectura/arquitectura_propuesta.png) | Inferencia online y ciclo de datos/modelo offline. |

**Fuentes editables de diagramas:** [actual](arquitectura/arquitectura_actual.mmd) · [propuesta](arquitectura/arquitectura_propuesta.mmd).

## Decisiones principales

| Dimensión | Decisión de diseño |
|---|---|
| Región | AWS México (Central), `mx-central-1`, como preferencia arquitectónica, no como obligación legal general. |
| Inferencia online | API Gateway → integración privada/ALB → ECS Fargate → variables vigentes en DynamoDB. |
| Datos y ciclo de modelo | Histórico inicial de cinco años; incrementales mensuales mediante Athena sobre datos accesibles en S3; almacenamiento Parquet, transformación y evaluación antes del eventual reentrenamiento. |
| Escalabilidad | Right-sizing vertical y escalado horizontal de tareas según demanda, sujeto a pruebas. |
| Gobierno | Monitoreo, versionamiento, revisión humana, evaluación de fairness y controles de privacidad y auditoría. |

## Evidencia y límites

- **Mediciones experimentales previas (Actividad 8):** 33,603 registros en 132 lotes; ROC-AUC 0.9248; PR-AUC 0.3469; recall 0.7564; latencia p95 local por lote ≈ 1.5 ms; PSI crítico 0.4039 en `antiguedad_meses`.
- **Supuestos del caso:** 50,000 contratos, 30,000 consultas online al mes y capacidad ECS/Fargate definida para comparar alternativas; no son métricas reales de producción.
- **FinOps preliminar:** subtotal mensual modelado de USD 177.31 (configuración fija) frente a USD 104.74 (configuración optimizada), con ahorro estimado de ~40.9% **solo sobre los componentes incluidos**. No equivale a costo total ni a ahorro validado en AWS.
- **Fairness:** no hay evidencia demográfica suficiente para calcular disparidades observadas. El anexo incluye controles, métricas y condiciones para ejecutar la auditoría antes de autorizar producción; no se afirma ausencia de sesgos.
- **SLA:** disponibilidad y latencia extremo a extremo son objetivos propuestos, pendientes de pruebas de carga y resiliencia. La latencia local por lote no es latencia HTTP de producción.

## Correspondencia con la rúbrica

| Criterio | Evidencia principal |
|---|---|
| 1. Escalabilidad (25%) | Reporte §2–3; diagramas actual y propuesto; hoja `03_Desempeno_SLA`. |
| 2. Optimización FinOps (25%) | Reporte §4; hojas `01_Supuestos`, `02_Costos_AWS`, `05_Escenarios`, `06_Fuentes`. |
| 3. Gobernanza, ética y cumplimiento (25%) | Reporte §5; hojas `04_Fairness`, `07_Auditoria_IA`. |
| 4. Plan de escalamiento responsable (25%) | Reporte §6; hoja `08_Plan_Responsable`. |

## Referencias

Las fuentes y los supuestos de tarifas se detallan en la hoja `06_Fuentes` del anexo. Referencias principales: [AWS Pricing Calculator](https://calculator.aws/), [AWS Fargate Pricing](https://aws.amazon.com/fargate/pricing/), [Amazon Athena Pricing](https://aws.amazon.com/athena/pricing/), [ISO/IEC 42001](https://www.iso.org/standard/42001) y [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework).

## Declaración de uso de IA generativa

Se utilizó ChatGPT como apoyo para estructurar el análisis arquitectónico, comparar alternativas AWS, organizar hipótesis de costos, formular controles de gobernanza y preparar documentación. 
