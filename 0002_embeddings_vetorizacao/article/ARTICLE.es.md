# Embeddings de texto, similitud vectorial y búsqueda

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Un embedding representa un texto con un vector numérico de longitud fija. Un modelo compatible proyecta consultas y documentos en un espacio común. Su posición permite recuperar paráfrasis sin coincidencias exactas. La tokenización, la agregación y la normalización influyen en el resultado. Las dimensiones individuales carecen de una interpretación humana fija.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Elige la representación y la similitud

Una bolsa de palabras o BM25 conserva indicios léxicos. Un codificador denso puede detectar significados relacionados. Para vectores no nulos, la similitud coseno divide el producto escalar por las dos normas y compara ángulos. Si los vectores están normalizados a norma L2 unitaria, el producto escalar coincide con el coseno. Respeta la métrica y los prefijos de consulta y documento que indique el modelo. Usa casos etiquetados para evaluar dimensiones, límite de entrada, idiomas y latencia.

Utiliza recuperación densa para proponer candidatos, recomendar contenido o alimentar un RAG. Para detectar duplicados, calibra el umbral y examina falsos positivos. Los identificadores exactos se benefician de búsqueda léxica. Compara un clasificador entrenado con ejemplos de incidencias revisados con una línea base de categoría más cercana.

## Inspecciona los vecinos

Sigue la [guía](../README.es.md). Codifica las oraciones de ejemplo, compara sus similitudes y observa cuáles quedan más cerca. Añade una paráfrasis con otras palabras y dos frases de aspecto parecido con intenciones distintas. Explica los aciertos y errores con el orden obtenido. Una proyección bidimensional puede distorsionar distancias del espacio original.

[Sentence-BERT](https://arxiv.org/abs/1908.10084) · [Documentación de Sentence Transformers](https://sbert.net/) · [E5](https://arxiv.org/abs/2212.03533)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la posición de una paráfrasis y un término exacto. [cuaderno (en portugués de Brasil)](../notebooks/embeddings_vetorizacao.ipynb)

### Cómo comprobar el resultado

En “Confira a representação e a busca”, una frase comparada consigo misma debe dar una similitud cercana a 1. La consulta devuelve tres documentos del corpus por puntuación descendente. Lee los fragmentos para comprobar si responden a la pregunta.

[Ejecuta las celdas con el inicio rápido del laboratorio](../README.es.md) · [Notebook](../notebooks/embeddings_vetorizacao.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
