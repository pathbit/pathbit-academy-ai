# ¿Mejoró el resultado de tu prompt o solo subió la media?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE_LINKEDIN.en.md)

Un asistente de tickets redacta un resumen claro y asigna la prioridad equivocada. Una puntuación compuesta puede subir si el resumen mejora. Para decidir el despliegue hacen falta las comprobaciones individuales además de la media.

El laboratorio de Pathbit Academy cruza Qwen2.5 y FLAN-T5 con cuatro estrategias de instrucciones. Comprueba por separado el formato, las palabras clave esperadas, la prioridad y la similitud semántica. En la muestra publicada de dos casos por estrategia, Qwen con ejemplos obtuvo 0,741 frente a 0,408 de la referencia en la métrica compuesta. Acertó la prioridad en uno de los dos casos. El resumen plausible y la mejor puntuación global aún dejan una clasificación errónea que investigar.

Usa el mismo conjunto de datos y las mismas opciones de generación con cada prompt, y lee el CSV por caso antes del informe agregado. Mantén una validación estricta en cualquier salida que tu sistema deba procesar. Usa más casos etiquetados para decidir si la mejora se mantiene con tus consultas.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE.es.md) · [Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Revisa los resultados por incidencia y comprueba dónde la media oculta errores de prioridad. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/notebooks/prompt_engineering_avancado.ipynb)

### Cómo comprobar el resultado

Una respuesta con `resumo:` vacío seguido de `prioridade: alta` rellena dos de los tres campos. La puntuación de estructura debe ser 2/3 y la prioridad aún puede ser correcta. La prueba muestra por qué se miden por separado.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
