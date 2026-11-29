# Qué aportan los embeddings de texto a tu buscador

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE_LINKEDIN.en.md)

Un cliente pide que le «devuelvan el dinero» y la página de soporte dice «política de reembolsos». Un modelo de embeddings puede acercar ambas frases en el espacio vectorial. El buscador puede aprovechar esa proximidad para recuperar una página útil aunque las palabras sean distintas.

Este laboratorio de Pathbit Academy sigue el texto a través de la tokenización, la codificación, el pooling y la comparación vectorial. Con vectores distintos de cero, la similitud coseno compara la dirección teniendo en cuenta la longitud de los vectores. El modelo y sus convenciones de entrada influyen en qué textos quedan próximos. Un código exacto de producto sirve para probar la búsqueda léxica y una paráfrasis permite comprobar la búsqueda densa.

Ejecuta el cuaderno, añade una paráfrasis en un idioma que usen tus usuarios y compara sus vecinos con los resultados esperados. Incluye una frase que comparta palabras con la consulta y tenga otro sentido. Comprueba ambos ejemplos antes de elegir un modelo o un umbral para detectar duplicados. Lee la proyección bidimensional como una ilustración del espacio vectorial original.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE.es.md) · [Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la posición de una paráfrasis y un término exacto. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/notebooks/embeddings_vetorizacao.ipynb)

### Cómo comprobar el resultado

En “Confira a representação e a busca”, una frase comparada consigo misma debe dar una similitud cercana a 1. La consulta devuelve tres documentos del corpus por puntuación descendente. Lee los fragmentos para comprobar si responden a la pregunta.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
