# pathbit-academy-ai

## 0018_vigencia_de_evidencias

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0018\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Vigencia de la evidencia en RAG

<a id="0018---vigencia-de-la-evidencia-en-rag"></a>

---

### Resumen

Una política de devoluciones daba 14 días hasta junio. En julio, el plazo pasó a 30. Recuperar ambas versiones y pedir al modelo que elija deja en manos de la generación una regla que se puede resolver antes de construir el contexto.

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

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

#### Inicio rápido

Ejecuta desde la carpeta del laboratorio.

```bash
python3 src/main.py --as-of 2026-06-30
python3 src/main.py --as-of 2026-07-01
python3 src/main.py --as-of 2025-12-31
```

El 30 de junio devuelve `refund-v1`. El 1 de julio devuelve `refund-v2`. Una fecha anterior a las revisiones devuelve `evidence` vacío.

#### Cómo comprobar el resultado

La prueba mueve el fin de la primera revisión al 2 de julio. El selector debe terminar con código 2 y dejar vacía la salida estándar. Si necesitas precisión horaria, usa instantes con zona horaria y define cómo se obtiene la fecha de referencia.

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

#### Cuaderno opcional

El cuaderno usa la misma CLI y verifica cada resultado. Instala [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) en una `.venv` y abre el archivo enlazado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/vigencia_de_evidencias.es.ipynb
```

En PowerShell, usa `.venv/Scripts/python.exe`.

---

### Qué vas a aprender

1. Identificar un fragmento pertinente cuya vigencia expiró y observar la decisión del laboratorio.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/main.py) · [Cuaderno opcional](notebooks/vigencia_de_evidencias.es.ipynb) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
