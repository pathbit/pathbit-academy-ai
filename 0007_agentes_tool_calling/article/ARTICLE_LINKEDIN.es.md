# Sigue la decisión sobre una herramienta antes de confiar en ella

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.es.md)

El agente de soporte del laboratorio puede elegir una herramienta mediante una regla, un plan JSON o un enrutador por embeddings. Un plan con campos bien formados todavía requiere comprobar la autorización antes de aplicar un efecto real.

El script captura por separado la fuente de la decisión, el resultado de la herramienta y la respuesta final. Los tickets son simulados, así que puedes inspeccionar el comportamiento sin cambiar un sistema externo.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara una llamada aceptada con un caso bloqueado antes de la ejecución. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/notebooks/agentes_tool_calling.ipynb)

### Cómo comprobar el resultado

Compara un pedido de duplicado de factura con un error de checkout. Las reglas eligen buscar una política y crear una incidencia, respectivamente. La prueba también rechaza un argumento de tipo incorrecto antes de llamar a una herramienta.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
