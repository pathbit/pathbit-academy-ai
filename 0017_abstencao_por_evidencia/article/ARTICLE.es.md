# Abstención en RAG cuando falta evidencia

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md)

Considera la pregunta «¿Dónde solicito un reembolso y cuál es el plazo?». Dos resultados con puntuaciones altas pueden describir el portal de soporte y dejar el plazo sin respuesta. Este laboratorio prueba una regla de cobertura que decide si la evidencia basta para iniciar la generación. Si falta una parte obligatoria, la aplicación puede pedir el dato, explicar la limitación o derivar la consulta a una persona.

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Define qué debe cubrir la consulta

El [conjunto de casos](../data/cases.json) configura una intención, `refund`, con dos aspectos obligatorios, `procedure` y `deadline`. Cada fragmento tiene etiquetas temáticas y una puntuación de recuperación simuladas en el archivo. La regla conserva los fragmentos que alcanzan el umbral, reúne los aspectos cubiertos y compara ese conjunto con los requisitos de la intención. Los fragmentos repetidos sobre el procedimiento cuentan una sola vez para `procedure` y dejan `deadline` sin cubrir.

El informe devuelve `eligible_to_answer` cuando aparecen todos los requisitos y `abstained` si falta evidencia o la intención queda fuera del alcance. Si falta evidencia, `missing_facets` identifica qué aspectos puede preguntar la interfaz. La práctica ejecuta la decisión previa a la generación. Tras generar una respuesta, la aplicación puede validar sus citas contra el contexto realmente enviado, como en el [laboratorio 0014](../../0014_citacoes_verificaveis/README.es.md).

## Mide el coste del umbral

Cada caso incluye un juicio independiente, `answerable`, que indica si los fragmentos disponibles respaldan una respuesta. Esta etiqueta se usa solo en la evaluación. La cobertura es la proporción de consultas aptas para generar. La tasa de admisiones indebidas divide los casos aptos sin respaldo entre todos los aptos. Cuando la regla los rechaza a todos, la tasa queda indefinida y el JSON usa `null`. La comparación aplica el razonamiento de riesgo y cobertura de la clasificación selectiva a una regla didáctica para RAG. [El-Yaniv y Wiener, 2010](https://jmlr.org/papers/v11/el-yaniv10a.html)

| Umbral de similitud | Aptos / consultas | Admisiones indebidas / aptos |
| --- | --- | --- |
| 0,60 | 4 / 6 | 2 / 4 |
| 0,80 | 3 / 6 | 1 / 3 |
| 0,95 | 0 / 6 | Indefinido |

## Investiga qué casos acepta aún la regla

El caso `weak-overlap` recupera un plazo de envío con una puntuación baja. Un umbral de 0,80 lo excluye. El caso `outdated-policy` recupera un plazo archivado, cubre ambos aspectos y supera ese mismo umbral. La puntuación de similitud indica cercanía a la consulta. Para verificar la vigencia y autoridad de la fuente se necesitan datos específicos.

Sigue el [inicio rápido](../README.es.md) para comparar umbrales. Para llevar la lógica a un producto, empieza con un conjunto representativo de preguntas etiquetadas y observa qué grupos quedan sin respuesta. Evalúa el umbral elegido con casos que no usaste para seleccionarlo. Repite la evaluación si cambia el recuperador o el corpus.

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la cobertura en los tres umbrales y examina la política archivada que aún pasa. [cuaderno](../notebooks/abstencao_por_evidencia.es.ipynb)

### Cómo comprobar el resultado

Con umbral 0,80, tres de los seis casos son aptos y una política archivada pasa indebidamente. Con 0,95, se rechazan todos y la tasa entre aptos queda indefinida. Observa el efecto sobre la cobertura y la validez de la evidencia.

[Código de la prueba](../../tests/test_rag_labs.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_abstention_threshold
```

Artículo siguiente · [Vigencia de la evidencia en RAG](../../0018_vigencia_de_evidencias/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
