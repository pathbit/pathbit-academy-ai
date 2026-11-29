# pathbit-academy-ai

## 0001_llm_x_lrm

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2025\
**ID del artículo:** 0001\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Modelos de lenguaje y modelos de razonamiento en producción

<a id="0001---modelos-de-lenguaje-y-modelos-de-razonamiento-en-producción"></a>

<a id="0001--modelos-de-lenguaje-y-modelos-de-razonamiento-en-producción"></a>

---

### Resumen

Compara un modelo directo y otro ajustado para razonar en tareas equivalentes y observa sus respuestas y tiempos.

---

### Tecnologías y Modelos Utilizados

- `Ollama`, `Groq`, `qwen2.5:0.5b`, `qwen2.5:1.5b`, `Jupyter`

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

Para la ruta local, inicia [Ollama](../0008_llms_locais_ollama/README.es.md) y descarga `qwen2.5:0.5b` y `qwen2.5:1.5b`. Para la nube, usa tu propia [clave de Groq](https://console.groq.com/keys) y consulta los [modelos activos](https://console.groq.com/docs/models).

#### Inicio rápido

Ejecuta los comandos en el directorio del laboratorio con una shell POSIX. En Windows, crea el entorno con `py -3 -m venv .venv` y usa `.venv/Scripts/python.exe`. Para configurar el proveedor local en PowerShell, ejecuta `$env:LAB_PROVIDER = "ollama"` antes de iniciar Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
LAB_PROVIDER=ollama .venv/bin/python src/main.py
```

---

### Qué vas a aprender

1. Relacionar el tipo de tarea con la elección del modelo e interpretar la latencia y la salida.

---

### Enlaces útiles

- [Artículo (PT-BR)](article/ARTICLE.md) · [Cuaderno ejecutable (portugués de Brasil)](notebooks/comparacao_llm_lrm.ipynb)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
