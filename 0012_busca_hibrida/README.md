# pathbit-academy-ai

## 0012_busca_hibrida

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0012\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Busca híbrida em RAG

<a id="0012--busca-híbrida-em-rag"></a>

---

### Resumo

Compare busca lexical, similaridade de cosseno e Reciprocal Rank Fusion usando consultas rotuladas.

---

### Tecnologias e Modelos Utilizados

- `Python`, `Reciprocal Rank Fusion`, `JSON`, `JupyterLab`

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

Para a CLI, use Python 3.10+ com a biblioteca padrão. O laboratório roda offline, sem credenciais e sem baixar modelos. [Baixar Python](https://www.python.org/downloads/).

#### Início rápido

Na pasta deste laboratório, execute os comandos abaixo. No Windows, substitua `python3` por `py -3`.

```bash
python3 src/main.py --top 2
python3 src/main.py --top 3
```

Com `--top 2`, a fusão encontra os dois documentos pertinentes para `redefinir senha`. Para `protocolo RE42`, a fusão encontra um e a busca vetorial encontra dois. Use `--top 3` para investigar o efeito do corte.

#### Notebook

O notebook usa os mesmos dados e a mesma CLI. Para abrir com JupyterLab, crie um ambiente virtual e use a versão de Python desse ambiente.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/busca_hibrida.ipynb
```

No Windows, troque `.venv/bin/python` por `.venv\Scripts\python.exe`.

---

### O que você vai aprender

1. Usar o corte do ranking para entender quando a fusão ajuda e quando uma busca isolada recupera mais evidências.

---

### Links úteis

- [Notebook](notebooks/busca_hibrida.ipynb)
- [Artigo completo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Destaques em PDF](highlight/highlights_0012.pdf)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
