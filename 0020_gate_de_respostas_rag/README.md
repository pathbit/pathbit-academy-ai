# pathbit-academy-ai

## 0020_gate_de_respostas_rag

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0020\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Gate de release para respostas de RAG

<a id="0020---gate-de-release-para-respostas-de-rag"></a>

---

### Resumo

Um candidato responde rapidamente, mas ainda cita a política vencida. Outro responde usando uma fonte que a equipe não tem autorização para consultar. Uma avaliação de release precisa provar que essas respostas são barradas e que casos sem resultado também aparecem.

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
python3 src/main.py
```

Os casos de falha abaixo retornam código de saída 1 de propósito.

```bash
python3 src/main.py --candidate data/candidate-hold.json
```

O candidato padrão passa em 3 de 3. O segundo recebe `hold`. O relatório aponta a revisão vencida, a decisão indevida com fonte de outro escopo e um resultado ausente.

#### Como conferir o resultado

Exercite um candidato que omite um caso e outro com ID duplicado. O primeiro recebe `hold` por falta de prova. O segundo é recusado como entrada inválida. Nenhum desses resultados mede a qualidade linguística da resposta.

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

#### Notebook opcional

O notebook chama a mesma CLI e verifica a saída de cada caso. Instale [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) em uma `.venv` e abra o arquivo indicado.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/gate_de_respostas_rag.ipynb
```

No PowerShell use `.venv/Scripts/python.exe`.

---

### O que você vai aprender

1. Interpretar a decisão de release a partir das evidências de cada caso e da criticidade da regressão.

---

### Links úteis

- [Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/main.py) · [Notebook opcional](notebooks/gate_de_respostas_rag.ipynb) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
