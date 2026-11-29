# pathbit-academy-ai

## 0005_prompt_engineering_avancado

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0005\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Ingeniería de prompts con una evaluación comparativa

<a id="0005---ingeniería-de-prompts-con-una-evaluación-comparativa"></a>

<a id="0005--ingeniería-de-prompts-con-una-evaluación-comparativa"></a>

---

### Resumen

Compara cuatro estrategias de instrucciones en los mismos casos y dos modelos para medir la mejora atribuible al prompt.

---

### Tecnologías y Modelos Utilizados

- `Qwen/Qwen2.5-0.5B-Instruct`, `google/flan-t5-small`, `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, `transformers`, `Jupyter`

---

### Estructura del Artículo

- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Código del laboratorio.
- [`data/`](data/) - Datos de entrada del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="requisitos-obligatorios"></a>

Instala [Python 3.13 o 3.14](https://www.python.org/downloads/) y los paquetes de `requirements.txt`. Usa una versión de Python con paquetes compatibles con tu sistema operativo y arquitectura.

La primera ejecución descarga los pesos públicos de Qwen, FLAN y el modelo de embeddings de Hugging Face. La inferencia y la evaluación son locales, y la CLI guarda CSV.

#### Inicio rápido

Ejecuta los comandos en el directorio del laboratorio con una shell POSIX. En Windows, crea el entorno con `py -3 -m venv .venv` y usa `.venv/Scripts/python.exe`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/prompt_benchmark.py --limit 2
```

#### Comprueba el resultado

Para cada modelo ejecutado, comprueba que el CSV de resultados incluya `base`, `estruturado`, `few_shot` y `checklist`. El informe de variaciones compara cada estrategia con `base`. Las puntuaciones pueden variar entre ejecuciones.

---

### Qué vas a aprender

1. Comparar estrategias de instrucciones y modelos con el mismo conjunto de datos.
2. Distinguir una respuesta semánticamente aceptable de una que funciona en el flujo previsto.
3. Interpretar la puntuación por caso y la variación absoluta y porcentual respecto a `base`.
4. Decidir cuándo conviene aclarar las instrucciones y cuándo el problema requiere recuperación o fine-tuning.

---

### Artefactos generados

- [`benchmark_case_breakdown.csv`](data/benchmark_case_breakdown.csv)
- [`benchmark_deltas.csv`](data/benchmark_deltas.csv)
- [`benchmark_relatorio.md`](data/benchmark_relatorio.md)
- [`benchmark_resultados.csv`](data/benchmark_resultados.csv)
- [`benchmark_resumo.csv`](data/benchmark_resumo.csv)

---

### Enlaces útiles

- [Artículo (PT-BR)](article/ARTICLE.md) · [Cuaderno ejecutable (portugués de Brasil)](notebooks/prompt_engineering_avancado.ipynb)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
