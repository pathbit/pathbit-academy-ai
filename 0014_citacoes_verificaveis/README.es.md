# pathbit-academy-ai

## 0014_citacoes_verificaveis

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0014\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Citas verificables en RAG

<a id="0014---citas-verificables-en-rag"></a>

<a id="0014--citas-verificables-en-rag"></a>

---

### Resumen

Comprueba los IDs y las citas literales frente al contexto entregado y devuelve una abstención si falla alguna cita.

---

### Tecnologías y Modelos Utilizados

- `Python`, `JSON`, `JupyterLab`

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
python3 src/main.py --case valid
python3 src/main.py --case altered-quote
python3 src/main.py --case unknown-source
python3 src/main.py --case unsupported-claim
```

Los cuatro casos cubren una cita verificada, un fragmento modificado, una fuente ausente y una afirmación sin respaldo semántico. El último pasa la comprobación literal. El artículo explica cómo difieren ambas verificaciones.

#### Usa el contexto del laboratorio 0013

```bash
python3 ../0013_orcamento_contexto/src/main.py --bytes 245 --output context-report.json
python3 src/main.py --context-report context-report.json
python3 ../0013_orcamento_contexto/src/main.py --bytes 16 --output context-report.json
python3 src/main.py --context-report context-report.json
```

La primera verificación devuelve `citations_verified`. Con el sobre vacío, la segunda devuelve `abstained` con `unknown_source`. Puedes eliminar `context-report.json` después del ejercicio.

#### Cuaderno

El cuaderno usa los mismos datos y la misma CLI. Para abrirlo con JupyterLab, crea un entorno virtual y usa el Python de ese entorno.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/citacoes_verificaveis.es.ipynb
```

En Windows, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

---

### Qué vas a aprender

1. Separar la comprobación literal del respaldo semántico y observar cuándo se abstiene el laboratorio.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno (PT-BR)](notebooks/citacoes_verificaveis.ipynb)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/citacoes_verificaveis.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
