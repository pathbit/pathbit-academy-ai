# Presupuesto de contexto para RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE_LINKEDIN.en.md)

Después de recuperar los documentos, el espacio disponible tiene que admitir el JSON completo. Los IDs, las fuentes, el texto, las comillas y los caracteres UTF-8 contribuyen al tamaño medido.

El laboratorio reserva 245 bytes e incluye dos fragmentos en 214 bytes. Un tercero se excluye por la cuota de fuente y un cuarto por tamaño. El informe registra ambos motivos. Usa el tokenizador de la aplicación para medir un presupuesto de tokens.

Selecciona fragmentos por pertinencia, limita cada fuente y comprueba el tamaño del JSON que se enviará. [Instrucciones y ejemplos ejecutables](https://github.com/pathbit/pathbit-academy-ai/tree/master/0013_orcamento_contexto/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Reduce el presupuesto y comprueba qué fuentes quedan fuera del JSON entregado. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/notebooks/orcamento_contexto.es.ipynb)

### Cómo comprobar el resultado

La prueba mide los bytes UTF-8 del JSON entregado y comprueba que un fragmento menor aún puede entrar después de omitir otro. Un límite inferior al tamaño de la estructura vacía debe rechazarse. Compara bytes al revisar el informe.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
