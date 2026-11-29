# pathbit-academy-ai

## 0015_ingestao_incremental

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0015\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Ingesta incremental en RAG

<a id="0015---ingesta-incremental-en-rag"></a>

<a id="0015--ingesta-incremental-en-rag"></a>

---

### Resumen

Actualiza un índice de fragmentos en SQLite a partir de instantáneas completas. La primera ejecución carga el corpus. Las siguientes muestran los documentos insertados, sustituidos, eliminados y conservados.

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
python3 src/main.py --db index-demo.sqlite3
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
```

Empieza con un archivo `index-demo.sqlite3` nuevo. Las tres ejecuciones escriben 4, 3 y 0 fragmentos, respectivamente. La revisión 2 termina con cuatro fragmentos activos. Usa otro nombre de base de datos para repetir desde la revisión 1.

#### Cuaderno opcional

Para abrir el cuaderno, instala JupyterLab en un entorno virtual. El cuaderno ejecuta el mismo código que la CLI. Instalar JupyterLab requiere conexión. [Instalación de JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/ingestao_incremental.es.ipynb
```

En Windows, usa `py -3` en el primer comando y `.venv/Scripts/python.exe` en los demás.

---

### Qué vas a aprender

1. Comprobar que una actualización conserva las entradas intactas y refleja los cambios de origen.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno opcional](notebooks/ingestao_incremental.es.ipynb)
- [Artículo completo](article/ARTICLE.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
