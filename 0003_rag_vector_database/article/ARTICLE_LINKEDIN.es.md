# Una respuesta de RAG empieza por el fragmento que recupera el sistema

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE_LINKEDIN.en.md)

Un asistente de soporte recibe una consulta sobre el nuevo plazo de reembolso. La fuente se actualizó la semana pasada, pero el índice recupera un fragmento anterior. El generador recibe evidencia equivocada. Ajustar el prompt deja intacto ese problema en la recuperación.

Nuestro laboratorio de Chroma recorre la extracción de texto, la segmentación, la indexación y la búsqueda. Conserva metadatos de origen para examinar el fragmento que llegó al modelo. Un fragmento corto puede omitir una condición situada junto al plazo. El solapamiento puede conservarla y también devolver candidatos redundantes. Prueba dos tamaños de fragmento con el mismo corpus, modelo de embeddings y preguntas de prueba.

Evalúa por separado la búsqueda y la calidad de la respuesta. Genera una clasificación para consultas con una fuente esperada e incluye una pregunta sin evidencia en la colección. Examina los fragmentos recuperados antes de leer la respuesta final. Comprueba después que cada fuente citada se envió al generador y respalda la afirmación. Aplica los permisos antes de incorporar cualquier fragmento a la solicitud.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE.es.md) · [Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara los fragmentos recuperados para preguntas con y sin evidencia. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/notebooks/rag_vector_database.ipynb)

### Cómo comprobar el resultado

En “Confira a divisão e a recuperação”, dividir `ABCDEFGHIJ` con tamaño 5 y solapamiento 2 produce `ABCDE`, `DEFGH` y `GHIJ`. Un solapamiento igual al tamaño debe rechazarse. La consulta también comprueba el origen y el orden de ambos fragmentos.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
