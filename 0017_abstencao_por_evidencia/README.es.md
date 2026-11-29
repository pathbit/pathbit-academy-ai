# pathbit-academy-ai

## 0017_abstencao_por_evidencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0017\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Abstención en RAG cuando falta evidencia

<a id="0017---abstención-en-rag-cuando-falta-evidencia"></a>

<a id="0017--abstención-en-rag-cuando-falta-evidencia"></a>

---

### Resumen

Decide si los fragmentos encontrados cubren los aspectos obligatorios de una consulta. Compara la cobertura y las admisiones indebidas en tres umbrales con casos simulados.

---

### Tecnologías y Modelos Utilizados

- `Python`, `JSON`, `JupyterLab`

---

### Estructura del Artículo

- [Artículo completo](article/ARTICLE.es.md)
- [`src/`](src/) - Código del laboratorio.
- [`data/`](data/) - Datos de entrada del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="requisitos-obligatorios"></a>

Usa Python 3.13 o 3.14 para una instalación nueva. La CLI también admite Python 3.10+. El laboratorio usa la biblioteca estándar y funciona sin conexión. [Descargar Python](https://www.python.org/downloads/).

#### Inicio rápido

Ejecuta los comandos en la carpeta del laboratorio. En Windows, sustituye `python3` por `py -3`.

```bash
python3 src/main.py --min-score 0.6
python3 src/main.py --min-score 0.8
python3 src/main.py --min-score 0.95
```

Por orden, la regla admite 4, 3 y 0 de las 6 consultas. Busca `outdated-policy` en el resultado de 0,80 para ver cómo el umbral y la cobertura temática aún dejan pasar una fuente antigua.

#### Cuaderno opcional

Para abrir el cuaderno, instala JupyterLab en un entorno virtual. El cuaderno ejecuta el mismo código que la CLI. Instalar JupyterLab requiere conexión. [Instalación de JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/abstencao_por_evidencia.es.ipynb
```

En Windows, usa `py -3` en el primer comando y `.venv/Scripts/python.exe` en los demás.

---

### Qué vas a aprender

1. Interpretar las señales del diagnóstico y diferenciar cuándo responder o abstenerse.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno opcional](notebooks/abstencao_por_evidencia.es.ipynb)
- [Artículo completo](article/ARTICLE.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
