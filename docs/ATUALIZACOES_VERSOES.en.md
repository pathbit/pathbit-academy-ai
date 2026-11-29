# Dependency version history

[Português (Brasil)](ATUALIZACOES_VERSOES.md) · [Español](ATUALIZACOES_VERSOES.es.md)

This record preserves the version transition documented in the early labs. For a current installation, use the lab’s `requirements.txt` and README.

| Package | Previous version | Recorded version |
| --- | --- | --- |
| [Groq](https://pypi.org/project/groq/#history) | 0.9.0 | 0.32.0 |
| [Jupyter](https://pypi.org/project/jupyter/#history) | 1.0.0 | 1.1.1 |
| [IPython](https://pypi.org/project/ipython/#history) | 8.25.0 | 9.5.0 |

## Previous configuration record

```text
groq==0.32.0
jupyter==1.1.1
ipython==9.5.0
```

## Install and check lab dependencies

Use the Python version listed in the README and run the commands in the folder containing `requirements.txt`. [Download Python](https://www.python.org/downloads/)

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

On Windows, use `py -3` in the first command and `.venv/Scripts/python.exe` in the other commands. In Jupyter, select or restart the kernel that uses this environment. In labs that include all three packages, run this cell to check the versions visible to the kernel.

```python
from importlib.metadata import version

for package in ("groq", "jupyter", "ipython"):
    print(f"{package}: {version(package)}")
```

Run the lab quick start to verify that the environment can execute the example. For the Groq client initialization error, see the [HTTPX compatibility guide](SOLUCAO_ERRO_GROQ.en.md).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
