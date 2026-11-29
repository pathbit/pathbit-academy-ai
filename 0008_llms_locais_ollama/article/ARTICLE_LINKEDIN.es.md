# Mide la inferencia local etapa por etapa

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.es.md)

El generador más rápido de la prueba de referencia no devolvió la respuesta completa en menos tiempo. La longitud de salida, la carga del modelo y el procesamiento del prompt influyen en la latencia total.

Usa Ollama en loopback para medir el primer fragmento visible, el tiempo total y los tokens por segundo. Tras descargar los modelos, el mismo laboratorio puede servir chat y embeddings de forma local.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara el tiempo hasta el primer token y la duración total en el mismo equipo. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/notebooks/llms_locais_ollama.ipynb)

### Cómo comprobar el resultado

El flujo simulado empieza con un evento vacío, entrega “OK” en dos partes e informa dos tokens en 200 ms de generación. El cliente debe medir 100 ms hasta el primer contenido, 400 ms en total y 10 tokens/s de generación. Cada métrica tiene una base distinta.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
