# Citas verificables en RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE_LINKEDIN.en.md)

Una cita de RAG tiene procedencia verificable cuando el ID está en el contexto enviado y el fragmento aparece en esa fuente. Ambas comprobaciones se pueden hacer sin llamar a un modelo.

El laboratorio acepta una cita literal, se abstiene ante una frase modificada y rechaza una fuente ausente. También incluye una cita real que intenta respaldar una promesa de cinco minutos. La procedencia se verifica y el plazo sigue necesitando evidencia.

Comprueba los IDs y las citas literales frente al contexto entregado y devuelve una abstención si falla alguna cita. [Instrucciones y ejemplos ejecutables](https://github.com/pathbit/pathbit-academy-ai/tree/master/0014_citacoes_verificaveis/README.es.md).

## Requisitos obligatorios

[Python 3.10+](https://www.python.org/downloads/)

[Instalación y configuración del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/README.es.md)

## Show-Me-The-Code

### Opción 1. Sigue la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/README.es.md)

### Opción 2. Reproduce el caso en una copia del laboratorio

Abre el cuaderno en una copia del repositorio para conservar los resultados de tu directorio de trabajo.

Compara una cita literal, una alterada y una referencia a una fuente ausente. [cuaderno](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/notebooks/citacoes_verificaveis.es.ipynb)

### Cómo comprobar el resultado

Cambia una palabra en la cita o usa un ID que quedó fuera del contexto. Ambos casos deben producir abstención. Una coincidencia literal confirma la fuente y el fragmento. El respaldo de la afirmación requiere una evaluación adicional.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
