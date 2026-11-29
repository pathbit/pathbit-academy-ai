# ¿Qué debe cambiar cuando actualizas tu asistente?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE_LINKEDIN.en.md)

Un equipo de soporte actualiza una política y también pide al asistente los mismos campos en cada ticket. La política introduce hechos nuevos. El formato es un comportamiento que el equipo necesita evaluar. Distinguir ambos cambios ayuda a elegir un experimento útil.

En este laboratorio de Pathbit Academy, la recuperación aporta material de referencia al responder. Conviene comprobar si encuentra el fragmento vigente y si este respalda la respuesta. Un adaptador LoRA entrena pequeñas actualizaciones en capas seleccionadas y conserva los pesos del modelo base. Evalúa el comportamiento con casos separados y revisa si empeora en tareas que el modelo base ya resolvía.

El cuaderno compara generación base y RAG e incluye un ejemplo de entrenamiento con LoRA. Una arquitectura híbrida puede usar ambos cuando la tarea requiere referencias actuales y un comportamiento consistente. La calculadora de costes ilustra los supuestos del ejercicio. Usa tus datos y los costes de tu despliegue al comparar arquitecturas para producción.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE.es.md) · [Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara las mismas entradas con el modelo base y RAG. Evalúa el adaptador en casos separados. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/notebooks/rag_vs_finetuning.ipynb)

### Cómo comprobar el resultado

En “Confira o que muda em cada abordagem”, los documentos de RAG deben proceder del corpus, LoRA debe entrenar solo parte de los parámetros y los costes supuestos deben coincidir en el punto de equilibrio. Usa preguntas excluidas del entrenamiento para medir la calidad.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
