# Modelos de lenguaje y modelos de razonamiento en producción

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Los modelos de lenguaje generan texto token a token. Los modelos de razonamiento son modelos de lenguaje entrenados o configurados para dedicar más cómputo a pasos intermedios en ciertas solicitudes. Ese cómputo puede mejorar tareas de varios pasos y también aumentar la latencia y el coste.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Selecciona métricas según la tarea

En clasificación de incidencias o extracción estructurada, mide campos exactos, cobertura y tiempo de respuesta. Para razonamiento en varios pasos, prepara casos con soluciones verificables, incluidos casos límite e instrucciones ambiguas. Evalúa la respuesta final y la evidencia disponible. El razonamiento intermedio, cuando el proveedor lo expone, requiere verificación independiente.

Usa las mismas entradas para todos los candidatos. Mide finalización, errores, percentiles de latencia y consumo. Si el proveedor permite ajustar el presupuesto de razonamiento, compara dos niveles. Envía las tareas sencillas a un modelo adecuado y rápido y reserva más cómputo para los casos que muestren mejoras en las pruebas.

## Ejecuta la comparación

Abre el cuaderno con la [guía](../README.es.md) y ejecuta las celdas en orden. Examina por separado la calidad de las respuestas, la latencia y el uso de tokens. La ruta Ollama usa modelos Qwen pequeños para verificar el flujo. Para comparar modelos de razonamiento en Groq, usa un modelo vigente disponible para tu cuenta y confirma su identificador antes de ejecutar celdas antiguas.

[API de razonamiento de Groq](https://console.groq.com/docs/reasoning) · [Retirada de modelos en Groq](https://console.groq.com/docs/deprecations) · [Informe de DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara latencia y calidad con las mismas entradas. [cuaderno (en portugués de Brasil)](../notebooks/comparacao_llm_lrm.ipynb)

### Cómo comprobar el resultado

En “Confira a comparação”, ambas configuraciones reciben la misma entrada. Cada una debe devolver texto y un tiempo positivo. Usa la respuesta esperada del escenario para evaluar la calidad por separado.

[Ejecuta las celdas con el inicio rápido del laboratorio](../README.es.md) · [Notebook](../notebooks/comparacao_llm_lrm.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
