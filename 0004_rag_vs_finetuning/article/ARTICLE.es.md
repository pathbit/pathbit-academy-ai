# Cómo elegir entre RAG y ajuste fino

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Una política nueva cambia hechos. Un formato de respuesta uniforme cambia el comportamiento. Ambas necesidades pueden coexistir en la misma aplicación.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Elige la intervención según la necesidad

RAG recupera pruebas de un corpus al responder. Sirve para documentación cambiante o respuestas que deben citar su fuente. Gestiona versiones, permisos y eliminación de fragmentos obsoletos. Evalúa cobertura de recuperación, citas y respuestas.

El ajuste fino cambia el comportamiento aprendido. Puede mejorar el formato, el tono, una clasificación o una tarea especializada con ejemplos representativos. LoRA congela los pesos base y entrena actualizaciones de rango bajo en capas seleccionadas. QLoRA parte de una base cuantizada para entrenar el adaptador. Registra el modelo, los datos, la configuración y la evaluación. Conserva pruebas de capacidades generales para detectar regresiones.

Una solución híbrida puede recuperar hechos cambiantes y aplicar el adaptador a una tarea de salida uniforme. Evalúa ambas piezas y mide el coste de indexación, latencia, entrenamiento y operación. La calculadora del repositorio usa supuestos didácticos para comparar gastos.

## Compara tres rutas

Abre el cuaderno con la [guía](../README.es.md). Compara el modelo base y RAG con las mismas entradas e inspecciona las evidencias. Entrena el ejemplo LoRA y evalúalo con datos separados del entrenamiento. Ollama usa Qwen para las generaciones locales. La sección de entrenamiento usa el modelo de Hugging Face indicado en el cuaderno. Las cifras corresponden a una demostración.

[Artículo original de RAG](https://arxiv.org/abs/2005.11401) · [LoRA](https://arxiv.org/abs/2106.09685) · [QLoRA](https://arxiv.org/abs/2305.14314) · [Hugging Face PEFT](https://huggingface.co/docs/peft)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara las mismas entradas con el modelo base y RAG. Evalúa el adaptador en casos separados. [cuaderno (en portugués de Brasil)](../notebooks/rag_vs_finetuning.ipynb)

### Cómo comprobar el resultado

En “Confira o que muda em cada abordagem”, los documentos de RAG deben proceder del corpus, LoRA debe entrenar solo parte de los parámetros y los costes supuestos deben coincidir en el punto de equilibrio. Usa preguntas excluidas del entrenamiento para medir la calidad.

[Ejecuta las celdas con el inicio rápido del laboratorio](../README.es.md) · [Notebook](../notebooks/rag_vs_finetuning.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
