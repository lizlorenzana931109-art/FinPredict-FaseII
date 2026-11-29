<div align="center">

# FinPredict

### Predictive Intelligence for Mortgage Risk Management

**From predictive intelligence to operational value.**

![Release](https://img.shields.io/badge/Release-v1.0.0-142D45?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge)
![MLOps](https://img.shields.io/badge/MLOps-Implemented-008C95?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-success?style=for-the-badge)

[![FinPredict CI/CD](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions/workflows/finpredict-cicd.yml/badge.svg)](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions/workflows/finpredict-cicd.yml)

**FinComercial, S.A. | Analítica inteligente para anticipar el riesgo hipotecario**

[Portfolio profesional](Fase-III/portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pdf) ·
[Entrevista profesional](https://drive.google.com/file/d/1KWFjmjxl2WY4x_o-ZsOzAv1NFXg8SaGs/view?usp=sharing) ·
[Release v1.0.0](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/releases/tag/v1.0.0)

</div>

---

## 1. Executive Summary | Resumen ejecutivo

FinPredict es una solución de inteligencia artificial orientada a la detección preventiva del riesgo de incumplimiento hipotecario en un horizonte de 90 días.

El proyecto aborda el ciclo de vida integral de una solución de IA, conectando la estrategia empresarial con la ingeniería de datos, el aprendizaje automático, la arquitectura tecnológica, la automatización MLOps y el gobierno responsable.

Su propósito es facilitar la transición de una gestión reactiva del riesgo crediticio hacia una estrategia preventiva basada en datos, permitiendo priorizar contratos con señales de deterioro y apoyar la toma de decisiones operativas.

FinPredict constituye un prototipo académico con orientación empresarial, desarrollado y validado utilizando datos sintéticos.

| Información | Detalle |
|---|---|
| Proyecto | FinPredict |
| Organización del caso | FinComercial, S.A. |
| Responsable | Lizbeth Bruno Lorenzana |
| Rol dentro del proyecto | AI Lead |
| Institución | Universidad Tecmilenio |
| Programa | Maestría en Inteligencia Artificial |
| Asignatura | Gestión de Proyectos de Inteligencia Artificial |
| Versión | v1.0.0 — Industrial Readiness |
| Fecha de cierre | Noviembre de 2026 |
| Clasificación | Prototipo académico con orientación empresarial |

---

## 2. Business Challenge | Desafío empresarial

La gestión del riesgo hipotecario requiere identificar oportunamente señales de deterioro financiero y comportamiento de pago.

Una estrategia exclusivamente reactiva limita la capacidad de anticipación y puede generar una asignación ineficiente de recursos operativos.

FinPredict propone incorporar inteligencia predictiva para:

- Identificar señales tempranas de incumplimiento.
- Priorizar contratos que requieren seguimiento preventivo.
- Apoyar la asignación eficiente de recursos.
- Facilitar decisiones sustentadas en información.
- Establecer mecanismos de monitoreo y mejora continua.

La solución no pretende sustituir las decisiones humanas ni automatizar el rechazo o aprobación de créditos.

---

## 3. Project Lifecycle | Ciclo de vida del proyecto

```mermaid
flowchart LR
    A[Estrategia empresarial] --> B[Ingeniería de datos]
    B --> C[Experimentación]
    C --> D[Selección del modelo]
    D --> E[Ingeniería de IA]
    E --> F[MLOps y CI/CD]
    F --> G[Monitoreo]
    G --> H[Gobierno y auditoría]
    H --> I[Escalabilidad y FinOps]
    I -. Mejora continua .-> A

    style A fill:#142D45,color:#FFFFFF
    style D fill:#008C95,color:#FFFFFF
    style F fill:#008C95,color:#FFFFFF
    style H fill:#142D45,color:#FFFFFF
    style I fill:#142D45,color:#FFFFFF
```

| Etapa | Capacidades desarrolladas |
|---|---|
| Estrategia | Definición del problema y propuesta de valor |
| Data Science | Experimentación, evaluación y selección del modelo |
| AI Engineering | API REST, interfaz de usuario y contenerización |
| Observabilidad | Métricas predictivas, drift, alertas y runbooks |
| Arquitectura | Diseño de infraestructura cloud y escalabilidad |
| FinOps | Evaluación de escenarios de capacidad y costos |
| MLOps | Integración continua, pruebas y despliegue automatizado |
| Gobierno | Trazabilidad, auditoría y supervisión humana |
| Comunicación | Portfolio técnico-estratégico y entrevista profesional |

---

## 4. Project Results | Resultados principales

### 4.1 Ingeniería de datos

| Indicador | Resultado |
|---|---:|
| Registros de desarrollo | 303,234 |
| Registros de evaluación | 33,603 |
| Total de registros validados | 336,837 |
| Variables predictoras | 15 |
| Controles automatizados de calidad | 14/14 |
| Horizonte predictivo | 90 días |

### 4.2 Desempeño predictivo

Resultados experimentales registrados durante la evaluación operativa del modelo.

| Indicador | Resultado |
|---|---:|
| Modelo seleccionado | Regresión logística |
| ROC-AUC | 0.9248 |
| PR-AUC | 0.3469 |
| Recall | 75.64 % |
| Precision | 25.47 % |
| Umbral operativo | 0.75 |
| Latencia p95 por lote | 1.47 ms |

La selección del modelo considera desempeño predictivo, interpretabilidad, eficiencia computacional y facilidad de mantenimiento.

Los resultados corresponden a datos sintéticos y no constituyen evidencia de desempeño sobre una cartera bancaria real.

### 4.3 Validación e industrialización

| Indicador | Resultado |
|---|---:|
| Controles de calidad de datos | 14/14 |
| Validaciones de entradas | 15/15 |
| Escenarios extremos evaluados | 5/5 |
| Pruebas automatizadas de API | 5/5 |
| Registros de regresión histórica | 33,603 |
| Coincidencia de clasificaciones históricas | 100 % |
| Integridad SHA-256 | Verificada |
| Pipeline CI/CD | Validado |

La coincidencia histórica demuestra reproducibilidad del artefacto predictivo frente a los resultados de referencia, no una exactitud predictiva del 100 %.

---

## 5. Solution Architecture | Arquitectura tecnológica

```mermaid
flowchart TD
    U[Usuario] --> S[Streamlit]
    S -->|HTTP POST /predict| API[FastAPI]
    API --> V[Validación de entradas]
    V --> M[Pipeline Scikit-learn]
    M --> P[Probabilidad y clasificación]
    P --> API
    API --> S

    D[Datasets Parquet] --> O[Monitoreo experimental]
    M --> O
    O --> ML[MLflow]
    O --> A[Alertas y runbooks]

    G[GitHub Actions] --> CI[Quality Gates]
    CI --> CD[Docker Compose]
    CD --> API
    CD --> S

    style S fill:#142D45,color:#FFFFFF
    style API fill:#142D45,color:#FFFFFF
    style M fill:#008C95,color:#FFFFFF
    style G fill:#142D45,color:#FFFFFF
    style O fill:#008C95,color:#FFFFFF
```

La arquitectura implementada separa la interfaz de usuario, el servicio de inferencia, el modelo predictivo, los mecanismos de validación y la automatización tecnológica.

El monitoreo experimental se ejecuta mediante scripts independientes. No representa una integración de telemetría productiva en tiempo real.

La arquitectura contenerizada fue validada localmente y mediante un entorno efímero de GitHub Actions.

---

## 6. Technology Stack | Tecnologías

| Dominio | Tecnologías |
|---|---|
| Programación | Python |
| Ingeniería de datos | Pandas, NumPy, PyArrow, Parquet |
| Machine Learning | Scikit-learn, SciPy |
| Persistencia del modelo | Joblib |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | Streamlit |
| Contenedores | Docker, Docker Compose |
| Pruebas | Pytest, HTTPX |
| Observabilidad | MLflow |
| Automatización | GitHub Actions |
| Control de versiones | Git, GitHub |
| Distribución de artefactos | GitHub Releases |
| Integridad | SHA-256 |
| Arquitectura cloud propuesta | AWS |
| Documentación | Markdown, PDF, PowerPoint |
| IA generativa | ChatGPT, ElevenLabs |

---

## 7. Solution Deployment | Ejecución de FinPredict

### Requisitos

- Git.
- Docker Desktop o Docker Engine.
- Docker Compose.
- Navegador web.
- Conexión a internet para descargar dependencias durante la construcción.

### Obtener el repositorio

```bash
git clone https://github.com/lizlorenzana931109-art/FinPredict-FaseII.git
cd FinPredict-FaseII
```

### Construir e iniciar la solución

```bash
docker compose up -d --build
```

### Verificar los servicios

```bash
docker compose ps
```

### Acceso local

| Servicio | Dirección |
|---|---|
| Interfaz Streamlit | http://127.0.0.1:8502 |
| Documentación FastAPI | http://127.0.0.1:8002/docs |
| Health check | http://127.0.0.1:8002/health |

### Consultar registros

```bash
docker compose logs --tail=50
```

### Detener los servicios

```bash
docker compose down
```

Para consultar los procedimientos detallados:

- [Manual técnico de despliegue](docs/FinPredict_FaseII_Manual_Despliegue.pdf)
- [Informe de validación y pruebas](docs/FinPredict_FaseII_Validacion_Pruebas.pdf)

---

## 8. MLOps | Integración y despliegue continuo

FinPredict incorpora un pipeline automatizado mediante GitHub Actions.

La integración continua ejecuta controles de código, calidad de datos, validaciones financieras, consistencia del modelo, escenarios extremos y pruebas de API.

Después de superar las validaciones, el despliegue continuo construye los contenedores, inicia los servicios, ejecuta pruebas HTTP y conserva reportes técnicos.

```mermaid
flowchart LR
    A[Git Push] --> B[Continuous Integration]
    B --> C{Quality Gates}
    C -->|Fail| D[Block Deployment]
    C -->|Pass| E[Docker Build]
    E --> F[Ephemeral Deployment]
    F --> G[Smoke Tests]
    G --> H[Reports and Artifacts]

    style B fill:#142D45,color:#FFFFFF
    style D fill:#B91C1C,color:#FFFFFF
    style E fill:#008C95,color:#FFFFFF
    style H fill:#142D45,color:#FFFFFF
```

El job de despliegue está condicionado a la rama principal y a la aprobación de la integración continua.

![Pipeline automatizado](Fase-III/evidence/03_pipeline_cicd_exitoso.png)

- [Workflow CI/CD](.github/workflows/finpredict-cicd.yml)
- [GitHub Actions](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions)
- [Ejecución de referencia](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/actions/runs/46184049144)
- [Documento explicativo MLOps/GitOps](Fase-III/docs/FinPredict_Pipeline_MLOps_GitOps.pdf)

La implementación utiliza prácticas declarativas de automatización y versionado mediante Git. No incorpora un controlador de reconciliación continua GitOps.

---

## 9. Observability | Monitoreo y resiliencia

FinPredict incorpora una capa experimental de observabilidad para detectar desviaciones en los datos, evaluar el desempeño predictivo y gestionar incidentes.

| Indicador | Resultado |
|---|---|
| Registros evaluados | 33,603 |
| Lotes procesados | 132 |
| PSI máximo | 0.4039 |
| Variable con drift crítico | antiguedad_meses |
| Deduplicación de alertas | 15 minutos |
| Respuesta al drift | Revisión técnica solicitada |
| Latencia durante incidente simulado | 605.16 ms |
| Latencia posterior a recuperación | 2.69 ms |
| Consumo simulado del Error Budget | 150 % |

La respuesta automatizada ante drift crítico conserva la trazabilidad y solicita revisión humana antes de considerar una actualización del modelo.

La recuperación de latencia corresponde a la eliminación de una demora artificial introducida durante una simulación controlada.

No constituye evidencia de recuperación de infraestructura productiva.

### Documentación

- [Actividad 8 — Monitoreo y observabilidad](Actividad-8/)
- [Informe técnico de monitoreo](Actividad-8/docs/FinPredict_Actividad8_LBL.pdf)
- [Manual técnico de operación](Fase-III/docs/FinPredict_Manual_Tecnico_Operacion.pdf)

---

## 10. Cloud Architecture & FinOps

Como ruta de evolución empresarial se diseñó una arquitectura propuesta en AWS que separa la inferencia online del procesamiento offline y la gestión del ciclo de vida del modelo.

La propuesta considera servicios administrados, capacidad ajustable, observabilidad, seguridad y mecanismos de gobierno.

### Evaluación de escenarios

| Indicador | Escenario A | Escenario B |
|---|---:|---:|
| Subtotal mensual estimado | USD 177.31 | USD 104.74 |
| Costo por 1,000 consultas | USD 5.91 | USD 3.49 |
| Reducción potencial | — | 40.93 % |

La reducción corresponde exclusivamente al subtotal de infraestructura modelado bajo supuestos académicos.

No representa ahorro realizado, costo total de propiedad ni equivalencia de niveles de servicio comprobada.

### Documentación

- [Actividad 9 — Arquitectura y FinOps](Actividad-9/)
- [Informe técnico de rediseño](Actividad-9/docs/FinPredict_Actividad9_LBL.pdf)
- [Arquitectura propuesta](Actividad-9/arquitectura/arquitectura_propuesta.png)
- [Anexo técnico y financiero](Actividad-9/anexos/FinPredict_Anexo_Tecnico.xlsx)

---

## 11. Responsible AI | Gobierno responsable

FinPredict adopta un enfoque de inteligencia artificial responsable basado en la separación entre automatización tecnológica y decisiones sujetas a supervisión humana.

| Dimensión | Enfoque |
|---|---|
| Trazabilidad | Versionado de código, modelo y evidencias |
| Integridad | Verificación SHA-256 |
| Calidad | Controles automatizados de datos y código |
| Interpretabilidad | Selección de regresión logística |
| Supervisión | Revisión humana ante drift crítico |
| Fairness | Evaluación pendiente con datos adecuados |
| Privacidad | Uso exclusivo de datos sintéticos |
| Seguridad | Controles empresariales adicionales requeridos |
| Cumplimiento | Evaluación institucional previa a producción |

Como referencias conceptuales de gobierno se consideran ISO/IEC 42001 y NIST AI Risk Management Framework.

El proyecto no declara certificación normativa ni cumplimiento regulatorio validado.

---

## 12. Project Documentation | Documentación del proyecto

### Fase II — Ingeniería y validación tecnológica

| Entregable | Acceso |
|---|---|
| Manual técnico de despliegue | [PDF](docs/FinPredict_FaseII_Manual_Despliegue.pdf) |
| Informe técnico de validación y pruebas | [PDF](docs/FinPredict_FaseII_Validacion_Pruebas.pdf) |
| Actividad 8 — Monitoreo | [Documentación](Actividad-8/) |
| Actividad 9 — Arquitectura, FinOps y gobernanza | [Documentación](Actividad-9/) |

### Fase III — Industrial Readiness

| Entregable | Acceso |
|---|---|
| Documentación integral de Fase III | [README](Fase-III/) |
| Pipeline MLOps/GitOps | [PDF](Fase-III/docs/FinPredict_Pipeline_MLOps_GitOps.pdf) |
| Manual técnico de operación | [PDF](Fase-III/docs/FinPredict_Manual_Tecnico_Operacion.pdf) |
| Portfolio técnico-estratégico | [PDF](Fase-III/portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pdf) |
| Portfolio editable | [PowerPoint](Fase-III/portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pptx) |
| Entrevista profesional | [Video](https://drive.google.com/file/d/1KWFjmjxl2WY4x_o-ZsOzAv1NFXg8SaGs/view?usp=sharing) |
| Reportes automatizados | [Artifacts](Fase-III/artifacts/) |
| Evidencias técnicas | [Evidence](Fase-III/evidence/) |

---

## 13. Professional Portfolio | Portfolio profesional

<div align="center">

### FinPredict — Industrial Readiness

Una presentación ejecutiva que integra la visión estratégica, la ejecución tecnológica y la madurez empresarial alcanzada durante el proyecto.

[![Consultar Portfolio](https://img.shields.io/badge/Consultar-Portfolio_PDF-142D45?style=for-the-badge)](Fase-III/portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pdf)

[![PowerPoint](https://img.shields.io/badge/Descargar-PowerPoint-B7472A?style=for-the-badge)](Fase-III/portfolio/FinPredict_Portfolio_Tecnico_Estrategico.pptx)

</div>

El portfolio demuestra capacidades relacionadas con:

- Estrategia y gestión de proyectos de IA.
- Ciencia de datos y evaluación de modelos.
- Ingeniería de soluciones de inteligencia artificial.
- Automatización MLOps.
- Arquitectura cloud y FinOps.
- Auditoría y gobierno responsable.
- Comunicación técnica y ejecutiva.

---

## 14. Professional Interview | Entrevista profesional

Como parte del cierre del proyecto se desarrolló una simulación de entrevista profesional ante un comité evaluador multidisciplinar.

La entrevista incluye una presentación ejecutiva y preguntas relacionadas con negocio, ciencia de datos, MLOps, operación tecnológica, gobierno de IA y gestión de proyectos.

Las voces del comité virtual fueron generadas mediante ElevenLabs. Se utilizaron diferentes voces para representar las perspectivas de sus integrantes, manteniendo una voz común para la apertura y el cierre.

La presentación y las respuestas fueron grabadas por la autora.

<div align="center">

[![Ver entrevista profesional](https://img.shields.io/badge/Ver_entrevista-Google_Drive-4285F4?style=for-the-badge)](https://drive.google.com/file/d/1KWFjmjxl2WY4x_o-ZsOzAv1NFXg8SaGs/view?usp=sharing)

</div>

El video se encuentra alojado externamente debido a su tamaño.

---

## 15. Release Management | Versionado e integridad

| Componente | Versión |
|---|---|
| Solución integral | v1.0.0 |
| Modelo predictivo | FinPredict-FaseII-v1 |
| API | 1.0.0 |
| Imagen Docker backend | finpredict-api:v1 |
| Imagen Docker frontend | finpredict-frontend:v1 |
| Commit asociado al release | 2fa7059 |
| Ejecución de referencia | 46184049144 |

### SHA-256 del modelo

```text
6402fab202a1c2537a09e0cb55375bb5c71a5292cf1e4a4d02424729ac05513a
```

El release formal consolida el artefacto predictivo, el código fuente y los reportes de integración y despliegue continuo.

Los reportes corresponden a la ejecución de referencia. El commit etiquetado fue validado en una ejecución posterior.

La documentación académica de cierre se incorpora posteriormente a la rama principal, conservando intacta la versión publicada.

[![GitHub Release](https://img.shields.io/badge/GitHub-Release_v1.0.0-181717?style=for-the-badge)](https://github.com/lizlorenzana931109-art/FinPredict-FaseII/releases/tag/v1.0.0)

---

## 16. Repository Structure | Estructura del repositorio

```text
FinPredict-FaseII/
├── .github/
│   └── workflows/
│       └── finpredict-cicd.yml
├── Actividad-8/
│   ├── docs/
│   ├── evidence/
│   ├── monitoring/
│   └── runbooks/
├── Actividad-9/
│   ├── anexos/
│   ├── arquitectura/
│   └── docs/
├── Fase-III/
│   ├── artifacts/
│   ├── docs/
│   ├── entrevista/
│   │   └── audio/
│   ├── evidence/
│   ├── portfolio/
│   └── README.md
├── api/
├── data/
├── docs/
├── frontend/
├── model/
├── resultados/
├── scripts/
├── tests/
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile.api
├── Dockerfile.frontend
├── requirements.txt
└── README.md
```

---

## 17. Limitations & Production Readiness

El proyecto demuestra la viabilidad técnica de un prototipo de IA reproducible y automatizado en los entornos evaluados.

Antes de considerar una implementación financiera productiva se requiere:

- Validación sobre datos reales autorizados.
- Evaluación de calibración y equidad algorítmica.
- Controles institucionales de seguridad y privacidad.
- Pruebas de carga, concurrencia y disponibilidad.
- Validación de infraestructura cloud.
- Registro empresarial de imágenes y modelos.
- Estrategias de recuperación y rollback.
- Validación financiera del costo total de propiedad.
- Aprobación técnica, ética, operativa y regulatoria.

FinPredict no debe utilizarse para tomar decisiones crediticias reales sin las validaciones y autorizaciones correspondientes.

---

## 18. Generative AI Disclosure | Declaración de uso de IA

Durante el desarrollo de FinPredict se utilizó ChatGPT como herramienta de asistencia en la exploración de alternativas tecnológicas, programación, depuración, interpretación de resultados, configuración de herramientas, documentación y comunicación estratégica.

ElevenLabs se utilizó para generar las voces sintéticas del comité evaluador de la entrevista profesional.

La autora participó en las decisiones metodológicas, ejecutó las pruebas, revisó los resultados, validó las evidencias y realizó la presentación y entrevista profesional.

El uso de inteligencia artificial generativa se declara con fines de transparencia académica.

---

## 19. Project Conclusion | Conclusión

FinPredict representa la integración de capacidades estratégicas, científicas, tecnológicas y operativas a lo largo del ciclo de vida de una solución de inteligencia artificial.

El proyecto demuestra que la creación de valor mediante IA requiere no únicamente un modelo predictivo, sino también calidad de datos, ingeniería, reproducibilidad, monitoreo, gestión de riesgos, gobierno y comunicación efectiva.

La solución establece una base tecnológica para una eventual evolución empresarial, condicionada a la validación de los controles requeridos para su operación productiva.

---

<div align="center">

# FinPredict v1.0.0

### Industrial Readiness

*From predictive intelligence to operational value.*

**Lizbeth Bruno Lorenzana**

AI Lead | Proyecto académico de Inteligencia Artificial

Universidad Tecmilenio · Noviembre de 2026

---

**Strategy · Data Science · AI Engineering · MLOps · Responsible AI**

</div>