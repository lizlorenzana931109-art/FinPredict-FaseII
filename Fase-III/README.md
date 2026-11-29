# FinPredict | Fase III
### Industrial Readiness — MLOps, gobernanza y valor estratégico

![Version](https://img.shields.io/badge/Version-v1.0.0-142D45)
![CI/CD](https://img.shields.io/badge/CI%2FCD-Validated-success)
![MLOps](https://img.shields.io/badge/MLOps-Implemented-008C95)
![Data](https://img.shields.io/badge/Data-Synthetic-blue)
![Deployment](https://img.shields.io/badge/Deployment-Simulated-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

> FinComercial, S.A. | Analítica inteligente para anticipar el riesgo hipotecario.

---

## 1. Resumen ejecutivo

FinPredict es una solución de inteligencia artificial orientada a la detección preventiva del riesgo de incumplimiento hipotecario en un horizonte de 90 días.

La Fase III consolida la evolución del proyecto desde un modelo predictivo experimental hacia una solución tecnológica reproducible, automatizada, auditable y gobernable.

Esta fase integra prácticas de ingeniería de software, MLOps, integración y despliegue continuo, monitoreo operativo, gestión de riesgos, gobierno responsable de IA y comunicación estratégica.

**Responsable:** Lizbeth Bruno Lorenzana  
**Rol:** AI Lead  
**Organización del caso:** FinComercial, S.A.  
**Asignatura:** Gestión de Proyectos de Inteligencia Artificial  
**Institución:** Universidad Tecmilenio  
**Fecha:** Noviembre de 2026  
**Versión de la solución:** v1.0.0  
**Clasificación:** Prototipo académico con orientación empresarial  

---

## 2. Entregables de Fase III

| Entregable | Documento |
|---|---|
| Pipeline automatizado MLOps/GitOps | [Documento explicativo](docs/FinPredict_Pipeline_MLOps_GitOps.pdf) |
| Operación, monitoreo y auditoría | [Manual técnico de operación](docs/FinPredict_Manual_Tecnico_Operacion.pdf) |
| Portfolio técnico-estratégico | [Portfolio PDF](portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pdf) |
| Presentación editable | [Portfolio PowerPoint](portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pptx) |
| Simulación de entrevista profesional | [Ver entrevista en video](https://drive.google.com/file/d/1KWFjmjxl2WY4x_o-ZsOzAv1NFXg8SaGs/view?usp=sharing) |

La entrevista profesional incorpora un comité evaluador virtual con voces sintéticas generadas mediante inteligencia artificial.

---

## 3. Arquitectura tecnológica

```mermaid
flowchart TD
    A[Repositorio GitHub] --> B[GitHub Actions]
    B --> C[Integración continua - CI]
    C --> D[Quality Gates]
    D --> E{Validaciones satisfactorias}
    E -->|No| F[Bloqueo y diagnóstico]
    F --> A
    E -->|Sí| G[Construcción Docker]
    G --> H[Despliegue automatizado]
    H --> I[FastAPI]
    H --> J[Streamlit]
    I --> K[Modelo FinPredict]
    J --> I
    I --> L[Smoke Tests]
    J --> L
    L --> M[Reportes y trazabilidad]
    M -.-> N[Publicación controlada del release]
```

La automatización implementada utiliza Git como fuente de versionado y GitHub Actions como mecanismo de integración y despliegue continuo.

El despliegue se realiza en un entorno efímero de validación. No corresponde a una infraestructura bancaria productiva ni a una implementación completa de reconciliación continua GitOps.

---

## 4. Stack tecnológico

| Dominio | Tecnología |
|---|---|
| Lenguaje | Python 3.13 |
| Procesamiento de datos | Pandas, NumPy, PyArrow |
| Machine Learning | Scikit-learn |
| Modelo | Regresión logística |
| Persistencia | Joblib |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | Streamlit |
| Contenerización | Docker, Docker Compose |
| Pruebas automatizadas | Pytest |
| Integración y despliegue continuo | GitHub Actions |
| Observabilidad experimental | MLflow |
| Versionado | Git, GitHub Releases |
| Integridad de artefactos | SHA-256 |
| Infraestructura cloud propuesta | AWS |
| Comunicación profesional asistida por IA | ChatGPT, ElevenLabs |

---

## 5. Integración continua y Quality Gates

El pipeline incorpora controles automatizados para verificar la calidad del código, los datasets, las entradas financieras, la consistencia del modelo y el funcionamiento de la API.

| Control | Resultado |
|---|---:|
| Registros de desarrollo | 303,234 |
| Registros de evaluación | 33,603 |
| Total de registros validados | 336,837 |
| Controles de calidad de datos | 14/14 |
| Validaciones de entradas | 15/15 |
| Escenarios extremos evaluados | 5/5 |
| Pruebas automatizadas de API | 5/5 |
| Registros de regresión histórica | 33,603 |
| Coincidencia de clasificaciones históricas | 100 % |
| Integridad SHA-256 | Verificada |
| Ejecución CI/CD | Satisfactoria |

### Evidencia de ejecución

![Pipeline CI/CD](evidence/03_pipeline_cicd_exitoso.png)

- [Workflow automatizado](../.github/workflows/finpredict-cicd.yml)
- [Historial de GitHub Actions](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions)
- [Ejecución de referencia](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions/runs/46184049144)

---

## 6. Despliegue continuo

Una vez superadas las validaciones de integración continua, el pipeline construye las imágenes Docker del backend y frontend, inicia los servicios y ejecuta pruebas funcionales.

Las verificaciones incluyen:

- Disponibilidad de FastAPI.
- Disponibilidad de Streamlit.
- Inferencia mediante HTTP.
- Consistencia del caso sintético de referencia.
- Generación de reportes técnicos.
- Limpieza del entorno de ejecución.

### Resultado de inferencia de referencia

| Indicador | Resultado |
|---|---|
| Probabilidad de incumplimiento | 5.4075 % |
| Clasificación | 0 |
| Nivel de riesgo | BAJO |
| Umbral operativo | 75 % |
| Versión del modelo | FinPredict-FaseII-v1 |

![Validación de inferencia](evidence/06_smoke_test_inferencia.png)

---

## 7. Versionado e integridad del modelo

| Componente | Versión |
|---|---|
| Solución integral | v1.0.0 |
| Modelo predictivo | FinPredict-FaseII-v1 |
| API | 1.0.0 |
| Imagen Docker backend | finpredict-api:v1 |
| Imagen Docker frontend | finpredict-frontend:v1 |
| Commit asociado al release | 2fa7059 |
| Ejecución de referencia | 46184049144 |

### Huella SHA-256 del modelo

```text
6402fab202a1c2537a09e0cb55375bb5c71a5292cf1e4a4d02424729ac05513a
```

La integridad del artefacto fue comprobada mediante la comparación de su huella digital local frente a la generada durante la ejecución del pipeline de integración continua.

El release y la ejecución de referencia corresponden a iteraciones distintas del repositorio. La trazabilidad específica se conserva mediante los identificadores de commit y ejecución.

- [Manifiesto del modelo](artifacts/ci/model_manifest.json)
- [Evidencia de integridad](evidence/07_integridad_trazabilidad_modelo.png)
- [Release oficial v1.0.0](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/releases/tag/v1.0.0)
- [Evidencia documental del release](evidence/08_release_v1.0.0.pdf)

---

## 8. Reportes automatizados

### Integración continua

- [Paquete de reportes CI](artifacts/finpredict-ci-reports.zip)
- [Calidad de datos](artifacts/ci/data_quality.log)
- [Validación de entradas](artifacts/ci/input_validation.log)
- [Consistencia del modelo](artifacts/ci/model_validation.log)
- [Escenarios extremos](artifacts/ci/extreme_cases.log)
- [Pruebas de API](artifacts/ci/api_tests.log)
- [Resultados Pytest XML](artifacts/ci/pytest_results.xml)
- [Manifiesto del modelo](artifacts/ci/model_manifest.json)

### Despliegue continuo

- [Paquete de reportes CD](artifacts/finpredict-cd-reports.zip)
- [Construcción Docker](artifacts/cd/docker_build.log)
- [Imágenes Docker](artifacts/cd/docker_images.log)
- [Estado de servicios](artifacts/cd/docker_services.log)
- [Logs de servicios](artifacts/cd/docker_services_logs.log)
- [Disponibilidad FastAPI](artifacts/cd/api_health.json)
- [Disponibilidad Streamlit](artifacts/cd/frontend_health.log)
- [Validación de inferencia](artifacts/cd/inference_test.json)

---

## 9. Monitoreo y operación

FinPredict incorpora mecanismos experimentales de observabilidad, evaluación predictiva, detección de data drift, alertamiento, gestión de incidentes y respuesta automatizada.

### Resultados predictivos

| Indicador | Resultado |
|---|---:|
| Registros evaluados | 33,603 |
| Lotes procesados | 132 |
| ROC-AUC | 0.9248 |
| PR-AUC | 0.3469 |
| Precision | 25.47 % |
| Recall | 75.64 % |
| Latencia p95 por lote | 1.47 ms |

### Resultados de monitoreo y resiliencia

| Indicador | Resultado |
|---|---|
| PSI máximo | 0.4039 |
| Variable con drift crítico | antiguedad_meses |
| Ventana de deduplicación | 15 minutos |
| Respuesta al drift | Revisión técnica solicitada |
| Latencia durante incidente simulado | 605.16 ms |
| Latencia posterior a recuperación | 2.69 ms |
| Consumo del Error Budget simulado | 150 % |

Los resultados corresponden a evaluaciones locales y simulaciones controladas con datos sintéticos.

La respuesta automatizada ante drift crítico solicita una revisión humana. No ejecuta un reentrenamiento automático del modelo.

- [Actividad 8 — Monitoreo y observabilidad](../Actividad-8/)
- [Manual técnico de operación](docs/FinPredict_Manual_Tecnico_Operacion.pdf)

---

## 10. Escalabilidad y optimización FinOps

Como estrategia de evolución se diseñó una arquitectura propuesta en AWS, separando la inferencia online del procesamiento offline, la evaluación del modelo y la gestión de datos.

| Indicador | Escenario A | Escenario B |
|---|---:|---:|
| Subtotal mensual estimado | USD 177.31 | USD 104.74 |
| Costo por 1,000 consultas | USD 5.91 | USD 3.49 |
| Reducción potencial | — | 40.93 % |

La reducción corresponde a una estimación académica del subtotal de infraestructura modelado.

No constituye ahorro realizado, costo total de propiedad ni validación de equivalencia de niveles de servicio.

- [Actividad 9 — Arquitectura y FinOps](../Actividad-9/)
- [Arquitectura AWS propuesta](../Actividad-9/arquitectura/arquitectura_propuesta.png)
- [Anexo técnico](../Actividad-9/anexos/FinPredict_Anexo_Tecnico.xlsx)

---

## 11. Gestión de incidencias y mejora continua

Durante la implementación del pipeline CI/CD se identificó una falla en la comprobación inicial de disponibilidad de FastAPI.

La incidencia fue analizada mediante los registros de ejecución y se ajustó la estrategia de reintentos del health check.

Las ejecuciones posteriores finalizaron satisfactoriamente.

| Iteración | Resultado |
|---|---|
| Primera ejecución | CI satisfactorio; CD fallido |
| Segunda ejecución | CI/CD satisfactorio |
| Tercera ejecución | CI/CD satisfactorio |

Este proceso demuestra la aplicación de un ciclo de mejora basado en evidencia, diagnóstico, corrección y revalidación.

![Historial de iteraciones](evidence/07b_historial_iteraciones_cicd.png)

---

## 12. Gobierno responsable de inteligencia artificial

El proyecto establece una separación entre las capacidades tecnológicas implementadas y las condiciones necesarias para una eventual operación empresarial.

Antes de autorizar un despliegue productivo se requiere:

- Validación del modelo con datos reales autorizados.
- Evaluación de equidad algorítmica y calibración.
- Controles de privacidad y seguridad.
- Pruebas de carga, disponibilidad y recuperación.
- Supervisión humana y responsabilidades institucionales.
- Aprobación técnica, operativa y regulatoria.
- Estrategias de reversión y actualización controlada.

FinPredict se plantea como una herramienta de apoyo a la priorización preventiva, no como un sistema autónomo de aprobación o rechazo crediticio.

---

## 13. Portfolio técnico-estratégico

El portfolio consolida las capacidades desarrolladas durante el ciclo de vida de FinPredict:

- Definición del problema empresarial.
- Estrategia de inteligencia artificial.
- Ingeniería de datos.
- Selección y evaluación de modelos.
- Ingeniería de soluciones de IA.
- Industrialización mediante MLOps.
- Monitoreo y resiliencia.
- Gobierno responsable.
- Escalabilidad y FinOps.
- Comunicación estratégica.

[Consultar portfolio técnico-estratégico](portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pdf)

---

## 14. Simulación de entrevista profesional

La entrevista presenta FinPredict ante un comité evaluador multidisciplinar, integrando una presentación ejecutiva y preguntas técnicas, estratégicas y de gestión de proyectos.

Los perfiles simulados incluyen:

- Moderador de la entrevista.
- Dirección de Negocio.
- Ciencia de Datos.
- Arquitectura y MLOps.
- Operación tecnológica.
- Riesgos y Gobierno de IA.
- Dirección de Tecnología.

Las intervenciones del comité fueron generadas mediante síntesis de voz con ElevenLabs, utilizando diferentes voces para representar las perspectivas de los integrantes y proporcionar continuidad narrativa mediante un moderador.

Las respuestas y la presentación fueron grabadas por la autora del proyecto.

### Ver entrevista

[![Entrevista profesional](https://img.shields.io/badge/Ver_entrevista-Google_Drive-4285F4?style=for-the-badge)](https://drive.google.com/file/d/1KWFjmjxl2WY4x_o-ZsOzAv1NFXg8SaGs/view?usp=sharing)

El video se aloja externamente debido a su tamaño.

Los audios originales del entrevistador se conservan en [entrevista/audio](entrevista/audio/).

---

## 15. Evidencias técnicas

| Evidencia | Archivo |
|---|---|
| Calidad de datos | [01](evidence/01_data_quality_gate.png) |
| Primera iteración del pipeline | [02a](evidence/02a_pipeline_primera_iteracion.png) |
| Diagnóstico del pipeline | [02b](evidence/02b_diagnostico_pipeline.png) |
| Incidencia FastAPI | [02c](evidence/02c_error_smoke_test_fastapi.png) |
| Ejecución CI/CD satisfactoria | [03](evidence/03_pipeline_cicd_exitoso.png) |
| Quality Gates | [04](evidence/04_ci_quality_gates.png) |
| Despliegue continuo | [05](evidence/05_cd_deployment_validation.png) |
| Smoke Test de inferencia | [06](evidence/06_smoke_test_inferencia.png) |
| Integridad del modelo | [07](evidence/07_integridad_trazabilidad_modelo.png) |
| Historial de iteraciones | [07b](evidence/07b_historial_iteraciones_cicd.png) |
| Release oficial | [08](evidence/08_release_v1.0.0.pdf) |

---

## 16. Estructura del entregable

```text
Fase-III/
├── artifacts/
│   ├── ci/
│   ├── cd/
│   ├── finpredict-ci-reports.zip
│   └── finpredict-cd-reports.zip
├── docs/
│   ├── FinPredict_Manual_Tecnico_Operacion.pdf
│   └── FinPredict_Pipeline_MLOps_GitOps.pdf
├── entrevista/
│   └── audio/
├── evidence/
├── portfolio/
│   ├── FinPredict_Portfolio_Tecnico_Estrategico.pdf
│   └── FinPredict_Portfolio_Tecnico_Estrategico.pptx
└── README.md
```

El MP4 de la entrevista y el PowerPoint con la grabación se conservan fuera del repositorio Git debido a su tamaño.

---

## 17. Correspondencia con la rúbrica

| Criterio | Peso | Evidencia principal |
|---|---:|---|
| Pipeline automatizado MLOps/GitOps | 25 % | GitHub Actions, reportes y documento explicativo |
| Monitoreo, auditoría y optimización | 25 % | Manual técnico de operación, Actividades 8 y 9 |
| Portfolio técnico-estratégico | 25 % | Portfolio PDF y PowerPoint |
| Simulación de entrevista profesional | 25 % | Video de presentación y entrevista |

---

## 18. Declaración de uso de IA generativa

Durante el desarrollo del proyecto se utilizó ChatGPT como herramienta de asistencia para la exploración de alternativas tecnológicas, estructuración y depuración de código, análisis de resultados, configuración del pipeline CI/CD, documentación técnica y elaboración del portfolio profesional.

ElevenLabs se utilizó para generar las voces sintéticas del comité evaluador de la entrevista profesional.

La autora participó en las decisiones metodológicas y técnicas, ejecutó las pruebas, revisó las evidencias, validó los resultados y realizó la grabación de la presentación y entrevista.

El uso de estas herramientas se declara con fines de transparencia académica y no sustituye la revisión crítica ni la responsabilidad de la autora.

---

## 19. Conclusión estratégica

FinPredict consolida un ciclo de vida integral de inteligencia artificial que conecta la estrategia de negocio con la ciencia de datos, la ingeniería, la automatización y el gobierno responsable.

Los resultados obtenidos respaldan la viabilidad técnica del prototipo en los entornos experimentales evaluados.

La solución establece una base reproducible y auditable para una futura evolución empresarial, condicionada al cumplimiento de los controles técnicos, operativos, éticos y regulatorios correspondientes.

---

<div align="center">

### FinPredict v1.0.0 — Industrial Readiness

*From predictive intelligence to operational value.*

**Lizbeth Bruno Lorenzana**

AI Lead | Proyecto académico de Inteligencia Artificial

Universidad Tecmilenio | 2026

</div>