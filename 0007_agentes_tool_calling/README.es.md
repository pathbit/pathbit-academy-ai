# pathbit-academy-ai

## 0007_agentes_tool_calling

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0007\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Agentes y llamadas a herramientas con modelos locales

<a id="0007---agentes-y-llamadas-a-herramientas-con-modelos-locales"></a>

<a id="0007--agentes-y-llamadas-a-herramientas-con-modelos-locales"></a>

---

### Resumen

Sigue cómo el filtro de entrada, una regla de negocio, un planificador y un enrutador por embeddings influyen en un flujo simulado de soporte.

---

### Tecnologías y Modelos Utilizados

- `Qwen/Qwen2.5-0.5B-Instruct`, `sentence-transformers`, `transformers`, `Jupyter`

---

### Estructura del Artículo

- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Código del laboratorio.
- [`data/`](data/) - Datos de entrada del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="software-obligatorio"></a>

Instala [Python 3.13 o 3.14](https://www.python.org/downloads/). La máquina necesita wheels compatibles con su plataforma y arquitectura y acceso a Internet para instalar las dependencias.

La primera ejecución descarga pesos públicos de Hugging Face. Con los pesos y las dependencias en caché, la inferencia puede ejecutarse localmente sin una API externa de modelos.

#### Inicio rápido

Ejecuta los comandos desde la carpeta de este laboratorio.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python src/main.py --check
python src/agent_runner.py --limit 5
```

Activa el entorno en tu shell. En PowerShell, usa `.venv\Scripts\Activate.ps1` en lugar de `source .venv/bin/activate`.

El límite selecciona los primeros cinco escenarios. Ejecuta el conjunto completo para ver las demás rutas de decisión. La creación de tickets se simula localmente.

#### Otras formas de ejecución

```bash
python src/agent_runner.py

python src/main.py
jupyter notebook notebooks/agentes_tool_calling.ipynb
```

---

### Qué vas a aprender

1. Usar la traza por caso para identificar qué etapa tomó la decisión y verificar la respuesta.

---

### Artefactos generados

Ejecuta el laboratorio en una copia de trabajo si quieres conservar los informes de referencia versionados. El script escribe en `data/` dentro del laboratorio.

`agent_runs.csv`, `agent_audit_log.jsonl`, `decision_summary.csv`, `retrieval_summary.csv`

Revisa la fuente de la decisión, el plan del modelo, las llamadas a herramientas y las coincidencias de recuperación. Las entradas son `cenarios.json`, `tool_registry.json` y `knowledge_base.json`, en el mismo directorio.

---

### Enlaces útiles

- [Artículo completo (PT-BR)](article/ARTICLE.md) · [Código fuente](src/agent_runner.py)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/agentes_tool_calling.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
