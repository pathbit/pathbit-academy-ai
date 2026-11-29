# pathbit-academy-ai

## 0008_llms_locais_ollama

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0008\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Inferencia local de LLM con Ollama

<a id="0008---inferencia-local-de-llm-con-ollama"></a>

<a id="0008--inferencia-local-de-llm-con-ollama"></a>

---

### Resumen

Sirve modelos de chat y embeddings por HTTP local. Mide los tiempos de respuesta, la tasa de generación, la selección de herramientas y la recuperación semántica.

---

### Tecnologías y Modelos Utilizados

- `Ollama`, `Docker Compose`, `qwen2.5:0.5b`, `qwen2.5:1.5b`, `llama3.2:1b`, `nomic-embed-text`

---

### Estructura del Artículo

- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Código del laboratorio.
- [`data/`](data/) - Datos de entrada del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="software-obligatorio"></a>

Instala [Python 3.13 o 3.14](https://www.python.org/downloads/). La máquina necesita wheels compatibles con su plataforma y arquitectura y acceso a Internet para instalar las dependencias.

Instala [Docker con Compose v2](https://docs.docker.com/compose/install/) para ejecutar los comandos de abajo. Como alternativa, inicia una [instalación nativa de Ollama](https://ollama.com/download) y ejecuta los mismos comandos `ollama pull` directamente en la máquina. Se necesita Internet para descargar inicialmente la imagen y los modelos.

#### Inicio rápido

Ejecuta los comandos desde la carpeta de este laboratorio.

El archivo Compose compartido enlaza Ollama a `127.0.0.1` y establece `OLLAMA_NO_CLOUD=1`. En una instalación nativa, configura esa opción antes de iniciar el servidor para desactivar las funciones en la nube. [Preguntas frecuentes de Ollama](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

docker compose up -d
docker exec pathbit-ollama ollama pull qwen2.5:0.5b
docker exec pathbit-ollama ollama pull qwen2.5:1.5b
docker exec pathbit-ollama ollama pull llama3.2:1b
docker exec pathbit-ollama ollama pull nomic-embed-text

python src/main.py --check
run_dir="$(mktemp -d)"
python src/ollama_lab.py --output-dir "$run_dir" --repeat 1 --attempts 3
```

Activa el entorno en tu shell. En PowerShell, usa `.venv\Scripts\Activate.ps1` en lugar de `source .venv/bin/activate`.

Ejecuta cuando terminen las descargas. Esta primera prueba usa menos repeticiones e intentos que el benchmark predeterminado.

#### Otras formas de ejecución

```bash
run_dir="$(mktemp -d)"
python src/ollama_lab.py --output-dir "$run_dir"
python src/ollama_lab.py --output-dir "$run_dir" --models qwen2.5:0.5b --base-url http://127.0.0.1:11434

python src/main.py
jupyter notebook notebooks/llms_locais_ollama.ipynb
```

Usa `--base-url` para conectar el script a otro servidor Ollama. Configura `OLLAMA_BASE_URL` antes de iniciar Jupyter para usar el mismo endpoint en el cuaderno.

---

### Qué vas a aprender

1. Distinguir la primera llamada de una ejecución con el modelo cargado e interpretar la latencia y la calidad.

---

### Artefactos generados

Los comandos guardan esta ejecución en el directorio temporal que crea `mktemp -d`. Usa un directorio nuevo para cada ejecución que quieras comparar. La carpeta `data/` del módulo conserva la ejecución de referencia.

`benchmark_resultados.csv`, `benchmark_resumo.csv`, `structured_output.csv`, `embedding_routes.csv`, `embedding_summary.csv`, `benchmark_relatorio.md`, `benchmark_comparativo.png`, `modelos_disponiveis.json`

El informe y el gráfico resumen los resultados por llamada. El inventario registra qué modelos ofrecía el servidor en ese momento.

---

### Enlaces útiles

- [Artículo completo (PT-BR)](article/ARTICLE.md) · [Código fuente](src/ollama_lab.py)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/llms_locais_ollama.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
