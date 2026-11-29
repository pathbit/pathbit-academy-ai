# Corregir la incompatibilidad entre Groq y HTTPX

[Português (Brasil)](SOLUCAO_ERRO_GROQ.md) · [English](SOLUCAO_ERRO_GROQ.en.md)

```text
TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
```

El error ocurre cuando un cliente todavía pasa `proxies` a HTTPX durante la inicialización. HTTPX 0.28 eliminó ese argumento. Las versiones actuales del SDK de Groq usan `proxy` para configurar un cliente HTTP personalizado. [Historial de HTTPX](https://github.com/encode/httpx/releases/tag/0.28.0) · [Configuración HTTP del SDK de Groq](https://github.com/groq/groq-python#configuring-the-http-client)

## Reinstala las dependencias del laboratorio

Usa la versión de Python indicada en el README del laboratorio y ejecuta los comandos en la carpeta que contiene su `requirements.txt`. La recomendación anterior de usar Groq 0.9.0 pertenece al historial. Usa las dependencias del laboratorio para una instalación nueva. [Descargar Python](https://www.python.org/downloads/) · [Distribución del SDK de Groq](https://pypi.org/project/groq/)

```bash
python3 -m venv .venv-groq
.venv-groq/bin/python -m pip install -r requirements.txt
.venv-groq/bin/python -m pip show groq httpx
.venv-groq/bin/python -m pip check
```

En Windows, usa `py -3` en el primer comando y `.venv-groq/Scripts/python.exe` en los demás. Para abrir Jupyter con ese entorno, ejecuta `.venv-groq/bin/python -m notebook` o, en Windows, `.venv-groq/Scripts/python.exe -m notebook`. Si actualizaste paquetes en el entorno activo, reinicia el kernel.

## Comprueba la creación del cliente

Ejecuta esta celda en el mismo kernel del laboratorio. El ejemplo solo crea y cierra el cliente con un valor ficticio. Para ejecutar inferencia, sigue la configuración del README del laboratorio.

```python
from importlib.metadata import version
from groq import Groq

with Groq(api_key="placeholder-for-local-check"):
    print(f"Groq {version('groq')} / HTTPX {version('httpx')}")
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
