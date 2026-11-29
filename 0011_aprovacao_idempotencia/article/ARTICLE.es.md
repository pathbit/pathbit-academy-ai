# Aprobación humana e idempotencia en agentes

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

El laboratorio anterior seleccionaba y llamaba a herramientas MCP locales. Este ejemplo añade una decisión persistente a la creación de un ticket de soporte. Cada solicitud tiene un identificador que se mantiene en los reintentos. [Herramientas MCP locales](../../0010_mcp_local/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Separa propuesta, revisión y ejecución

| Paso | Actor | Datos registrados |
| --- | --- | --- |
| Propuesta | Automatización u operador | Identificador de solicitud, título del ticket y prioridad |
| Revisión | Operador | Aprobación o rechazo e identificador del operador |
| Ejecución | Cliente de la herramienta | Identificador del ticket asociado a la propuesta aprobada |

El ejecutor comprueba la decisión almacenada. Las propuestas pendientes y rechazadas quedan sin ticket. El mismo operador puede repetir la misma decisión y obtener el resultado conservado. Reusar la clave de propuesta con otro título o prioridad produce un error, y una decisión registrada no se puede cambiar mediante la CLI de demostración.

## Haz idempotente el efecto en la base

El cliente puede perder la respuesta después de que se confirme la transacción. En un reintento con el identificador original, el ejecutor lee la aprobación e inserta el ticket en la misma transacción SQLite. La restricción `UNIQUE` conserva un ticket por propuesta. `BEGIN IMMEDIATE` inicia la transacción de escritura antes de la comprobación. Dos procesos que comparten la base serializan las escrituras y el reintento devuelve el ticket guardado cuando obtiene su transacción. [Código fuente](../src/main.py) · [Transacciones de SQLite](https://www.sqlite.org/lang_transaction.html)

## Comprueba la negativa y el reintento

Usa el inicio rápido para intentar la ejecución mientras la propuesta está pendiente, aprobarla y ejecutar dos veces. Ambas llamadas correctas devuelven el mismo identificador `chamado`. Repite con otra clave y rechaza la propuesta para comprobar la negativa. El cuaderno opcional usa su propia base temporal. [Inicio rápido](../README.es.md) · [Cuaderno](../notebooks/aprovacao_idempotencia.ipynb)

## Acota la garantía al sistema que guarda el efecto

La transacción local cubre el ticket escrito en SQLite. Para un sistema externo de tickets, envía una clave de idempotencia que el destino admita y conserva la asociación con su respuesta. En un sistema desplegado, la identidad del operador debe venir de una sesión autenticada y los permisos para decidir requieren sus propios controles.

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Intenta ejecutar antes de aprobar y luego compara el identificador de dos intentos aprobados. [cuaderno (en portugués de Brasil)](../notebooks/aprovacao_idempotencia.ipynb)

### Cómo comprobar el resultado

Una propuesta pendiente debe rechazarse. Tras la aprobación, las llamadas concurrentes con la misma clave devuelven la misma incidencia y SQLite contiene un solo registro. Así se comprueba el efecto idempotente además de la respuesta de la CLI.

[Código de la prueba](../../tests/test_approval_lab.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_approval_lab.py
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
