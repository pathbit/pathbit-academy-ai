# pathbit-academy-ai

## 0019_recuperacao_por_escopo

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0019\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Recuperación de evidencia por ámbito

<a id="0019---recuperación-de-evidencia-por-ámbito"></a>

---

### Resumen

Dos equipos usan el mismo catálogo. El mejor resultado pertenece al equipo equivocado. Si el fragmento llega al generador, ocultar su título en la interfaz ya es tarde.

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
python3 src/main.py --principal north-support
python3 src/main.py --principal south-support
python3 src/main.py --principal north-guest
```

`north-support` recibe `north-policy` y `north-guide`, aunque los fragmentos excluidos puntúan más. `south-support` recibe `south-policy`. `north-guest` recibe `no_evidence`.

#### Cómo comprobar el resultado

Prueba `--top 1`. El mejor fragmento autorizado debe seguir apareciendo. Aplicar el filtro después del corte podría perderlo. Comprueba que el invitado recibe una lista vacía.

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

#### Cuaderno opcional

El cuaderno usa la misma CLI y verifica cada resultado. Instala [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) en una `.venv` y abre el archivo enlazado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/recuperacao_por_escopo.es.ipynb
```

En PowerShell, usa `.venv/Scripts/python.exe`.

---

### Qué vas a aprender

1. Comparar los resultados de una consulta cuando cambia el contexto permitido.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/main.py) · [Cuaderno opcional](notebooks/recuperacao_por_escopo.es.ipynb) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
