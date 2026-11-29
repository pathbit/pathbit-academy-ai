# Generación aumentada por recuperación con una base vectorial

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

La generación aumentada por recuperación (RAG) incorpora pasajes relevantes de un corpus externo en cada solicitud de generación. Las fuentes pueden mantenerse actualizadas y trazables si se gestionan inserciones, cambios y eliminaciones. La evidencia deficiente o ausente puede producir afirmaciones sin respaldo.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Sigue el recorrido de un documento

Extrae texto, divídelo en fragmentos coherentes, asigna identificadores estables y conserva los metadatos de origen. Calcula sus embeddings e indexa los vectores. Usa un modelo compatible para la consulta. Filtra los resultados por permisos y alcance antes de entregar evidencias útiles al generador.

La división de tamaño fijo sirve de referencia. La división recursiva aprovecha la estructura del documento y la semántica detecta cambios de tema. Ajusta longitud y solapamiento con consultas evaluadas. Un mayor solapamiento puede conservar contexto y aumentar almacenamiento, duplicados y tokens.

## Mide la recuperación por separado

Los vectores ayudan a encontrar paráfrasis y la búsqueda léxica ayuda con frases e identificadores exactos. Reciprocal Rank Fusion combina las posiciones de varias listas. Un reranker vuelve a puntuar un conjunto pequeño con coste de latencia. Un índice aproximado como HNSW intercambia cobertura, memoria y rapidez. Mide recall a una profundidad fija en consultas etiquetadas. Comprueba por separado el respaldo de las respuestas y la validez de las citas.

## Reproduce el flujo con Chroma

Sigue la [guía](../README.es.md), crea la colección local y prueba consultas con y sin evidencia relevante. Inspecciona los fragmentos recuperados antes de evaluar la respuesta generada. Para comparar dos tamaños de fragmento, conserva el mismo corpus, las consultas y el modelo de embeddings.

[Artículo original de RAG](https://arxiv.org/abs/2005.11401) · [Documentación de Chroma](https://docs.trychroma.com/) · [Artículo de RRF](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara los fragmentos recuperados para preguntas con y sin evidencia. [cuaderno (en portugués de Brasil)](../notebooks/rag_vector_database.ipynb)

### Cómo comprobar el resultado

En “Confira a divisão e a recuperação”, dividir `ABCDEFGHIJ` con tamaño 5 y solapamiento 2 produce `ABCDE`, `DEFGH` y `GHIJ`. Un solapamiento igual al tamaño debe rechazarse. La consulta también comprueba el origen y el orden de ambos fragmentos.

[Ejecuta las celdas con el inicio rápido del laboratorio](../README.es.md) · [Notebook](../notebooks/rag_vector_database.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
