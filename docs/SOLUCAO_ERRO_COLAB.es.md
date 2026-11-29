# Corregir errores de importación y dependencias en Google Colab

[Português (Brasil)](SOLUCAO_ERRO_COLAB.md) · [English](SOLUCAO_ERRO_COLAB.en.md)

## Error al importar `google.colab`

Si una celda con `from google.colab import userdata` devuelve `ModuleNotFoundError: No module named 'google'`, comprueba dónde se ejecuta el cuaderno. Esta importación pertenece al entorno de Colab. En Jupyter local, sigue el README del laboratorio para configurar la opción de inferencia. En Colab, selecciona un entorno alojado de Colab para usar los secretos del servicio. [Preguntas frecuentes de Colab](https://research.google.com/colaboratory/faq.html)

Algunos cuadernos de la colección inicializan la credencial en la primera celda. Si esa celda completó la configuración, salta una celda antigua que vuelva a leer la clave. Para la opción Groq Cloud, también puedes definir `GROQ_API_KEY` en el entorno de la sesión o usar la entrada oculta siguiente. [Consola de Groq](https://console.groq.com/keys)

```python
import os
from getpass import getpass

if not os.environ.get("GROQ_API_KEY"):
    api_key = getpass("Enter your Groq API key: ").strip()
    if not api_key:
        raise ValueError("GROQ_API_KEY is required for the Groq Cloud path.")
    os.environ["GROQ_API_KEY"] = api_key
    del api_key

print("GROQ_API_KEY is set for this session.")
```

## Conflicto de versiones de `tqdm`

En un entorno anterior, `tqdm 4.66.1` entraba en conflicto con `datasets 4.0.0` (requiere `tqdm>=4.66.3`) y `dataproc-spark-connect 0.8.3` (requiere `tqdm>=4.67`). Si encuentras ese mismo conflicto, sustituye la versión anterior en la celda de instalación. Ejecuta los comandos antes de importar los paquetes.

```ipython
%pip install --upgrade "tqdm>=4.67"
%pip check
```

Las comillas mantienen `>=` dentro del argumento de instalación. Si ya importaste un paquete, reinicia el entorno tras la instalación. Si `pip check` aún informa de un conflicto, compara las restricciones con las dependencias del laboratorio y vuelve a intentarlo en un entorno limpio. [Comando %pip de IPython](https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-pip) · [Sintaxis de requisitos de pip](https://pip.pypa.io/en/stable/reference/requirement-specifiers/)

Usa las versiones documentadas en el laboratorio. Para instalar desde un `requirements.txt`, haz que el archivo esté disponible en el sistema de archivos del entorno. [Catálogo y guías de laboratorio](../README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
