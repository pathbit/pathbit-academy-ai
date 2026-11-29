# Corrigir incompatibilidade entre Groq e HTTPX

[English](SOLUCAO_ERRO_GROQ.en.md) · [Español](SOLUCAO_ERRO_GROQ.es.md)

```text
TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
```

O erro ocorre ao criar um cliente que ainda passa `proxies` para HTTPX. A versão 0.28 do HTTPX removeu esse argumento. Nas versões atuais do SDK de Groq, a configuração explícita usa `proxy` no cliente HTTP. [Histórico do HTTPX](https://github.com/encode/httpx/releases/tag/0.28.0) · [Configuração HTTP do SDK Groq](https://github.com/groq/groq-python#configuring-the-http-client)

## Reinstale as dependências do laboratório

Use a versão de Python indicada no README do laboratório e rode os comandos na pasta que contém seu `requirements.txt`. A recomendação antiga de usar Groq 0.9.0 faz parte do histórico. As dependências do laboratório são a referência para uma nova instalação. [Baixar Python](https://www.python.org/downloads/) · [Distribuição do SDK Groq](https://pypi.org/project/groq/)

```bash
python3 -m venv .venv-groq
.venv-groq/bin/python -m pip install -r requirements.txt
.venv-groq/bin/python -m pip show groq httpx
.venv-groq/bin/python -m pip check
```

No Windows, use `py -3` no primeiro comando e `.venv-groq/Scripts/python.exe` nos demais. Para abrir o Jupyter com esse ambiente, execute `.venv-groq/bin/python -m notebook` ou, no Windows, `.venv-groq/Scripts/python.exe -m notebook`. Se atualizou pacotes no ambiente ativo, reinicie o kernel.

## Verifique a criação do cliente

Execute esta célula no mesmo kernel do laboratório. O exemplo apenas cria e fecha o cliente com um valor fictício. O teste de inferência exige a configuração indicada no README do laboratório.

```python
from importlib.metadata import version
from groq import Groq

with Groq(api_key="placeholder-for-local-check"):
    print(f"Groq {version('groq')} / HTTPX {version('httpx')}")
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
