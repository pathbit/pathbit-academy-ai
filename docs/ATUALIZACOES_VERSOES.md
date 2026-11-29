# Histórico de atualização de dependências

[English](ATUALIZACOES_VERSOES.en.md) · [Español](ATUALIZACOES_VERSOES.es.md)

Este registro preserva a transição de versões documentada nos primeiros laboratórios. Para uma instalação atual, use o `requirements.txt` e o README do laboratório.

| Pacote | Versão anterior | Versão registrada |
| --- | --- | --- |
| [Groq](https://pypi.org/project/groq/#history) | 0.9.0 | 0.32.0 |
| [Jupyter](https://pypi.org/project/jupyter/#history) | 1.0.0 | 1.1.1 |
| [IPython](https://pypi.org/project/ipython/#history) | 8.25.0 | 9.5.0 |

## Registro da configuração anterior

```text
groq==0.32.0
jupyter==1.1.1
ipython==9.5.0
```

## Instale e confira as dependências do laboratório

Use a versão de Python indicada pelo README e execute os comandos na pasta que contém o `requirements.txt`. [Baixar Python](https://www.python.org/downloads/)

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

No Windows, use `py -3` no primeiro comando e `.venv/Scripts/python.exe` nos demais. No Jupyter, selecione ou reinicie o kernel que usa esse ambiente. Nos laboratórios que incluem esses três pacotes, execute esta célula para verificar as versões que o kernel enxerga.

```python
from importlib.metadata import version

for package in ("groq", "jupyter", "ipython"):
    print(f"{package}: {version(package)}")
```

Rode o início rápido do laboratório para verificar se o ambiente executa o exemplo. Para o erro de criação de cliente Groq, siga o [guia de compatibilidade com HTTPX](SOLUCAO_ERRO_GROQ.md).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
