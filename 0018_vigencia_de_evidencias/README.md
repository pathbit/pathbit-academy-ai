# pathbit-academy-ai

## 0018_vigencia_de_evidencias

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0018\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Vigência das evidências em RAG

<a id="0018---vigência-das-evidências-em-rag"></a>

---

### Resumo

Uma política de estorno dizia 14 dias até junho. Em julho, o prazo passou a 30. Recuperar os dois textos e pedir ao modelo que escolha transfere a regra de vigência para o lugar errado. O laboratório resolve a versão antes de montar o contexto.

---

### Tecnologias e Modelos Utilizados

- `Python`, `JSON`, `JupyterLab`

---

### Estrutura do Artigo

- [Artigo completo](article/ARTICLE.md)
- [`src/`](src/) - Código do exercício.
- [`data/`](data/) - Dados usados no exercício.
- [`notebooks/`](notebooks/) - Notebook interativo.

---

### Como Executar

#### Pré-requisitos

<a id="pré-requisitos-obrigatórios"></a>

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

#### Início rápido

Na pasta do laboratório, execute.

```bash
python3 src/main.py --as-of 2026-06-30
python3 src/main.py --as-of 2026-07-01
python3 src/main.py --as-of 2025-12-31
```

Em 30 de junho aparece `refund-v1`. Em 1º de julho aparece `refund-v2`. Antes do início das revisões, `evidence` fica vazio.

#### Como conferir o resultado

O teste muda o fim da primeira revisão para 2 de julho. O seletor deve devolver código 2 e deixar a saída padrão vazia. Em um serviço com precisão de horas, troque o contrato de datas por instantes com fuso horário e defina como interpretar a data de referência.

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

#### Notebook opcional

O notebook chama a mesma CLI e verifica a saída de cada caso. Instale [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) em uma `.venv` e abra o arquivo indicado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/vigencia_de_evidencias.ipynb
```

No PowerShell use `.venv/Scripts/python.exe`.

---

### O que você vai aprender

1. Identificar um trecho pertinente cuja vigência já expirou e observar a decisão do laboratório.

---

### Links úteis

- [Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/main.py) · [Notebook opcional](notebooks/vigencia_de_evidencias.ipynb) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
