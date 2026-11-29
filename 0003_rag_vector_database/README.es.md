# pathbit-academy-ai

## 0003_rag_vector_database

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2025\
**ID del artículo:** 0003\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Generación aumentada por recuperación con una base vectorial

<a id="0003---generación-aumentada-por-recuperación-con-una-base-vectorial"></a>

<a id="0003--generación-aumentada-por-recuperación-con-una-base-vectorial"></a>

---

### Resumen

Indexa documentos en Chroma, recupera fragmentos pertinentes y usa el contexto para generar una respuesta.

---

### Tecnologías y Modelos Utilizados

- `Chroma`, `sentence-transformers`, `Ollama`, `Groq`, `Jupyter`

---

### Estructura del Artículo

- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Código del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="requisitos-obligatorios"></a>

Instala [Python 3.13 o 3.14](https://www.python.org/downloads/) y los paquetes de `requirements.txt`. Usa una versión de Python con paquetes compatibles con tu sistema operativo y arquitectura.

Chroma se instala como dependencia de Python. La primera ejecución descarga pesos públicos para embeddings. Para generar respuestas localmente, inicia [Ollama](../0008_llms_locais_ollama/README.es.md) con `qwen2.5:0.5b`. La ruta de generación en la nube usa tu propia [clave de Groq](https://console.groq.com/keys).

#### Inicio rápido

Ejecuta los comandos en el directorio del laboratorio con una shell POSIX. En Windows, crea el entorno con `py -3 -m venv .venv` y usa `.venv/Scripts/python.exe`. Para configurar el proveedor local en PowerShell, ejecuta `$env:LAB_PROVIDER = "ollama"` antes de iniciar Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
LAB_PROVIDER=ollama .venv/bin/python src/main.py
```

---

### Qué vas a aprender

1. Separar los errores de recuperación de los errores de generación e inspeccionar los fragmentos usados para responder.

---

### Enlaces útiles

- [Artículo (PT-BR)](article/ARTICLE.md) · [Cuaderno ejecutable (portugués de Brasil)](notebooks/rag_vector_database.ipynb)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
