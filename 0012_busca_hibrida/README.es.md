# pathbit-academy-ai

## 0012_busca_hibrida

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0012\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Búsqueda híbrida para RAG

<a id="0012---búsqueda-híbrida-para-rag"></a>

<a id="0012--búsqueda-híbrida-para-rag"></a>

---

### Resumen

Compara búsqueda léxica, similitud del coseno y Reciprocal Rank Fusion con consultas etiquetadas.

---

### Tecnologías y Modelos Utilizados

- `Python`, `Reciprocal Rank Fusion`, `JSON`, `JupyterLab`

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
python3 src/main.py --top 2
python3 src/main.py --top 3
```

Con `--top 2`, la fusión recupera ambos documentos pertinentes para `redefinir senha`. Para `protocolo RE42`, la fusión encuentra uno y la búsqueda vectorial encuentra ambos. Usa `--top 3` para examinar el efecto del corte.

#### Cuaderno

El cuaderno usa los mismos datos y la misma CLI. Para abrirlo con JupyterLab, crea un entorno virtual y usa el Python de ese entorno.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/busca_hibrida.es.ipynb
```

En Windows, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

---

### Qué vas a aprender

1. Usar el corte del ranking para entender cuándo ayuda la fusión y cuándo una búsqueda individual recupera más evidencias.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno (PT-BR)](notebooks/busca_hibrida.ipynb)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/busca_hibrida.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
