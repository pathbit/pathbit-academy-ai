# Vigencia de la evidencia en RAG

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Una política de devoluciones daba 14 días hasta junio. En julio, el plazo pasó a 30. Recuperar ambas versiones y pedir al modelo que elija deja en manos de la generación una regla que se puede resolver antes de construir el contexto.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Identifica la fuente y cada revisión

`source` identifica la política a lo largo del tiempo. `revision` identifica una versión que se puede citar. La fecha de referencia procede del caso de uso, como la fecha de compra, porque una consulta histórica puede requerir una versión retirada. La fecha de ingestión indica cuándo vio el documento el sistema.

## Convierte el cambio de vigencia en una prueba

Usa el intervalo `[valid_from, valid_until)`. El inicio está incluido y el fin queda excluido. El 1 de julio solo se aplica la revisión nueva. Un hueco devuelve ausencia de evidencia. El lote se invalida si hay revisiones superpuestas.

## La fecha de la pregunta determina el plazo

Imagina un caso de atención abierto el 30 de junio y revisado el 1 de julio. El laboratorio recibe la fecha a la que se refiere la pregunta. El 30 de junio, la revisión vigente aún dice 14 días. El 1 de julio dice 30. La fecha de entrada del documento en el índice es otro dato. Conserva la fecha de referencia y el ID de la revisión para reproducir por qué una respuesta citó ese plazo.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](../README.es.md)

El 30 de junio devuelve `refund-v1`. El 1 de julio devuelve `refund-v2`. Una fecha anterior a las revisiones devuelve `evidence` vacío.

### Opción 2. Comprueba el caso aislado

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

[Código del laboratorio](../src/main.py) · [Pruebas automatizadas](../../tests/test_evidence_delivery.py) · [Cuaderno opcional](../notebooks/vigencia_de_evidencias.es.ipynb)

### Cómo comprobar el resultado

La prueba mueve el fin de la primera revisión al 2 de julio. El selector debe terminar con código 2 y dejar vacía la salida estándar. Si necesitas precisión horaria, usa instantes con zona horaria y define cómo se obtiene la fecha de referencia.

## Referencias y continuación

[Capítulo anterior](../../0017_abstencao_por_evidencia/article/ARTICLE.es.md) · [Python datetime](https://docs.python.org/3/library/datetime.html#datetime.date.fromisoformat) · [Continúa en el catálogo de la serie](../../README.es.md)

Artículo siguiente · [Recuperación de evidencia por ámbito](../../0019_recuperacao_por_escopo/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
