# Salida estructurada con LLM locales

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Una respuesta que se pueda analizar como JSON aún puede omitir un campo requerido o elegir una herramienta de soporte equivocada. El laboratorio mide por separado el parseo, la conformidad con el esquema y la coincidencia con la respuesta esperada.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](../README.es.md)

## Compara tres modos de salida

El modo libre pide un formato en el prompt. El modo JSON solicita al entorno que restrinja la sintaxis mediante `format: "json"`. El modo de esquema envía en `format` un esquema de objeto con claves requeridas, tipos, enumeraciones y restricciones de propiedades extra cuando están disponibles. Por ejemplo, permite exigir que `tool` pertenezca a un conjunto conocido y que `confianca` sea numérico. Analiza y vuelve a validar la respuesta en el consumidor, incluso si la generación queda incompleta por tiempo o por tokens. [Documentación de salida estructurada](https://docs.ollama.com/capabilities/structured-outputs) · [JSON Schema 2020-12](https://json-schema.org/draft/2020-12)

## Entiende el muestreo guiado por gramática

En cada paso de decodificación, el entorno calcula logits para el vocabulario. La gramática admitida determina qué tokens son compatibles con el prefijo actual. Al enmascarar los otros logits, su probabilidad de selección pasa a cero. El JSON anidado puede necesitar un estado de análisis con pila y la compatibilidad con palabras clave de JSON Schema varía según el entorno. Así se restringen los formatos posibles. Una herramienta permitida puede seguir siendo la opción equivocada para la solicitud.

## Examina el benchmark de referencia

Las pruebas cubren selección de herramientas, extracción de productos y clasificación de incidentes en tres modelos compactos. El informe guardado contiene 18 filas por modo. El script puede reintentar tras errores de parseo o del esquema, así que 54 filas pueden representar más de 54 solicitudes HTTP. El parser puede quitar delimitadores de bloques de código.

| Modo | Parseo (%) | Esquema (%) | Acierto semántico (%) | Latencia media (ms) |
| --- | ---: | ---: | ---: | ---: |
| Texto libre | 0,0 | 0,0 | 0,0 | 3.007,7 |
| JSON | 88,9 | 0,0 | 0,0 | 1.158,3 |
| Esquema | 100,0 | 100,0 | 44,4 | 400,5 |

El modo de esquema logró 100 % de parseo y conformidad en este conjunto y solo 44,4 % de acierto semántico. El script vuelve a intentar una vez con otra temperatura tras un fallo de formato. Repetir la inferencia puede recuperar un fallo transitorio y añade coste. Define un comportamiento de fallo acotado antes de conectar la salida a una operación de escritura. [Resultados por modo](../data/structured_resumo.csv) · [Script del benchmark](../src/structured_lab.py)

## Valida en el límite del software

Con Pydantic v2, declara opciones con `Literal`, límites y validadores de campo en un `BaseModel`. Usa `model_json_schema()` para obtener el formato que envías al proveedor y `model_validate_json()` para comprobar la respuesta. Gestiona `ValidationError` y los fallos de transporte antes de usar el resultado. Las reglas de la aplicación siguen determinando si se puede aceptar una acción propuesta. El orden de las claves de un objeto JSON queda fuera del contrato. Si un entorno concreto muestra un cambio que depende del orden, mídelo en otro experimento. Prueba el coste de las enumeraciones grandes y del procesamiento de la gramática con configuraciones representativas. [Modelos de Pydantic](https://docs.pydantic.dev/latest/concepts/models/)

## Mide una referencia de enrutamiento por separado

Para un conjunto fijo de tres rutas, el laboratorio también obtiene embeddings de la solicitud y las descripciones con `nomic-embed-text` y elige la mayor similitud. La ejecución guardada registra seis rutas correctas, media de 12,97 ms, un valor central superior registrado como p50 de 13,61 ms y p95 de 17,22 ms. El nombre histórico System 1 contiene ese resultado por embeddings. No aporta un benchmark de modelos comerciales de decisión. La similitud por sí sola no expresa confianza calibrada y el enrutamiento cubre una tarea más estrecha que la extracción más generación de texto. Prueba la abstención y los umbrales con casos inéditos. [Artefacto de la referencia por embeddings](../data/system_one_comparativo.json) Para ejemplos con modelos de decisión tipada, consulta el [laboratorio 0021](../../0021_decisoes_tipadas/README.es.md).

Usa el inicio rápido para reproducir los tres modos de salida o abre el cuaderno. El próximo artículo conecta planes evaluados con herramientas validadas de forma explícita. [Inicio rápido](../README.es.md) · [MCP local](../../0010_mcp_local/article/ARTICLE.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la conformidad del JSON y el acierto de la decisión para las mismas entradas. [cuaderno (en portugués de Brasil)](../notebooks/saida_estruturada.ipynb)

### Cómo comprobar el resultado

La respuesta simulada devuelve 30 días para una frase que decía 10. Pasa el JSON Schema y falla en la evaluación semántica. La prueba confirma que el laboratorio reintenta por formato inválido y evalúa aparte el contenido.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_structured_output -k test_retry_accumulates
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
