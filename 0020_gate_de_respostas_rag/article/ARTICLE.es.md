# Control de publicación para respuestas RAG

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Un candidato responde rápido y sigue citando una política caducada. Otro responde una pregunta cuya fuente queda fuera del acceso del equipo. La evaluación debe bloquear esos casos y mostrar los resultados que faltan.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Etiqueta escenarios y decisiones

Declara si cada caso debe responder o abstenerse. Una respuesta debe citar todas las fuentes obligatorias dentro del conjunto permitido. El laboratorio compara decisiones e identificadores de revisión en salidas grabadas. Un resultado ausente hace fallar su caso.

## Usa el código de salida para detener la entrega

Los tres casos del laboratorio son obligatorios. El control termina con código 1 si alguno falla y con 2 si la entrada no es válida. Conserva los rótulos y la versión del corpus de cada ejecución. Evalúa el respaldo semántico por separado con las afirmaciones y sus pasajes.

## Abre el informe por el ID del caso

En `active-policy`, la versión candidata acertó la acción `answer` y citó `refund-v1`. El caso exige `refund-v2`. Una fuente permitida también sería insuficiente si faltara la revisión obligatoria. En `support-procedure`, `faq` puede complementar la respuesta siempre que aparezca `portal-guide`. Estos fallos llevan a investigar aspectos distintos de la candidata.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](../README.es.md)

El candidato predeterminado pasa 3 de 3. El segundo devuelve `hold`. El informe indica la revisión vencida, la decisión con fuente fuera de ámbito y el resultado ausente.

### Opción 2. Comprueba el caso aislado

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

[Código del laboratorio](../src/main.py) · [Pruebas automatizadas](../../tests/test_evidence_delivery.py) · [Cuaderno opcional](../notebooks/gate_de_respostas_rag.es.ipynb)

### Cómo comprobar el resultado

Prueba un candidato con un caso omitido y otro con un identificador duplicado. El primero bloquea la entrega por falta de evidencia. El segundo se rechaza como entrada inválida. Estos resultados verifican el contrato de decisión y fuentes.

## Referencias y continuación

[Capítulo anterior](../../0019_recuperacao_por_escopo/article/ARTICLE.es.md) · [Verificación de citas](../../0014_citacoes_verificaveis/article/ARTICLE.es.md) · [Continúa en el catálogo de la serie](../../README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
