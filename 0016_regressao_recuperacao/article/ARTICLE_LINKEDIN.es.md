# Cuando la media de recuperación oculta una regresión

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.en.md)

Una clasificación nueva mejora tres consultas de rutina y deja la consulta urgente sin aciertos en los dos primeros resultados. Recall@2 y MRR@2 suben de 0,50 a 0,75 en la media, pero caen de 1 a 0 en el grupo urgente. La decisión del laboratorio tiene en cuenta ese grupo y detiene el despliegue.

El ejercicio usa dos listas ordenadas y los mismos juicios de relevancia. Sube el corte a cuatro y observa cómo se recupera el recall del grupo mientras el primer acierto sigue más abajo.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.es.md) · Encuentra el código, los datos y los comandos en el [laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la media general con el grupo urgente en el mismo corte. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/notebooks/regressao_recuperacao.es.ipynb)

### Cómo comprobar el resultado

Con corte 2, la media sube de 0,50 a 0,75 y el grupo urgente cae a cero. Con `--enforce`, el comando debe terminar con código 1. Así se comprueba por qué la aprobación depende también del grupo crítico.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
