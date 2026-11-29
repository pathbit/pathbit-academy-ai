# pathbit-academy-ai

## 0021_decisoes_tipadas · Modelos de decisão no suporte

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano** 2026 · **ID do Artigo** 0021 · **Autor** Eliel Sousa · **Categoria** Inteligência Artificial / Decisões tipadas

### Resumo

Encaminhe seis chamados fictícios com uma regra local e teste a mesma pergunta com Laya, Jev ou Kev.

### Tecnologias e Modelos Utilizados

Python e biblioteca padrão. Laya 0.5.6 para inferência local, API TypeSafe para Jev e servidor local para Kev.

### Estrutura do Artigo

- `article/` · Texto e publicações.
- `assets/` · Figuras do artigo.
- `data/` · Chamados fictícios, gabarito e critérios de triagem.
- `src/` · Executor de triagem.

### Como Executar

#### Pré-requisitos

Use [Python 3.10+](https://www.python.org/downloads/). Os testes rápidos usam a biblioteca padrão. Execute a partir da raiz do repositório. No Windows, use `py -3` no lugar de `python3`.

#### Teste rápido

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --case negation
python3 0021_decisoes_tipadas/src/route_tickets.py --case mixed
```

O caso `negation` volta como `billing` na regra. O gabarito indica `technical`. O caso `mixed` vai para `review`.

O Laya baixa o checkpoint multilíngue na primeira execução. Para Jev, configure `TYPESAFE_API_KEY` no ambiente. Para Kev, inicie o servidor do cartão na porta 8008 de loopback. O comando de Kev usa uma amostra em inglês. Use somente chamados fictícios nos primeiros testes.

Use [uv](https://docs.astral.sh/uv/getting-started/installation/) e Bash ou Zsh para preparar o ambiente do Laya.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend jev --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en \
  --dataset 0021_decisoes_tipadas/data/tickets.en.json --case negation --require-inference
```

[Laya](https://github.com/NandhaKishorM/laya) · [Jev](https://docs.typesafe.ai/primitives/choice) · [Kev-0.8B](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md)

### O que você vai aprender

Defina opções tipadas, compare uma regra com um modelo e separe a candidata da rota aceita pela política.

### Artefatos gerados

Cada execução imprime um relatório JSON com a decisão por chamado. Redirecione a saída para uma pasta temporária para comparar rodadas.

### Links úteis

- [Artigo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
