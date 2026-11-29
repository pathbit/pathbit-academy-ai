# pathbit-academy-ai

## 0020_gate_de_respostas_rag

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0020\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Control de publicación para respuestas RAG

<a id="0020---control-de-publicación-para-respuestas-rag"></a>

---

### Resumen

Un candidato responde rápido y sigue citando una política caducada. Otro responde una pregunta cuya fuente queda fuera del acceso del equipo. La evaluación debe bloquear esos casos y mostrar los resultados que faltan.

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
python3 src/main.py
```

Los casos de fallo siguientes devuelven el código 1 de forma intencionada.

```bash
python3 src/main.py --candidate data/candidate-hold.json
```

El candidato predeterminado pasa 3 de 3. El segundo devuelve `hold`. El informe indica la revisión vencida, la decisión con fuente fuera de ámbito y el resultado ausente.

#### Cómo comprobar el resultado

Prueba un candidato con un caso omitido y otro con un identificador duplicado. El primero bloquea la entrega por falta de evidencia. El segundo se rechaza como entrada inválida. Estos resultados verifican el contrato de decisión y fuentes.

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

#### Cuaderno opcional

El cuaderno usa la misma CLI y verifica cada resultado. Instala [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) en una `.venv` y abre el archivo enlazado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/gate_de_respostas_rag.es.ipynb
```

En PowerShell, usa `.venv/Scripts/python.exe`.

---

### Qué vas a aprender

1. Interpretar la decisión de publicación a partir de la evidencia por caso y la criticidad de la regresión.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/main.py) · [Cuaderno opcional](notebooks/gate_de_respostas_rag.es.ipynb) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
