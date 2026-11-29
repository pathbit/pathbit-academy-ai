# Ingeniería de prompts con una evaluación comparativa

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Un prompt convincente en una demostración puede producir respuestas mal formadas en producción. El laboratorio compara dos modelos locales con las mismas solicitudes de soporte para evaluar distintas instrucciones.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Mantén la tarea y cambia la instrucción

Qwen2.5 y FLAN-T5 usan una referencia, una plantilla estructurada, few-shot y una lista de verificación. El prompt estructurado pide resumen, prioridad y siguiente acción en tres líneas con nombres fijos. Un modelo puede incumplir una instrucción. Valida la salida antes de usarla como contrato. [Generación restringida por esquema en el laboratorio 0009](../../0009_saida_estruturada/article/ARTICLE.es.md)

## Informa las comprobaciones por separado

El benchmark mide formato, palabras clave, prioridad y similitud semántica con el resumen esperado. Compara las dimensiones y la media. La similitud no confirma hechos y una media alta puede ocultar prioridades erróneas. En la muestra publicada de dos casos por estrategia, Qwen con few-shot obtuvo 0,741 frente a 0,408 de la referencia. La prioridad acertó el 50 % en ese recorte. Usa más casos para medir rendimiento general.

## Repite la ejecución y examina los CSV

Sigue el [inicio rápido](../README.es.md) y abre `data/benchmark_resultados.csv` y `data/benchmark_resumo.csv`. Observa resultados individuales antes de mirar la media. Mantén modelo, datos, opciones de generación y parser al cambiar el prompt. Para un despliegue automatizado, añade criterios de aceptación explícitos y casos separados según el riesgo. [Pruebas de regresión en el laboratorio 0006](../../0006_llm_evals_regressao/article/ARTICLE.es.md)

[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) · [Estudio de FLAN](https://arxiv.org/abs/2210.11416) · [Informe de Qwen2.5](https://arxiv.org/abs/2412.15115)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Revisa los resultados por incidencia y comprueba dónde la media oculta errores de prioridad. [cuaderno (en portugués de Brasil)](../notebooks/prompt_engineering_avancado.ipynb)

### Cómo comprobar el resultado

Una respuesta con `resumo:` vacío seguido de `prioridade: alta` rellena dos de los tres campos. La puntuación de estructura debe ser 2/3 y la prioridad aún puede ser correcta. La prueba muestra por qué se miden por separado.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_prompt_structure
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
