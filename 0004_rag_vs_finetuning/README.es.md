# pathbit-academy-ai

## 0004_rag_vs_finetuning

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2025\
**ID del artículo:** 0004\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Cómo elegir entre RAG y ajuste fino

<a id="0004---cómo-elegir-entre-rag-y-ajuste-fino"></a>

<a id="0004--cómo-elegir-entre-rag-y-ajuste-fino"></a>

---

### Resumen

Compara la recuperación de conocimiento y la adaptación mediante entrenamiento en el mismo laboratorio de RAG y fine-tuning.

---

### Tecnologías y Modelos Utilizados

- `Chroma`, `transformers`, `PEFT/LoRA`, `Ollama`, `Groq`, `Jupyter`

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

La primera ejecución descarga pesos y datos públicos. Para comparar generaciones locales, inicia [Ollama](../0008_llms_locais_ollama/README.es.md) con `qwen2.5:0.5b`. El cuaderno usa un modelo de Hugging Face para entrenar LoRA. La generación en la nube usa tu propia [clave de Groq](https://console.groq.com/keys).

#### Inicio rápido

Ejecuta los comandos en el directorio del laboratorio con una shell POSIX. En Windows, crea el entorno con `py -3 -m venv .venv` y usa `.venv/Scripts/python.exe`. Para configurar el proveedor local en PowerShell, ejecuta `$env:LAB_PROVIDER = "ollama"` antes de iniciar Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
LAB_PROVIDER=ollama .venv/bin/python src/main.py
```

---

### Qué vas a aprender

1. Decidir cuándo recuperar información actualizada, adaptar el comportamiento del modelo o combinar ambos enfoques.

---

### Enlaces útiles

- [Artículo (PT-BR)](article/ARTICLE.md) · [Cuaderno ejecutable (portugués de Brasil)](notebooks/rag_vs_finetuning.ipynb)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
