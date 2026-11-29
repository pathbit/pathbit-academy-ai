# pathbit-academy-ai

## 0017_abstencao_por_evidencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0017\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Abstenção em RAG por falta de evidência

<a id="0017---abstenção-em-rag-por-falta-de-evidência"></a>

<a id="0017--abstenção-em-rag-por-falta-de-evidência"></a>

---

### Resumo

Decida se os trechos encontrados cobrem as partes obrigatórias de uma consulta. Compare a cobertura e as admissões indevidas para três limiares usando casos simulados.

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

Use Python 3.13 ou 3.14 para uma instalação nova. A CLI também é compatível com Python 3.10+. O laboratório usa a biblioteca padrão e roda offline. [Baixar Python](https://www.python.org/downloads/).

#### Início rápido

Na pasta deste laboratório, execute os comandos. No Windows, use `py -3` no lugar de `python3`.

```bash
python3 src/main.py --min-score 0.6
python3 src/main.py --min-score 0.8
python3 src/main.py --min-score 0.95
```

Em ordem, a política admite 4, 3 e 0 das 6 consultas. Procure `outdated-policy` no resultado de 0,80 para ver por que um limiar e a cobertura temática ainda deixam passar uma fonte antiga.

#### Notebook opcional

Para abrir o notebook, instale o JupyterLab em um ambiente virtual. O notebook executa o mesmo código da CLI. A instalação do JupyterLab requer conexão. [Instalação do JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/abstencao_por_evidencia.ipynb
```

No Windows, use `py -3` no primeiro comando e `.venv/Scripts/python.exe` nos demais.

---

### O que você vai aprender

1. Interpretar os sinais do diagnóstico e distinguir quando responder ou se abster.

---

### Links úteis

- [Notebook opcional](notebooks/abstencao_por_evidencia.ipynb)
- [Artigo completo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
