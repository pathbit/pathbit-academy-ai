# Un JSON con forma correcta puede ocultar una mala decisión

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.es.md)

Nuestro benchmark de tres modos separa parseo, conformidad con el esquema y acierto semántico. La salida limitada por esquema alcanzó 100 % de conformidad estructural y 44,4 % de acierto semántico en el conjunto de referencia.

Valida la salida en el consumidor y comprueba el acierto de negocio con datos etiquetados. El laboratorio también compara un enrutador por embeddings para los casos que eligen entre pocas etiquetas.

[Inicio rápido](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.es.md) · [Artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE.es.md)

## Requisitos obligatorios

[Python 3.13 o 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara la conformidad del JSON y el acierto de la decisión para las mismas entradas. [cuaderno (en portugués de Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/notebooks/saida_estruturada.ipynb)

### Cómo comprobar el resultado

La respuesta simulada devuelve 30 días para una frase que decía 10. Pasa el JSON Schema y falla en la evaluación semántica. La prueba confirma que el laboratorio reintenta por formato inválido y evalúa aparte el contenido.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
