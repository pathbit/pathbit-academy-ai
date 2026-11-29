# pathbit-academy-ai

## 0019_recuperacao_por_escopo

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0019\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Recuperação de evidências por escopo

<a id="0019---recuperação-de-evidências-por-escopo"></a>

---

### Resumo

Duas equipes usam o mesmo catálogo. O documento que melhor coincide com a consulta pertence à equipe errada. Se o sistema encaminhar esse trecho ao gerador, ocultar o título na interface já será tarde.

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
python3 src/main.py --principal north-support
python3 src/main.py --principal south-support
python3 src/main.py --principal north-guest
```

`north-support` recebe `north-policy` e `north-guide`, apesar das notas maiores dos trechos proibidos. `south-support` recebe `south-policy`. `north-guest` recebe `no_evidence`.

#### Como conferir o resultado

Reduza para `--top 1`. O primeiro trecho autorizado ainda precisa aparecer. Um filtro aplicado depois do corte poderia perder esse resultado. Confira também que a saída do convidado contém uma lista vazia.

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

#### Notebook opcional

O notebook chama a mesma CLI e verifica a saída de cada caso. Instale [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) em uma `.venv` e abra o arquivo indicado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/recuperacao_por_escopo.ipynb
```

No PowerShell use `.venv/Scripts/python.exe`.

---

### O que você vai aprender

1. Comparar os resultados de uma consulta quando o contexto permitido muda.

---

### Links úteis

- [Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/main.py) · [Notebook opcional](notebooks/recuperacao_por_escopo.ipynb) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
