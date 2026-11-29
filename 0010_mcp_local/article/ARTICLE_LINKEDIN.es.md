# Mide por separado el transporte MCP y la planificación del modelo

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.es.md)

Este laboratorio inicia un servidor MCP de herramientas como proceso hijo e intercambia mensajes mediante stdio. Descubre los esquemas y valida los argumentos elegidos antes de hacer una llamada.

Los registros de referencia muestran una mediana aislada de 0,99 ms en 50 llamadas stdio y tiempos separados para el planificador. Stdio evita abrir un puerto para el servidor de herramientas. El aislamiento, los permisos y la aprobación dependen del host.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Separa el coste de la llamada MCP del tiempo que consume el modelo. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/notebooks/mcp_local.ipynb)

### Cómo comprobar el resultado

La herramienta debe rechazar una prioridad inválida y un array JSON no debe convertirse en un plan. Estas pruebas verifican el contrato de entrada. Usa la opción 2 para observar el transporte por pipes.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
