# pathbit-academy-ai

## 0006_llm_evals_regressao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0006\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Evaluaciones de LLM y controles de regresión

<a id="0006---evaluaciones-de-llm-y-controles-de-regresión"></a>

<a id="0006--evaluaciones-de-llm-y-controles-de-regresión"></a>

---

### Resumen

Compara candidatos completos de modelo y prompt, inspecciona regresiones en casos críticos y aplica un control de publicación antes del despliegue.

---

### Tecnologías y Modelos Utilizados

- `Qwen/Qwen2.5-0.5B-Instruct`, `google/flan-t5-small`, `sentence-transformers`, `transformers`, `Jupyter`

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
python src/eval_runner.py --limit 3
```

Activa el entorno en tu shell. En PowerShell, usa `.venv\Scripts\Activate.ps1` en lugar de `source .venv/bin/activate`.

El límite selecciona tres casos para una prueba rápida. Usa el conjunto completo para interpretar el control de publicación. Mantén `qwen_generico` en la selección porque es la referencia.

#### Otras formas de ejecución

```bash
python src/eval_runner.py
python src/eval_runner.py --candidates 'qwen_generico,qwen_estruturado,flan_estruturado' --limit 3

python src/main.py
jupyter notebook notebooks/llm_evals_regressao.ipynb
```

---

### Qué vas a aprender

1. Distinguir una mejora global de una regresión crítica que bloquea una publicación.

---

### Artefactos generados

Ejecuta el laboratorio en una copia de trabajo si quieres conservar los informes de referencia versionados. El script escribe en `data/` dentro del laboratorio.

`geracoes_evals.csv`, `candidate_summary.csv`, `candidate_summary_by_category.csv`, `critical_cases.csv`, `regressoes_detectadas.csv`, `relatorio_evals.md`

Revisa respuestas y puntuaciones individuales, el ranking por candidato y categoría, los casos críticos, las regresiones y el informe de resultados.

---

### Enlaces útiles

- [Artículo completo (PT-BR)](article/ARTICLE.md) · [Código fuente](src/eval_runner.py)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/llm_evals_regressao.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
