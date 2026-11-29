# 🚀 Pathbit Academy AI

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Artículos prácticos de Pathbit sobre inteligencia artificial.

## Inicio rápido

Descarga y extrae el repositorio o clónalo con Git. Ejecuta este comando desde la raíz. En Windows, usa `py -3` en lugar de `python3`. [Descargar el repositorio](https://github.com/pathbit/pathbit-academy-ai/archive/refs/heads/master.zip) · [Descargar Git](https://git-scm.com/downloads/)

Instala [Python 3.10 o posterior](https://www.python.org/downloads/) para este ejercicio.

```bash
python3 --version
python3 0016_regressao_recuperacao/src/main.py --k 2
```

La decisión esperada en el JSON es `"hold"`. El recall general sube de `0.5` a `0.75`, pero el del grupo `urgent` baja de `1.0` a `0.0`. [Laboratorio 0016](0016_regressao_recuperacao/README.es.md)

## Requisitos obligatorios

- **Python.** Instala Python 3.13 o 3.14 para la colección. Los ejercicios de CLI 0012–0020 también funcionan con Python 3.10+ y usan la biblioteca estándar. [Descargar Python](https://www.python.org/downloads/)
- **Por laboratorio.** Consulta el README del laboratorio para conocer los paquetes, modelos y credenciales. Instala los paquetes Python en un entorno `.venv` independiente cuando el README los indique. [Entornos virtuales](https://docs.python.org/3/library/venv.html)
- **Opciones de inferencia.** Algunos laboratorios anteriores ofrecen Ollama en local o Groq Cloud. Los ejercicios sin conexión 0011–0020 no necesitan un servicio de inferencia. [Descargar Ollama](https://ollama.com/download) · [Consola de Groq](https://console.groq.com/keys)

## 📚 Artículos disponibles

| Artículo | Año | Tema | Ejecutar localmente |
| --- | --- | --- | --- |
| [0001 - LLM frente a LRM](0001_llm_x_lrm/article/ARTICLE.es.md) | 2025 | Modelos de lenguaje y razonamiento. Compara latencia, calidad de salida y criterios de selección. | [Inicio rápido](0001_llm_x_lrm/README.es.md) |
| [0002 - Embeddings y vectorización](0002_embeddings_vetorizacao/article/ARTICLE.es.md) | 2025 | Representación de texto. Compara representaciones vectoriales y mide la similitud entre textos. | [Inicio rápido](0002_embeddings_vetorizacao/README.es.md) |
| [0003 - RAG y bases de datos vectoriales](0003_rag_vector_database/article/ARTICLE.es.md) | 2025 | Generación aumentada por recuperación. Construye un flujo de recuperación y examina cómo la segmentación y la búsqueda cambian la evidencia que recibe el modelo. | [Inicio rápido](0003_rag_vector_database/README.es.md) |
| [0004 - RAG frente al ajuste fino](0004_rag_vs_finetuning/article/ARTICLE.es.md) | 2025 | Decisiones de arquitectura. Compara la recuperación de material de referencia con el entrenamiento LoRA para adaptar el comportamiento. | [Inicio rápido](0004_rag_vs_finetuning/README.es.md) |
| [0005 - Ingeniería avanzada de prompts](0005_prompt_engineering_avancado/article/ARTICLE.es.md) | 2026 | Diseño y evaluación de prompts. Compara Qwen y FLAN con distintas estrategias de prompts y mide la calidad estructural y semántica. | [Inicio rápido](0005_prompt_engineering_avancado/README.es.md) |
| [0006 - Evaluación de LLM y pruebas de regresión](0006_llm_evals_regressao/article/ARTICLE.es.md) | 2026 | Evaluación de LLM. Evalúa candidatos completos, pondera casos críticos e identifica regresiones por caso antes de desplegar. | [Inicio rápido](0006_llm_evals_regressao/README.es.md) |
| [0007 - Agentes y llamadas a herramientas](0007_agentes_tool_calling/article/ARTICLE.es.md) | 2026 | Agentes. Explora un planificador local con contrato JSON, reglas de negocio, enrutamiento semántico y registro de auditoría. | [Inicio rápido](0007_agentes_tool_calling/README.es.md) |
| [0008 - LLM locales con Ollama](0008_llms_locais_ollama/article/ARTICLE.es.md) | 2026 | Inferencia local. Ejecuta modelos localmente después de descargarlos y revisa la latencia, el rendimiento y la estructura de salida. | [Inicio rápido](0008_llms_locais_ollama/README.es.md) |
| [0009 - Salida estructurada](0009_saida_estruturada/article/ARTICLE.es.md) | 2026 | Contratos de salida. Compara generación en texto libre, modo JSON y generación guiada por JSON Schema con ejemplos medidos localmente. | [Inicio rápido](0009_saida_estruturada/README.es.md) |
| [0010 - MCP local](0010_mcp_local/article/ARTICLE.es.md) | 2026 | Model Context Protocol. Descubre herramientas e invócalas por stdio con Ollama. Mide la sobrecarga del protocolo y examina el aislamiento de procesos. | [Inicio rápido](0010_mcp_local/README.es.md) |
| [0011 - Aprobación humana e idempotencia](0011_aprovacao_idempotencia/article/ARTICLE.es.md) | 2026 | Operaciones de agentes. Usa SQLite para registrar decisiones humanas y devolver el mismo ticket al reintentar una operación aprobada. | [Inicio rápido](0011_aprovacao_idempotencia/README.es.md) |
| [0012 - Búsqueda híbrida en RAG](0012_busca_hibrida/article/ARTICLE.es.md) | 2026 | Recuperación de información. Compara búsqueda léxica, similitud coseno y Reciprocal Rank Fusion. Examina un caso en que la fusión reduce el recall. | [Inicio rápido](0012_busca_hibrida/README.es.md) |
| [0013 - Presupuesto de contexto para RAG](0013_orcamento_contexto/article/ARTICLE.es.md) | 2026 | Ingeniería de contexto. Empaqueta fragmentos según relevancia y límites por fuente. Mide en bytes UTF-8 el JSON enviado. | [Inicio rápido](0013_orcamento_contexto/README.es.md) |
| [0014 - Citas verificables en RAG](0014_citacoes_verificaveis/article/ARTICLE.es.md) | 2026 | Validación de evidencia. Comprueba IDs de fuentes y citas literales en el contexto enviado. Examina por qué la procedencia literal y el respaldo semántico se verifican por separado. | [Inicio rápido](0014_citacoes_verificaveis/README.es.md) |
| [0015 - Ingesta incremental en RAG](0015_ingestao_incremental/article/ARTICLE.es.md) | 2026 | Ingesta de documentos. Aplica instantáneas a SQLite por orden de revisión, elimina fragmentos obsoletos y comprueba que un reintento escribe cero fragmentos. | [Inicio rápido](0015_ingestao_incremental/README.es.md) |
| [0016 - Regresiones de recuperación en RAG](0016_regressao_recuperacao/article/ARTICLE.es.md) | 2026 | Evaluación de la recuperación. Compara Recall@k y MRR@k por grupo de consultas. Reproduce una regresión oculta tras una mejor media global. | [Inicio rápido](0016_regressao_recuperacao/README.es.md) |
| [0017 - Abstención en RAG cuando falta evidencia](0017_abstencao_por_evidencia/article/ARTICLE.es.md) | 2026 | Cobertura de evidencia. Exige evidencia para cada parte de una consulta antes de generar. Compara cobertura y admisiones indebidas con distintos umbrales. | [Inicio rápido](0017_abstencao_por_evidencia/README.es.md) |
| [0018 - Vigencia de la evidencia en RAG](0018_vigencia_de_evidencias/article/ARTICLE.es.md) | 2026 | Consulta la misma política en dos fechas y comprueba qué revisión cubre cada atención. | [Inicio rápido](0018_vigencia_de_evidencias/README.es.md) |
| [0019 - Recuperación de evidencia por ámbito](0019_recuperacao_por_escopo/article/ARTICLE.es.md) | 2026 | Filtra por organización y grupo antes de ordenar y comprueba que un documento ajeno al ámbito queda fuera del top-k. | [Inicio rápido](0019_recuperacao_por_escopo/README.es.md) |
| [0020 - Control de publicación para respuestas RAG](0020_gate_de_respostas_rag/article/ARTICLE.es.md) | 2026 | Comprueba si una versión candidata conserva las decisiones y las fuentes válidas antes de publicar el cambio. | [Inicio rápido](0020_gate_de_respostas_rag/README.es.md) |
| [0021 - Modelos de decisión para soporte](0021_decisoes_tipadas/article/ARTICLE.md) | 2026 | Reglas, decisiones tipadas y revisión con Laya, Jev o Kev. Artículo en portugués de Brasil. | [Inicio rápido](0021_decisoes_tipadas/README.es.md) |
| [0022 - Evaluación de modelos de decisión](0022_avaliacao_decisoes/article/ARTICLE.md) | 2026 | Cobertura, errores críticos y comparación por orden de opciones. Artículo en portugués de Brasil. | [Inicio rápido](0022_avaliacao_decisoes/README.es.md) |

## 📖 Documentación

- [Error de importación en Google Colab](docs/SOLUCAO_ERRO_COLAB.es.md)
- [Compatibilidad del cliente de Groq con proxies](docs/SOLUCAO_ERRO_GROQ.es.md)
- [Historial de versiones de paquetes](docs/ATUALIZACOES_VERSOES.es.md)

## Pruebas de regresión

Desde la raíz del repositorio, prepara un entorno y ejecuta las pruebas. No hace falta descargar modelos ni llamar a APIs de inferencia.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python -m unittest discover -s tests
```

La última línea debe ser `OK`. En PowerShell, usa `py -3` en el primer comando y `.venv/Scripts/python.exe` en los demás.

## Estructura de los artículos

Cada directorio numerado es un laboratorio. Los archivos `README.md`, `README.en.md` y `README.es.md` indican requisitos y comandos. La carpeta `article/` contiene el artículo y los formatos de publicación. El código está en `src/`. Un laboratorio también puede incluir `data/`, `notebooks/`, `assets/` y un `requirements.txt`.

## Configuración de los agentes de código

Usa Node.js 24 o posterior con npm para recrear la configuración de agentes después de clonar el repositorio. [Descargar Node.js](https://nodejs.org/en/download).

```console
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs --check
```

La selección se guarda en `.pbai4devs/project.json`. El segundo comando comprueba si los archivos locales de los agentes están actualizados.

---

## Contributing and Branch Protection

1. [Crea un fork en GitHub](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) y clónalo. Activa el hook local con `git config --local core.hooksPath .githooks`.
2. Añade un directorio numerado con la estructura anterior.
3. Añade el artículo a los tres catálogos de la raíz.
4. Ejecuta las comprobaciones y abre un pull request de tu fork a `master` para revisión.

Comprueba el historial desde la raíz del clon con `make valida-consistencia` o `python3 .githooks/commit-msg --check-history`. En PowerShell, usa `py -3` en el segundo comando.

Para informar de un error o proponer un tema, [abre una incidencia](https://github.com/pathbit/pathbit-academy-ai/issues).

## 📄 License

Distribuido bajo la licencia MIT. [Texto completo de la licencia](LICENSE)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
