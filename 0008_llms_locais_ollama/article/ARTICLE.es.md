# Inferencia local de LLM con Ollama

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Ejecuta los modelos como un servicio HTTP local independiente y usa el benchmark de Python como cliente. Tras la primera descarga, el laboratorio puede inferir sin una API de modelos alojada. El tiempo de hardware, la energía y la operación siguen teniendo coste.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](../README.es.md)

## Inicia el servidor y conserva los pesos

El archivo Compose publica el puerto 11434 en `127.0.0.1`, activa `OLLAMA_NO_CLOUD=1` y monta `ollama-data` para conservar los modelos descargados. Configura la permanencia en memoria, el paralelismo y un límite de memoria del contenedor. Mantener el modelo cargado puede reducir recargas. En macOS, Docker Desktop ejecuta una máquina virtual Linux. Una instalación nativa de Ollama permite medir la GPU del equipo por separado. Registra la versión del servidor, los digests de los modelos, la configuración y el hardware al comparar dos ejecuciones. Las etiquetas y las versiones del entorno de ejecución pueden cambiar. [Archivo Compose](../docker-compose.yml) · [Preguntas frecuentes de Ollama](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features)

## Estima por separado la memoria de pesos y contexto

Ollama sirve y gestiona los artefactos de los modelos. GGUF es un formato que puede almacenar pesos cuantizados. FP16 usa dos bytes por peso, de modo que mil millones de parámetros FP16 requieren aproximadamente 2 GB antes de contar caché y sobrecarga del entorno. Las representaciones de menos bits reducen el tamaño de los pesos a cambio de una posible pérdida de calidad. También hacen falta activaciones y una caché KV. Una estimación simplificada de esta última es `2 × capas × cabezas KV × dimensión por cabeza × tokens de contexto × bytes por elemento × secuencias concurrentes`. La atención de consultas agrupadas puede usar menos cabezas KV que cabezas de consulta. Ajusta y mide `num_ctx` y la concurrencia en tu hardware.

En modelos densos con lotes pequeños, `ancho de banda de memoria ÷ tamaño de los pesos` aproxima la tasa de decodificación basada en el ancho de banda. Por ejemplo, 64 GB/s dividido entre 1,3 GB da unos 49 tokens/s en ese modelo simplificado. Las implementaciones reales también emplean tiempo en mover la caché, calcular y planificar trabajo. Usa las métricas del entorno para medirlo. [Cuantización y GGUF en llama.cpp](https://github.com/ggml-org/llama.cpp)

## Mide las etapas de una llamada HTTP

El script envía solicitudes a `/api/chat` y lee mensajes JSON delimitados por saltos de línea. Toma el primer fragmento con contenido como aproximación al tiempo hasta el primer token visible y usa la latencia total si no llega contenido. El tiempo completo también incluye la carga del modelo y el procesamiento del prompt. La tasa de decodificación es `eval_count / (eval_duration / 1e9)` porque la API informa la duración en nanosegundos. `num_predict` acota la generación. Compara las mediciones en frío y en caliente, y vigila la presión de memoria, la paginación y la reducción de frecuencia por temperatura. [Código del benchmark](../src/ollama_lab.py) · [API de chat de Ollama](https://docs.ollama.com/api/chat)

## Interpreta el benchmark guardado

| Modelo | TTFT media (ms) | Tiempo total medio (ms) | Tokens/s | Tokens generados medios |
| --- | ---: | ---: | ---: | ---: |
| `qwen2.5:0.5b` | 62,4 | 592,7 | 187,8 | 73,7 |
| `qwen2.5:1.5b` | 81,3 | 320,0 | 106,1 | 21,2 |
| `llama3.2:1b` | 47,5 | 436,1 | 89,0 | 33,3 |

Hubo 12 mediciones de chat por modelo. El Qwen más pequeño obtuvo la mayor tasa de generación, el Qwen más grande tuvo la menor latencia total y Llama el menor TTFT. Las longitudes de las respuestas difieren. En la prueba de planificación de cinco casos, cada Qwen eligió cinco veces la herramienta esperada y Llama falló el validador de la carga útil en los cinco casos. En esa prueba, el nombre histórico `json_valido` abarca más que la sintaxis JSON. [Resultados de chat](../data/benchmark_resumo.csv) · [Resultados de planificación](../data/structured_output.csv)

## Ejecuta y comprueba la recuperación local

`/api/embed` permite producir vectores desde el mismo servidor. El laboratorio usa `nomic-embed-text`, mide lotes de documentos y consultas y compara los vectores por similitud coseno. En la ejecución de referencia con ocho documentos indexados y vectores de 768 dimensiones, todas las consultas de prueba recuperaron primero el elemento esperado. El lote de documentos tomó 1.278,4 ms y el de consultas, 43,7 ms. Valida la recuperación en el idioma y corpus de destino y registra los límites de contexto del artefacto instalado. El tamaño en disco es distinto del pico de memoria residente. [Resultados de embeddings](../data/embedding_summary.csv) · [API de embeddings de Ollama](https://docs.ollama.com/api/embed)

Ejecuta el benchmark corto o abre el cuaderno para inspeccionar los resultados de referencia. Los laboratorios siguientes añaden un esquema a la inferencia y llaman a herramientas mediante MCP. [Inicio rápido](../README.es.md) · [Salida estructurada](../../0009_saida_estruturada/article/ARTICLE.es.md) · [MCP local](../../0010_mcp_local/article/ARTICLE.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara el tiempo hasta el primer token y la duración total en el mismo equipo. [cuaderno (en portugués de Brasil)](../notebooks/llms_locais_ollama.ipynb)

### Cómo comprobar el resultado

El flujo simulado empieza con un evento vacío, entrega “OK” en dos partes e informa dos tokens en 200 ms de generación. El cliente debe medir 100 ms hasta el primer contenido, 400 ms en total y 10 tokens/s de generación. Cada métrica tiene una base distinta.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_ollama_stream
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
