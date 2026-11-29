# Ingesta incremental en RAG con instantáneas y SQLite

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md)

Un asistente de soporte necesita encontrar el plazo vigente de reembolso. Si la fuente lo cambia de 14 a 30 días y el índice conserva ambas versiones, la búsqueda puede devolver texto obsoleto. El primer paso de este laboratorio crea un índice local. El segundo actualiza solo los documentos afectados y elimina el formulario retirado.

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Asigna una identidad estable a cada documento

Una [instantánea](../data/initial.json) contiene todos los documentos de un corpus y tiene una revisión creciente. Cada entrada lleva un `id` estable y su texto. El ID de `refund` permanece igual cuando cambia el plazo. La huella SHA-256 del texto en UTF-8 cambia e indica que se deben reconstruir sus fragmentos. La comparación distingue espacios y saltos de línea. Si normalizas el texto, aplica la misma regla en cada ingesta. [Documentación de hashlib](https://docs.python.org/3/library/hashlib.html)

El laboratorio usa una base de datos por corpus. La ausencia de un ID en una instantánea completa permite eliminar el documento. Marca `complete: true` solo después de confirmar que has recopilado todas las páginas de la fuente. Un conjunto parcial requiere otro contrato con cambios y eliminaciones explícitos. Usa revisiones crecientes de la fuente para que el índice pueda rechazar entregas atrasadas.

## Aplica la revisión en una transacción

El script abre una transacción de escritura con `BEGIN IMMEDIATE` antes de leer las huellas almacenadas. Las decisiones de insertar, sustituir o eliminar se toman dentro de la transacción que publica la nueva revisión. Una clave foránea con `ON DELETE CASCADE` elimina todos los fragmentos del documento retirado o actualizado. Después, el script divide los textos nuevos o modificados en párrafos y guarda sus fragmentos. Si falla una escritura, se revierten los cambios, incluida la actualización de la revisión. [Transacciones en SQLite](https://www.sqlite.org/lang_transaction.html) · [Claves foráneas en SQLite](https://www.sqlite.org/foreignkeys.html)

El [script](../src/main.py) rechaza una revisión anterior o una revisión reutilizada con distinto contenido. Volver a aplicar la misma revisión con las mismas huellas produce un informe sin escrituras de fragmentos. La comparación de instantáneas completas vuelve a calcular las huellas.

## Comprueba qué documentos cambiaron

Sigue el [inicio rápido](../README.es.md). La primera instantánea escribe cuatro fragmentos. La segunda escribe tres entre el nuevo documento `receipts` y el documento actualizado `refund`. Elimina `legacy-form` y conserva `opening-hours`. La tercera ejecución repite la segunda instantánea y registra `chunks_written: 0`. La revisión 2 termina con cuatro fragmentos en total, incluido el que se conservó.

En un índice real, registra las versiones del segmentador y del modelo de embeddings junto con la versión del texto. Si cambia alguno, vuelve a calcular los fragmentos o vectores afectados aunque el texto del documento sea idéntico. Este laboratorio guarda texto en SQLite. Si usas un índice vectorial externo, define cómo publicar una revisión coherente entre ambos almacenes y repetir una publicación interrumpida.

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Usa un índice desechable y repite la revisión para comprobar que se escriben cero fragmentos. [cuaderno](../notebooks/ingestao_incremental.es.ipynb)

### Cómo comprobar el resultado

Las dos instantáneas escriben 4 y 3 fragmentos. Reaplicar la segunda revisión escribe cero. Un fallo simulado de escritura debe conservar entera la revisión anterior. Comprueba los recuentos y el estado almacenado.

[Código de la prueba](../../tests/test_rag_labs.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_incremental_ingestion
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
