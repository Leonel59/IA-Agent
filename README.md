<div align="center">

# IA a Escala Institucional: +800K Líneas de Código

**Ingeniería de Contexto, Arquitectura de Agentes y Gobernanza Técnica en Sistemas Empresariales Reales**

*Caso de estudio basado en el ecosistema SGI (Sistema de Gestión Institucional) · UNAH*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25423271.svg)](https://doi.org/10.5281/zenodo.25423271)
[![Live Demo](https://img.shields.io/badge/Interactive_Case_Study-GitHub_Pages-0071e3?style=flat-square&logo=githubpages&logoColor=white)](https://leonel59.github.io/IA-Agent/)
[![Stack](https://img.shields.io/badge/Stack-Angular_18_%7C_Node.js_%7C_SQL_Server-1d1d1f?style=flat-square)](https://github.com/Leonel59/IA-Agent)
[![Methodology](https://img.shields.io/badge/Method-Context_Engineering-5e5ce6?style=flat-square)](./CONTEXT_SYSTEMATIZATION.md)
[![Protocol](https://img.shields.io/badge/Benchmark-Protocol_v1.0-30d158?style=flat-square)](./RESEARCH_PROTOCOL.md)
[![Status](https://img.shields.io/badge/Status-Active_Research-6e6e73?style=flat-square)](#hoja-de-ruta-hacia-publicacion-q1q2)

[Página Interactiva](https://leonel59.github.io/IA-Agent/) · [Arquitectura](#los-4-pilares-de-la-arquitectura-de-contexto) · [Sistematización](./CONTEXT_SYSTEMATIZATION.md) · [Protocolo Empírico](./RESEARCH_PROTOCOL.md) · [Plantilla AGENTS.md](./templates/AGENTS.template.md) · [Citar](#como-citar)

</div>

---

## <img src="./assets/icons/target.svg" width="17" height="17" align="center" alt="" /> &nbsp;Tesis Central

> **En el software del mundo real, los modelos de lenguaje no fallan por falta de inteligencia, sino por falta de arquitectura de contexto.**

Las demostraciones de IA generando aplicaciones en 30 segundos no reflejan el mantenimiento de sistemas institucionales con **cientos de miles de líneas de código**, auditorías de seguridad, control estricto de roles y bases de datos relacionales con lógica crítica en procedimientos almacenados.

Este repositorio documenta y estandariza una metodología práctica de **Ingeniería de Contexto** diseñada para que agentes de IA operen con **lectura quirúrgica, respeto por los contratos del sistema y cero modificaciones destructivas**, junto con el sitio web interactivo, la sistematización formal y el protocolo reproducible rumbo a una publicación académica (**Preprint + DOI -> revista Q1/Q2**).

---

## <img src="./assets/icons/globe.svg" width="17" height="17" align="center" alt="" /> &nbsp;Experiencia Interactiva

La página desplegada en **[leonel59.github.io/IA-Agent](https://leonel59.github.io/IA-Agent/)** ofrece:

- **Comparativa visual:** prompting ingenuo frente a Ingeniería de Contexto en repositorios masivos.
- **Animaciones en tiempo real** (`Canvas` a 60 FPS) que ilustran el flujo de trabajo de un agente gobernado.
- **Simulador interactivo** del razonamiento del agente por escenarios.
- **Perfil de modelos actualizado (2026):** `Gemini Neon`, `Gemini Helium`, `Gemini Carbon`, `Orchestrator (Neon + Helium)`, `Claude Opus 5.5` y `Claude Sonnet 5.5`.
- **Soporte bilingüe (ES / EN)** y **Modo Oscuro / Claro**.

---

## <img src="./assets/icons/layers.svg" width="17" height="17" align="center" alt="" /> &nbsp;Los 4 Pilares de la Arquitectura de Contexto

No se trata únicamente de ampliar la ventana de contexto, sino de **aumentar la pureza, relevancia y trazabilidad** de lo que entra en ella.

```mermaid
flowchart TD
    A["1. Constitución Operativa (AGENTS.md)<br/>Presupuesto de tokens · Lectura por rangos<br/>Reglas de seguridad · Compatibilidad de entorno"] --> B["2. Modular Skills (.agents/skills/)<br/>Conocimiento bajo demanda<br/>Angular · Accesibilidad · Diseño · Seguridad"]
    B --> C["3. Mapas de Datos y Esquema<br/>Contratos SQL Server de solo lectura<br/>Búsqueda acotada (git grep / rg)"]
    C --> D["4. Motor Agéntico & Verificación<br/>Edición mínima acotada · Revisión humana<br/>Pruebas y checklist de seguridad"]
```

| Pilar | Rol dentro del sistema | Problema que evita |
| :--- | :--- | :--- |
| **1. `AGENTS.md`** | Define límites, comandos, reglas de entorno y umbrales de lectura (`>= 1.000` líneas = lectura parcial). | Desbordamiento de contexto y ediciones fuera de alcance. |
| **2. Modular Skills** | Inyecta estándares especializados **solo** cuando la tarea lo requiere. | Ruido en el prompt y respuestas genéricas. |
| **3. Mapas de Esquema** | Expone contratos de tablas, vistas y procedimientos almacenados mediante búsquedas puntuales. | Alucinación de columnas, rutas y SPs inexistentes. |
| **4. Verificación Atómica** | Checklist de seguridad (SQL parametrizado, validación backend, permisos) y pruebas dirigidas. | Regresiones silenciosas y fallos de seguridad. |

---

## <img src="./assets/icons/flask.svg" width="17" height="17" align="center" alt="" /> &nbsp;Rigor Científico y Estado de la Evidencia

Para mantener total transparencia técnica y preparar este trabajo para **revisión por pares (Q1/Q2)**, este repositorio separa explícitamente dos planos:

- **Implementado en práctica real:** arquitectura de 4 pilares, reglas operativas de lectura quirúrgica, skills modulares bajo demanda, flujos multi-repositorio y checklist de seguridad aplicados en un ecosistema institucional real (`Angular 18` + `Node.js/Express` + `SQL Server`).
- **Evaluación empírica formal (en curso):** el protocolo controlado **Baseline (sin gobernanza) vs. IA-Agent (con gobernanza)** está documentado en [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md) para registrar mediciones reproducibles por tarea (`20–30` tareas, tokens reales, turnos, tasa de compilación/tests, referencias inexistentes y violaciones de seguridad) con datos anonimizados.

> [!NOTE]
> Los perfiles comparativos de modelos mostrados en la vista web son **referencias operativas cualitativas** y **no sustituyen** la evaluación empírica pareada definida en [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md).

---

## <img src="./assets/icons/folder.svg" width="17" height="17" align="center" alt="" /> &nbsp;Estructura del Repositorio

```text
IA-Agent/
├── index.html                        # Caso de estudio interactivo (ES/EN, Dark/Light, Canvas)
├── README.md                         # Documentación principal del proyecto y caso de estudio
├── CONTEXT_SYSTEMATIZATION.md        # Taxonomía, matriz de decisión, modos de falla y madurez
├── RESEARCH_PROTOCOL.md              # Protocolo reproducible para evaluación empírica (Q1/Q2)
├── paper/
│   ├── main.tex                      # Manuscrito IMRyD en LaTeX (listo para Overleaf)
│   ├── references.bib                # Referencias base verificadas en formato BibTeX
│   ├── TASK_BANK.md                  # Banco de 24 tareas anonimizadas (T1–T6)
│   ├── analyze_results.py            # Script estadístico (Wilcoxon / McNemar / LaTeX)
│   └── SUBMISSION_KIT.md             # Revistas $0, Zenodo DOI, Cover Letter y checklist
├── results/
│   └── runs.template.csv             # Plantilla CSV para registrar corridas reales
├── benchmark_sandbox/
│   ├── build_sandbox.py              # Generador determinista del repo espejo anonimizado
│   ├── verify.py                     # Evaluador automático (task_pass, OOS, seguridad, WCAG)
│   ├── AGENTS.md                     # Reglas usadas solo en condición B (ia_agent)
│   └── src/                          # Fixtures sintéticos (>3.5K LOC, 5 réplicas, API, SQL, RBAC, CSS)
├── templates/
│   └── AGENTS.template.md            # Plantilla genérica y anonimizada lista para reutilizar
├── assets/
│   ├── icons/                        # Iconos SVG monocromáticos estilo macOS / SF Symbols
│   ├── cursor_chat_agent_skills.jpg
│   ├── linkedin_destacados_sgi_ai.jpg
│   ├── sgi_context_architecture_pillars.jpg
│   └── whatsapp_status_sgi_ai.jpg
└── .github/workflows/pages.yml       # Despliegue automático a GitHub Pages
```

---

## <img src="./assets/icons/terminal.svg" width="17" height="17" align="center" alt="" /> &nbsp;Cómo Reutilizar este Enfoque

1. Copia [`templates/AGENTS.template.md`](./templates/AGENTS.template.md) a la raíz de tu repositorio como `AGENTS.md`.
2. Sustituye los campos `[ENTRE_CORCHETES]` con el stack real, comandos de prueba y rutas críticas de tu sistema.
3. Lista explícitamente tus **archivos grandes** (umbral recomendado: `>= 1.000` líneas) y las carpetas generadas que deben excluirse de búsquedas.
4. Define tu **checklist mínimo de seguridad** (validación, SQL parametrizado, permisos backend, secretos).
5. Si deseas medir el impacto real en tu equipo, sigue la rúbrica de [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md).

---

## <img src="./assets/icons/shield.svg" width="17" height="17" align="center" alt="" /> &nbsp;Privacidad, Seguridad y Ética

Este repositorio **no contiene** código fuente privado, credenciales, tokens, esquemas confidenciales, URLs internas ni datos personales reales de la institución. Todos los ejemplos, plantillas y escenarios de evaluación están **anonimizados o son sintéticos**.

---

## <img src="./assets/icons/roadmap.svg" width="17" height="17" align="center" alt="" /> &nbsp;Hoja de Ruta hacia Publicación (Q1/Q2)

- [x] Caso de estudio interactivo desplegado en GitHub Pages (`index.html`).
- [x] Plantilla abierta y reutilizable [`templates/AGENTS.template.md`](./templates/AGENTS.template.md).
- [x] Sistematización formal de contexto [`CONTEXT_SYSTEMATIZATION.md`](./CONTEXT_SYSTEMATIZATION.md).
- [x] Protocolo formal de evaluación empírica [`RESEARCH_PROTOCOL.md`](./RESEARCH_PROTOCOL.md).
- [x] **Paquete de replicabilidad archivado con DOI oficial en Zenodo:** [`10.5281/zenodo.25423271`](https://doi.org/10.5281/zenodo.25423271).
- [ ] Expansión confirmatoria (`N >= 24` tareas con telemetría de tokens) y envío a revista indexada Q1/Q2.

---

## <img src="./assets/icons/book.svg" width="17" height="17" align="center" alt="" /> &nbsp;Cómo Citar

Mientras se publica el preprint con DOI oficial, puedes referenciar este trabajo como:

```bibtex
@misc{mejia2026iaagent,
  author       = {Mejía Romero, Luis Leonel},
  title        = {IA a Escala Institucional: Ingeniería de Contexto, Arquitectura de Agentes y Gobernanza en Sistemas de +800K Líneas de Código},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v1.0.1},
  doi          = {10.5281/zenodo.25423271},
  url          = {https://doi.org/10.5281/zenodo.25423271},
  note         = {Interactive case study: https://leonel59.github.io/IA-Agent/}
}
```

---

## <img src="./assets/icons/person.svg" width="17" height="17" align="center" alt="" /> &nbsp;Autor

**Luis Leonel Mejía Romero**  
Ingeniería de Sistemas · Arquitectura de Software, Sistemas CRIS & Ingeniería de Contexto para Agentes de IA  
[GitHub](https://github.com/Leonel59) · [Sitio Interactivo](https://leonel59.github.io/IA-Agent/)
