# pathbit-academy-ai

## 0016_regressao_recuperacao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0016\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Regresiones de recuperación en RAG

<a id="0016---regresiones-de-recuperación-en-rag"></a>

<a id="0016--regresiones-de-recuperación-en-rag"></a>

---

### Resumen

Compara dos clasificaciones con los mismos juicios de relevancia. Observa cómo pueden mejorar Recall@k y MRR@k en la media aunque un grupo crítico pierda resultados.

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
python3 src/main.py --k 2
python3 src/main.py --k 4
```

Con `k = 2`, ambas métricas globales suben de 0,50 a 0,75 y la decisión es `hold`. Con `k = 4`, el recall del grupo urgente vuelve a 1 en el candidato, pero el primer acierto queda en la tercera posición. Ejecuta los siguientes comandos por separado para ver el código 1 por regresión y el código 2 por entrada no válida.

```bash
python3 src/main.py --k 2 --enforce
python3 src/main.py --k 0
```

Para consultar el código de salida justo después de cada comando, usa `echo $?` en Bash o Zsh y `$LASTEXITCODE` en PowerShell.

#### Cuaderno opcional

Para abrir el cuaderno, instala JupyterLab en un entorno virtual. El cuaderno ejecuta el mismo código que la CLI. Instalar JupyterLab requiere conexión. [Instalación de JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/regressao_recuperacao.es.ipynb
```

En Windows, usa `py -3` en el primer comando y `.venv/Scripts/python.exe` en los demás.

---

### Qué vas a aprender

1. Entender por qué una mejora global de recall puede coexistir con un caso crítico que bloquea la entrega.

---

### Artefactos generados

[`data/`](data/) · Usa las comprobaciones anteriores para interpretar los resultados.

---

### Enlaces útiles

- [Cuaderno opcional](notebooks/regressao_recuperacao.es.ipynb)
- [Artículo completo](article/ARTICLE.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
