# pathbit-academy-ai

## 0010_mcp_local

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0010\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Herramientas MCP locales con Ollama mediante stdio

<a id="0010---herramientas-mcp-locales-con-ollama-mediante-stdio"></a>

<a id="0010--herramientas-mcp-locales-con-ollama-mediante-stdio"></a>

---

### Resumen

Descubre un catálogo local de herramientas, valida el plan y sus argumentos y mide por separado la latencia de planificación y de las llamadas MCP.

---

### Tecnologías y Modelos Utilizados

- `MCP Python SDK`, `stdio`, `Ollama`, `jsonschema`, `Jupyter`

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

docker compose -f ../0008_llms_locais_ollama/docker-compose.yml up -d
docker exec pathbit-ollama ollama pull qwen2.5:0.5b
docker exec pathbit-ollama ollama pull qwen2.5:1.5b
docker exec pathbit-ollama ollama pull llama3.2:1b

python src/main.py --check
run_dir="$(mktemp -d)"
python src/mcp_lab.py --output-dir "$run_dir" --repeat 2
```

Activa el entorno en tu shell. En PowerShell, usa `.venv\Scripts\Activate.ps1` en lugar de `source .venv/bin/activate`.

El laboratorio ejecuta el servidor de soporte como proceso hijo. Mide 50 llamadas stdio de forma aislada y después registra la selección de herramientas y los tiempos de los escenarios con modelos.

#### Otras formas de ejecución

```bash
run_dir="$(mktemp -d)"
python src/mcp_lab.py --output-dir "$run_dir" --models qwen2.5:0.5b --base-url http://127.0.0.1:11434

python src/main.py
```

Usa `--base-url` para conectar el script a otro servidor Ollama. Configura `OLLAMA_BASE_URL` antes de iniciar Jupyter para usar el mismo endpoint en el cuaderno.

---

### Qué vas a aprender

1. Separar el descubrimiento, la validación de argumentos, la planificación y la ejecución de la herramienta.

---

### Artefactos generados

Los comandos guardan esta ejecución en el directorio temporal que crea `mktemp -d`. Usa un directorio nuevo para cada ejecución que quieras comparar. La carpeta `data/` del módulo conserva la ejecución de referencia.

`catalogo_tools.json`, `mcp_latencia_protocolo.json`, `mcp_resultados.csv`, `mcp_resumo.csv`, `mcp_relatorio.md`, `mcp_comparativo.png`

Compara el catálogo, las mediciones del protocolo, las decisiones detalladas y los resultados agregados. Los tiempos describen la ejecución de referencia.

---

### Enlaces útiles

- [Artículo completo (PT-BR)](article/ARTICLE.md) · [Código fuente](src/mcp_lab.py)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/mcp_local.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
