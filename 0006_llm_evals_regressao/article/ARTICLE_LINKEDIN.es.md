# Un control de publicación acompaña al ranking de modelos

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.es.md)

Un prompt nuevo puede elevar el promedio y aun así incumplir una regla crítica de reembolso. Compara los mismos casos, pondera el resultado por riesgo y revisa una a una las regresiones del candidato mejor evaluado.

El laboratorio conserva un caso en el que las regresiones correspondían a otro candidato. El control actualizado filtra por el candidato seleccionado antes de comprobar la ganancia y el umbral de los casos críticos.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Identifica un caso crítico que puede impedir la aprobación aunque mejore la media. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/notebooks/llm_evals_regressao.ipynb)

### Cómo comprobar el resultado

La prueba mantiene la misma mejora media y cambia solo el candidato al que pertenece la regresión crítica. Si pertenece al candidato descartado, el ganador pasa. Si pertenece al ganador, el control bloquea la entrega.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
