# pathbit-academy-ai

## 0013_orcamento_contexto

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0013\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Presupuesto de contexto para RAG

<a id="0013---presupuesto-de-contexto-para-rag"></a>

<a id="0013--presupuesto-de-contexto-para-rag"></a>

---

### Resumen

Selecciona fragmentos por pertinencia, limita cada fuente y comprueba el tamaño del JSON que se enviará.

---

### Tecnologías y Modelos Utilizados

- `Python`, `JSON`, `UTF-8`, `JupyterLab`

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

La CLI usa Python 3.10+ y la biblioteca estándar. El laboratorio funciona sin conexión, credenciales ni descargas de modelos. [Descargar Python](https://www.python.org/downloads/).

#### Inicio rápido

Ejecuta estos comandos en la carpeta del laboratorio. En Windows, usa `py -3` en lugar de `python3`.

```bash
python3 src/main.py --bytes 245 --per-source 1
python3 src/main.py --bytes 120 --per-source 1
python3 src/main.py --bytes 245 --per-source 2
```

Con 245 bytes y una cuota de uno por fuente, `context` ocupa 214 bytes y contiene `refund-summary` y `refund-window`. Con 120 bytes solo cabe `refund-summary`. Con 245 bytes y una cuota de dos, `refund-summary` y `refund-history` caben en 211 bytes. Revisa `skipped` para distinguir la cuota de fuente del límite de bytes.

#### Cuaderno

El cuaderno usa los mismos datos y la misma CLI. Para abrirlo con JupyterLab, crea un entorno virtual y usa el Python de ese entorno.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/orcamento_contexto.es.ipynb
```

En Windows, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

---

### Qué vas a aprender

1. Distinguir los fragmentos omitidos por la cuota por fuente de los excluidos por el límite de bytes.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno (PT-BR)](notebooks/orcamento_contexto.ipynb)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/orcamento_contexto.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
