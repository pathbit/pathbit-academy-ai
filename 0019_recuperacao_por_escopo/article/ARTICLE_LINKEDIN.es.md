# Recuperación de evidencia por ámbito

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.es.md)

Dos equipos usan el mismo catálogo. El mejor resultado pertenece al equipo equivocado. Si el fragmento llega al generador, ocultar su título en la interfaz ya es tarde.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Filtra antes de ordenar y limitar

Cada fragmento del laboratorio tiene un inquilino y un grupo. Un contexto de identidad sintético especifica los grupos autorizados. La recuperación comprueba ambos atributos, descarta los fragmentos sin metadatos de acceso y ordena por puntuación. Una puntuación alta no da acceso a un fragmento fuera de ámbito.

## Examina qué cruza el límite

El informe solo incluye fragmentos autorizados. En producción, deriva la identidad de una sesión verificada, aplica el filtro al consultar el índice y respeta el ámbito en la caché y la telemetría. `--principal` selecciona identidades sintéticas en un programa local.

## La puntuación ordena las fuentes ya autorizadas

Para `north-support`, los elementos con 0,99 y 0,98 se excluyen por motivos distintos. El primero pertenece a la organización `south` y el segundo a finanzas de su propia organización. También se excluye el elemento sin grupo. Solo entonces 0,73 y 0,63 determinan el orden. Si el sistema toma los dos primeros resultados antes de filtrar, ambos elementos permitidos quedan fuera.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/README.es.md)

`north-support` recibe `north-policy` y `north-guide`, aunque los fragmentos excluidos puntúan más. `south-support` recibe `south-policy`. `north-guest` recibe `no_evidence`.

### Opción 2. Comprueba el caso aislado

Ejecuta esta prueba desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

[Pruebas automatizadas](https://github.com/pathbit/pathbit-academy-ai/blob/master/tests/test_evidence_delivery.py)

### Cómo comprobar el resultado

Prueba `--top 1`. El mejor fragmento autorizado debe seguir apareciendo. Aplicar el filtro después del corte podría perderlo. Comprueba que el invitado recibe una lista vacía.

[Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
