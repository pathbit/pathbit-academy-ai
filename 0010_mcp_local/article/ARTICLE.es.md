# Herramientas MCP locales con Ollama mediante stdio

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Model Context Protocol estandariza la interacción entre un host, sus clientes y servidores. Este laboratorio inicia un servidor MCP local de soporte como proceso hijo y pide a Ollama, conectado por separado mediante HTTP local, que seleccione una herramienta. Las acciones de soporte del ejemplo son simuladas.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](../README.es.md)

## Entiende las primitivas y los transportes

MCP usa JSON-RPC. Las herramientas exponen operaciones, los recursos ofrecen contexto identificado mediante URI y los prompts ofrecen plantillas reutilizables. El laboratorio usa herramientas. Tras inicializar la sesión, el cliente llama a `tools/list` para obtener el nombre, la descripción y el `inputSchema` de cada herramienta. Intercambia JSON-RPC delimitado por saltos de línea por stdin y stdout del proceso hijo. La especificación de 2025-11-25 también describe Streamable HTTP, sucesor del transporte HTTP+SSE anterior. Streamable HTTP puede usar SSE internamente. [Transportes de MCP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) · [Herramientas de MCP](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

## Valida el plan y los argumentos

El cliente agrega el catálogo descubierto al prompt de planificación y solicita a Ollama una estructura restringida por esquema. Valida esa estructura, comprueba el nombre seleccionado en el catálogo descubierto y valida los argumentos con el esquema de la herramienta antes de `call_tool`. El servidor de soporte ofrece `buscar_politica`, `criar_ticket` y `resumo_atendimento`. Además del catálogo descubierto, el planificador usa una enumeración fija y pistas sobre los argumentos. Amplía ambas al incorporar una herramienta. El laboratorio captura el resultado para que pueda examinarse por separado del plan. En un host desplegado, exige autorización para ejecutar un efecto y gestiona errores de las herramientas antes de usar el resultado. [Servidor de herramientas](../src/mcp_server.py) · [Script del laboratorio](../src/mcp_lab.py)

## Gestiona explícitamente el proceso hijo

Stdio no abre un puerto MCP. El proceso hijo se ejecuta con los permisos que le concede el host y puede acceder a archivos o red cuando esos permisos lo permiten. Gestiona su ciclo de vida y los límites de ejecución. Reserva stdout para mensajes del protocolo y envía los diagnósticos a stderr. Si desarrollas un servidor propio y se retrasa la salida, comprueba si el SDK vacía el búfer o si el proceso necesita E/S sin búfer. [SDK de MCP para Python](https://github.com/modelcontextprotocol/python-sdk)

## Separa las mediciones de tiempo y la calidad de decisión

La prueba aislada de 50 llamadas por stdio midió p50 de 0,99 ms, p95 de 1,53 ms y media de 1,08 ms. En el ejercicio completo, las medias de llamada MCP estuvieron entre 4,7 y 7,5 ms y las de planificación entre 1.764,4 y 2.213,3 ms. Las mediciones cubren trabajos diferentes. Los tres modelos alcanzaron 100 % de validez estructural en ese conjunto, mientras que el acierto al elegir la herramienta varió de 33,3 % a 83,3 %. [Mediciones stdio aisladas](../data/mcp_latencia_protocolo.json) · [Resultados de modelos y MCP](../data/mcp_resumo.csv)

El CSV por escenario registra las herramientas elegida y esperada, el resultado de la validación y los tiempos. Para reproducir todo el comportamiento, también hacen falta metadatos versionados del modelo y las entradas con una política de privacidad adecuada. Explora los dos informes de tiempo en el inicio rápido y prueba después cómo una decisión humana puede controlar un efecto persistente. [Inicio rápido](../README.es.md) · [Aprobación humana e idempotencia](../../0011_aprovacao_idempotencia/article/ARTICLE.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Separa el coste de la llamada MCP del tiempo que consume el modelo. [cuaderno (en portugués de Brasil)](../notebooks/mcp_local.ipynb)

### Cómo comprobar el resultado

La herramienta debe rechazar una prioridad inválida y un array JSON no debe convertirse en un plan. Estas pruebas verifican el contrato de entrada. Usa la opción 2 para observar el transporte por pipes.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_mcp_
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
