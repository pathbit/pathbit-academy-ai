# ¿Cuándo compensa el cómputo extra de un modelo de razonamiento?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.en.md)

Un asistente que clasifica tickets y otro que contrasta una decisión con varias condiciones pueden afrontar cargas muy diferentes. La clasificación puede exigir campos precisos y una respuesta rápida. La decisión puede requerir más cómputo y un resultado final que puedas verificar.

En el primer laboratorio de Pathbit Academy, comparamos configuraciones de modelos de lenguaje con las mismas entradas. Los modelos de razonamiento son modelos de lenguaje con entrenamiento o configuración para usar cómputo adicional en algunas consultas. La pregunta práctica es qué aporta ese cómputo a una tarea concreta. Mide por separado la calidad de la respuesta, la latencia y el consumo de tokens. Incluye casos con resultados conocidos, solicitudes incompletas y casos límite.

La ruta local de Ollama ejecuta el cuaderno con modelos Qwen compactos. Para comparar un modelo de razonamiento específico, la ruta de Groq requiere un modelo compatible y disponible en tu cuenta. Si el proveedor expone un rastro de razonamiento, úsalo para diagnóstico y verifica la respuesta final con el resultado esperado.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE.es.md) · [Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara latencia y calidad con las mismas entradas. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/notebooks/comparacao_llm_lrm.ipynb)

### Cómo comprobar el resultado

En “Confira a comparação”, ambas configuraciones reciben la misma entrada. Cada una debe devolver texto y un tiempo positivo. Usa la respuesta esperada del escenario para evaluar la calidad por separado.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
