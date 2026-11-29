# Un reintento puede recuperar el ticket existente

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.es.md)

Si el cliente agota el tiempo de espera después de que se confirme un ticket, puede reintentar con la clave original. En el laboratorio, el ejecutor comprueba la aprobación guardada y escribe el ticket dentro de una transacción SQLite.

Una restricción de unicidad conserva un ticket por propuesta. Las rutas pendiente y rechazada dejan la base sin ticket. El inicio rápido muestra cómo comprobar los tres resultados.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Intenta ejecutar antes de aprobar y luego compara el identificador de dos intentos aprobados. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/notebooks/aprovacao_idempotencia.ipynb)

### Cómo comprobar el resultado

Una propuesta pendiente debe rechazarse. Tras la aprobación, las llamadas concurrentes con la misma clave devuelven la misma incidencia y SQLite contiene un solo registro. Así se comprueba el efecto idempotente además de la respuesta de la CLI.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
