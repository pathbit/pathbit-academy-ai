# Agentes y llamadas a herramientas con modelos locales

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

En un flujo de soporte, un agente debe convertir una solicitud en una acción que la aplicación pueda inspeccionar antes de ejecutarla. Este laboratorio separa filtrado, planificación, ejecución de herramientas, recuperación y generación de la respuesta. Usa Qwen2.5-0.5B-Instruct para planificar y responder, y embeddings multilingües de MiniLM para el enrutamiento y la búsqueda.

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](../README.es.md)

## Aplica reglas simples antes del planificador

El laboratorio comienza con un filtro de palabras clave y detiene los casos bloqueados antes de planificar o llamar a herramientas. Ese ejemplo didáctico tiene falsos positivos y deja pasar algunas entradas. Para efectos reales, verifica la autorización y los argumentos por separado del modelo. Las reglas explícitas cubren intenciones previsibles. Las preguntas sobre facturas y cancelaciones van a la búsqueda de políticas, y los incidentes técnicos conocidos se dirigen a la herramienta simulada de tickets. Esos casos omiten el planificador generativo. El laboratorio todavía calcula una ruta por embeddings para compararla y genera una respuesta después de que responde la herramienta seleccionada. [Script del agente](../src/agent_runner.py)

![Selección previa al modelo](../assets/02.png)

## Compara el plan JSON con el enrutador por embeddings

Para las demás solicitudes, un prompt pide `tool`, `argument` y `reason`. El parser extrae un objeto y verifica que los tres valores sean cadenas. El enrutador por embeddings clasifica por separado las descripciones de herramientas según su similitud coseno con la solicitud. Si falla el parseo, se usa la herramienta mejor posicionada. Si el planificador discrepa del enrutador y la similitud de este alcanza 0,50, se usa la opción del enrutador. El umbral es una heurística del ejercicio. La similitud por sí sola no determina permisos ni expresa confianza calibrada.

## Ejecuta una herramienta local y redacta la respuesta

`buscar_politica` recupera la política más cercana en una base local. `criar_ticket` genera un identificador y una prioridad de ticket simulados. Las otras rutas usan la política de respuesta directa. El resultado de la herramienta se incorpora al generador de la respuesta final, así que conviene inspeccionar el resultado registrado por separado del texto que ve el usuario. El laboratorio puede ejecutarse en hardware local con los pesos y paquetes descargados. [Catálogo de herramientas](../data/tool_registry.json) · [Base de conocimientos](../data/knowledge_base.json)

## Inspecciona las decisiones y los límites operativos

Las salidas CSV y JSONL registran la fuente de la decisión, las opciones del planificador y el enrutador cuando se usan, la herramienta seleccionada y la respuesta. Los datos del ejercicio son sintéticos. Un sistema desplegado necesita control de acceso, minimización de datos y reglas de retención para los registros. Ejecuta todos los escenarios y compara memoria y tiempos en el hardware de destino. El laboratorio no establece un máximo de memoria. [Inicio rápido](../README.es.md) · [Inferencia local con Ollama](../../0008_llms_locais_ollama/article/ARTICLE.es.md) · [Artículo de investigación ReAct](https://arxiv.org/abs/2210.03629)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](../README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara una llamada aceptada con un caso bloqueado antes de la ejecución. [cuaderno (en portugués de Brasil)](../notebooks/agentes_tool_calling.ipynb)

### Cómo comprobar el resultado

Compara un pedido de duplicado de factura con un error de checkout. Las reglas eligen buscar una política y crear una incidencia, respectivamente. La prueba también rechaza un argumento de tipo incorrecto antes de llamar a una herramienta.

[Código de la prueba](../../tests/test_review_regressions.py) · [Dependencias de las pruebas](../../tests/requirements.txt)

Ejecuta desde la raíz del repositorio.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_agent_ -k test_planner_rejects
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
