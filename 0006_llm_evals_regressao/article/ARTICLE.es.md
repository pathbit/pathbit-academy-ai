# Evaluaciones de LLM y controles de regresión

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

El candidato de publicación es una configuración completa que incluye el modelo, el prompt y los parámetros de generación. El laboratorio compara tres candidatos en los mismos casos de soporte. Las mejoras en consultas rutinarias pueden elevar el promedio mientras empeora una respuesta crítica sobre reembolsos o cancelaciones.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Crea un registro de candidatos

La referencia `qwen_generico` usa Qwen2.5-0.5B-Instruct con un prompt de texto libre. `qwen_estruturado` mantiene ese modelo y solicita un formato fijo. `flan_estruturado` prueba los mismos campos con FLAN-T5-small, un modelo de codificador y decodificador. La primera comparación aísla el cambio de prompt. El tercer candidato también cambia la familia del modelo. Registra la revisión exacta del modelo y el entorno de ejecución al comparar corridas independientes. [Registro y script de evaluación](../src/eval_runner.py)

## Etiqueta los casos antes de puntuarlos

Cada registro de `eval_dataset.csv` contiene una pregunta, el contexto de origen, una respuesta de referencia, términos requeridos, una categoría operativa y un nivel de riesgo. Usa casos ligados al comportamiento que quieres conservar, como el plazo de devolución y el estado del embalaje. La categoría y la criticidad permiten inspeccionar fallos específicos aunque suba la puntuación general. [Conjunto de datos](../data/eval_dataset.csv) · [Pruebas de comportamiento con CheckList](https://aclanthology.org/2020.acl-main.442/)

![Ilustración del riesgo de regresión](../assets/01.png)

## Combina tres mediciones

El script calcula el promedio de la similitud coseno con los embeddings de la respuesta de referencia, la cobertura de términos requeridos y una métrica de solapamiento con el contexto llamada `faithfulness`. La última calcula la proporción de tokens únicos de más de cuatro caracteres de la respuesta que también aparecen en el contexto. Una negación puede invertir el significado conservando casi todas las palabras, así que añade comprobaciones para decisiones y cifras que requieran valores exactos. Tras promediar las métricas, multiplica por 1,5 para `alta`, 1,0 para `media` y 0,8 para `baixa`. El resultado puede superar 1.

## Evalúa al candidato mejor posicionado antes de publicar

En cada caso, resta a la puntuación ponderada del candidato la puntuación ponderada de la referencia. Una diferencia inferior a −0,05 cuenta como regresión. El control de publicación comprueba el candidato con mayor puntuación. Su ganancia agregada debe alcanzar como mínimo 0,05 puntos ponderados y no puede haber regresiones de criticidad alta por debajo del umbral. La diferencia se expresa en puntos ponderados. Para evaluar la calidad absoluta, añade mínimos por categoría, casos inéditos y ejecuciones repetidas.

En los artefactos de referencia, `flan_estruturado` obtiene 1,357 y la referencia, 0,750. Las regresiones registradas corresponden a `qwen_estruturado`. El script actual filtra las regresiones por el candidato seleccionado. El informe conservado documenta la versión anterior del script. [Ranking de candidatos](../data/candidate_summary.csv) · [Informe de referencia](../data/relatorio_evals.md)

## Reproduce la evaluación

Ejecuta la prueba rápida de tres casos para comprobar el entorno y después usa el conjunto completo en una copia de trabajo. Revisa las respuestas por caso, el resumen por categoría, los casos críticos y las diferencias con la referencia antes de interpretar el control. El laboratorio siguiente pasa de evaluar respuestas a revisar decisiones sobre herramientas. [Inicio rápido](../README.es.md) · [Agentes y llamadas a herramientas](../../0007_agentes_tool_calling/article/ARTICLE.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Identifica un caso crítico que puede impedir la aprobación aunque mejore la media. [cuaderno (en portugués de Brasil)](../notebooks/llm_evals_regressao.ipynb)

### Cómo comprobar el resultado

La prueba mantiene la misma mejora media y cambia solo el candidato al que pertenece la regresión crítica. Si pertenece al candidato descartado, el ganador pasa. Si pertenece al ganador, el control bloquea la entrega.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_gate
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
