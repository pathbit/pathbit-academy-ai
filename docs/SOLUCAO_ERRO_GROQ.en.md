# Fix Groq and HTTPX compatibility

[Português (Brasil)](SOLUCAO_ERRO_GROQ.md) · [Español](SOLUCAO_ERRO_GROQ.es.md)

```text
TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
```

This error occurs when a client still passes `proxies` to HTTPX during initialization. HTTPX 0.28 removed that argument. Current Groq SDK releases use `proxy` when configuring a custom HTTP client. [HTTPX changelog](https://github.com/encode/httpx/releases/tag/0.28.0) · [Groq SDK HTTP configuration](https://github.com/groq/groq-python#configuring-the-http-client)

## Reinstall the lab dependencies

Use the Python version listed in the lab README and run the commands in the folder containing its `requirements.txt`. The older recommendation to use Groq 0.9.0 belongs to the version history. Use the lab dependencies for a new installation. [Download Python](https://www.python.org/downloads/) · [Groq SDK distribution](https://pypi.org/project/groq/)

```bash
python3 -m venv .venv-groq
.venv-groq/bin/python -m pip install -r requirements.txt
.venv-groq/bin/python -m pip show groq httpx
.venv-groq/bin/python -m pip check
```

On Windows, use `py -3` in the first command and `.venv-groq/Scripts/python.exe` in the other commands. To launch Jupyter in the new environment, run `.venv-groq/bin/python -m notebook` or, on Windows, `.venv-groq/Scripts/python.exe -m notebook`. If you updated packages in the active environment, restart the kernel.

## Verify client initialization

Run this cell in the same kernel as the lab. It only creates and closes the client with a placeholder. Running inference requires the configuration in the lab README.

```python
from importlib.metadata import version
from groq import Groq

with Groq(api_key="placeholder-for-local-check"):
    print(f"Groq {version('groq')} / HTTPX {version('httpx')}")
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
