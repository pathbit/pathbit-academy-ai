# Cuando la búsqueda de RAG carece de evidencia suficiente

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.en.md)

Una consulta de reembolso requiere el procedimiento y el plazo. Dos fragmentos describen el procedimiento y dejan el plazo sin respaldo. El laboratorio usa etiquetas y un umbral para decidir si debe empezar la generación.

Subir el umbral de 0,60 a 0,80 evita una admisión indebida y admite una consulta menos. Una política archivada con buena puntuación aún requiere una regla de vigencia.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.es.md) · Encuentra el código, los datos y los comandos en el [laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la cobertura en los tres umbrales y examina la política archivada que aún pasa. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/notebooks/abstencao_por_evidencia.es.ipynb)

### Cómo comprobar el resultado

Con umbral 0,80, tres de los seis casos son aptos y una política archivada pasa indebidamente. Con 0,95, se rechazan todos y la tasa entre aptos queda indefinida. Observa el efecto sobre la cobertura y la validez de la evidencia.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
