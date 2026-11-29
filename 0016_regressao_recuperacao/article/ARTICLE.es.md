# Detecta regresiones de recuperación en RAG por grupo de consultas

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md)

Un cambio en la clasificación mejora la búsqueda de facturas y tutoriales. También desplaza el procedimiento de recuperación de claves de archivo fuera de los dos primeros resultados. Si el equipo solo consulta la media, verá una mejora y desplegará al candidato. Este laboratorio compara las mismas clasificaciones por grupo de consultas y muestra la regresión en la decisión de CI.

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Compara las mismas consultas

El [conjunto de referencia](../data/queries.json) indica el ID y el grupo de cada consulta y los documentos considerados relevantes. La [ejecución de referencia](../data/baseline.json) y la [candidata](../data/candidate.json) contienen los IDs de documentos ordenados para esas consultas. Una consulta ejecutada sin coincidencias lleva una lista vacía. Si falta una consulta completa en una ejecución, el evaluador rechaza la comparación incompleta.

Para aislar un cambio de clasificación, ejecuta ambas versiones con la misma instantánea del corpus y mantén fijos los juicios de relevancia. Si el cambio también afecta a la ingesta, usa juicios comparables entre versiones y diagnostica por separado los documentos ausentes y las posiciones bajas. Registra la versión de configuración que produjo cada clasificación.

## Calcula dos métricas con el mismo corte

- **Recall@k** mide la fracción de documentos relevantes que aparece entre los primeros `k` resultados. Si aparece uno de dos documentos relevantes, su valor es 0,5.
- **RR@k** calcula el inverso de la posición del primer documento relevante antes del corte. Si el primer acierto ocupa la segunda posición, vale 0,5. Si ninguno aparece, vale cero. **MRR@k** es la media de RR@k por consulta. [Recall@k](https://ir-measur.es/en/latest/measures.html#r) · [Rango recíproco](https://ir-measur.es/en/latest/measures.html#rr)

En `lost-keys`, la referencia coloca ambos documentos relevantes al principio. El candidato los sitúa en las posiciones tercera y cuarta. Con `k = 4`, ambas ejecuciones tienen recall de 1, mientras que el candidato obtiene un RR de 1/3. Juntas, las métricas muestran si aparecieron los documentos y en qué posición apareció el primero.

## Incluye al grupo crítico en la decisión

Con `k = 2`, ambas métricas globales suben de 0,50 a 0,75. En el grupo `urgent` caen de 1 a 0. Por defecto, la CLI informa `decision: hold` y permite inspeccionar el JSON. Con `--enforce`, esa decisión devuelve código de salida 1. Una entrada no válida devuelve código 2. El [inicio rápido](../README.es.md) reproduce los tres resultados.

Elige `k` según el límite del producto. Si el generador recibe como máximo dos fragmentos, medir solo `k = 10` ocultaría pérdidas en el contexto que realmente recibe. La media global del ejemplo da el mismo peso a cada consulta y el grupo urgente contiene una sola consulta. Para decidir un despliegue, reúne casos representativos por grupo, revisa los juicios de relevancia e investiga las diferencias por consulta.

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la media general con el grupo urgente en el mismo corte. [cuaderno](../notebooks/regressao_recuperacao.es.ipynb)

### Cómo comprobar el resultado

Con corte 2, la media sube de 0,50 a 0,75 y el grupo urgente cae a cero. Con `--enforce`, el comando debe terminar con código 1. Así se comprueba por qué la aprobación depende también del grupo crítico.

[Código de la prueba](../../tests/test_rag_labs.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_retrieval_
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
