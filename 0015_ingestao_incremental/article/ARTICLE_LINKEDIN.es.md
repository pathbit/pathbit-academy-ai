# Documentos actualizados en RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.en.md)

El asistente encuentra un plazo antiguo porque la fuente cambió y el índice conservó ambas versiones. En este laboratorio cada documento tiene un ID estable y una huella del contenido indica qué se debe reconstruir. Las actualizaciones y eliminaciones se aplican en una transacción SQLite.

Carga la primera revisión, aplica la segunda y repite la segunda. El informe muestra cuatro, tres y cero escrituras de fragmentos. El formulario retirado y el plazo obsoleto salen del índice.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.es.md) · Encuentra el código, los datos y los comandos en el [laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Usa un índice desechable y repite la revisión para comprobar que se escriben cero fragmentos. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/notebooks/ingestao_incremental.es.ipynb)

### Cómo comprobar el resultado

Las dos instantáneas escriben 4 y 3 fragmentos. Reaplicar la segunda revisión escribe cero. Un fallo simulado de escritura debe conservar entera la revisión anterior. Comprueba los recuentos y el estado almacenado.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
