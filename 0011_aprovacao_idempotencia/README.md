# pathbit-academy-ai

## 0011_aprovacao_idempotencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0011\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Aprovação humana e idempotência em agentes

<a id="0011--aprovação-humana-e-idempotência-em-agentes"></a>

---

### Resumo

O laboratório estende o [exemplo de ferramentas MCP](../0010_mcp_local/article/ARTICLE.md). Uma automação pode propor um chamado de suporte. O operador registra a decisão, e o executor aplica apenas a proposta aprovada.

---

### Tecnologias e Modelos Utilizados

- `Python`, `SQLite`, `JupyterLab`

---

### Estrutura do Artigo

- [Artigo completo](article/ARTICLE.md)
- [`src/`](src/) - Código do exercício.
- [`notebooks/`](notebooks/) - Notebook interativo.

---

### Como Executar

#### Pré-requisitos

Use [Python 3.10+][python] com a biblioteca padrão para executar a CLI.

#### Início rápido

<a id="executar-o-laboratório"></a>

Use Python 3.10+ e rode os comandos a partir desta pasta. O fluxo de linha de comando usa apenas a biblioteca padrão.

```bash
base="$(mktemp -d)/agente.sqlite"
python3 src/main.py --base "$base" propor pedido-42 --titulo "Checkout indisponível" --prioridade alta
python3 src/main.py --base "$base" executar pedido-42
python3 src/main.py --base "$base" decidir pedido-42 aprovar --operador plantao
python3 src/main.py --base "$base" executar pedido-42
python3 src/main.py --base "$base" executar pedido-42
python3 src/main.py --base "$base" consultar pedido-42
```

A primeira execução devolve um erro. Depois da aprovação, ambas as chamadas retornam o mesmo número de chamado. Para verificar o percurso de recusa, registre outro pedido e use `decidir <pedido> rejeitar --operador plantao`.

Para abrir o [notebook](notebooks/aprovacao_idempotencia.ipynb), instale `requirements.txt` no ambiente virtual e execute `jupyter lab notebooks/aprovacao_idempotencia.ipynb`.

---

### O que você vai aprender

1. Distinguir proposta, aprovação e execução e verificar que uma repetição devolve o mesmo chamado.

---

### Links úteis

- [Artigo completo](article/ARTICLE.md)
- [Versão para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Destaques em PDF](highlight/highlights_0011.pdf)
- [Notebook](notebooks/aprovacao_idempotencia.ipynb)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
