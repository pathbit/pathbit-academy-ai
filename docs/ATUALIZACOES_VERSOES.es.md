# Historial de actualización de dependencias

[Português (Brasil)](ATUALIZACOES_VERSOES.md) · [English](ATUALIZACOES_VERSOES.en.md)

Este registro conserva la transición de versiones documentada en los primeros laboratorios. Para una instalación actual, usa el `requirements.txt` y el README del laboratorio.

| Paquete | Versión anterior | Versión registrada |
| --- | --- | --- |
| [Groq](https://pypi.org/project/groq/#history) | 0.9.0 | 0.32.0 |
| [Jupyter](https://pypi.org/project/jupyter/#history) | 1.0.0 | 1.1.1 |
| [IPython](https://pypi.org/project/ipython/#history) | 8.25.0 | 9.5.0 |

## Registro de la configuración anterior

```text
groq==0.32.0
jupyter==1.1.1
ipython==9.5.0
```

## Instala y comprueba las dependencias del laboratorio

Usa la versión de Python indicada en el README y ejecuta los comandos en la carpeta que contiene `requirements.txt`. [Descargar Python](https://www.python.org/downloads/)

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

En Windows, usa `py -3` en el primer comando y `.venv/Scripts/python.exe` en los demás. En Jupyter, selecciona o reinicia el kernel que usa ese entorno. En los laboratorios que incluyen los tres paquetes, ejecuta esta celda para comprobar las versiones visibles para el kernel.

```python
from importlib.metadata import version

for package in ("groq", "jupyter", "ipython"):
    print(f"{package}: {version(package)}")
```

Ejecuta el inicio rápido del laboratorio para comprobar que el entorno puede ejecutar el ejemplo. Para el error de inicialización del cliente de Groq, consulta la [guía de compatibilidad con HTTPX](SOLUCAO_ERRO_GROQ.es.md).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
