# Búsqueda híbrida para RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE_LINKEDIN.en.md)

Una consulta puede contener un identificador exacto y un concepto expresado de otro modo en el índice. RRF suma aportaciones según las posiciones de las listas léxica y vectorial. Así combina las listas sin calibrar sus escalas de puntuación.

En el laboratorio, la fusión mejora la cobertura léxica en la consulta sobre contraseña. Para RE42, el primer lugar sigue siendo pertinente, pero la cobertura baja de 1,0 a 0,5 frente a la búsqueda vectorial. Evalúa tanto el primer acierto como el resto de los resultados.

Compara búsqueda léxica, similitud del coseno y Reciprocal Rank Fusion con consultas etiquetadas. [Instrucciones y ejemplos ejecutables](https://github.com/pathbit/pathbit-academy-ai/tree/master/0012_busca_hibrida/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la recuperación del identificador exacto con dos y tres resultados. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/notebooks/busca_hibrida.es.ipynb)

### Cómo comprobar el resultado

La fusión mejora “redefinir senha”, pero con corte 2 puede recuperar menos documentos relevantes que la búsqueda vectorial para “protocolo RE42”. Con corte 3, la cobertura híbrida de este caso llega a 1. Compara ambas consultas antes de elegir el corte.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
