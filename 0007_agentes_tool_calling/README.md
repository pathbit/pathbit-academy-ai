# pathbit-academy-ai

## 0007_agentes_tool_calling

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0007\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Agentes e Tool Calling

---

### Resumo

Acompanhe as etapas que escolhem e executam as ferramentas de um agente local.

- guardrail e regra de negócio antes de qualquer execução
- planner que escolhe tool via JSON
- roteamento semântico como fallback ou override
- retrieval em base local JSON
- resposta final com trilha de auditoria por cenário

Tudo roda sem chave de API.

---

### Tecnologias e Modelos Utilizados

- **Planner e resposta final:** `Qwen/Qwen2.5-0.5B-Instruct`
- **Embeddings para router e retrieval:** `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`
- **Frameworks:** `transformers`, `sentence-transformers`
- **Ambiente:** Python 3.14+ (compatível com 3.10+) em ambiente virtual isolado (.venv), Jupyter, Pandas, Matplotlib

---

### Estrutura do Artigo

- `article/ARTICLE.md` - Conteúdo completo.
- `assets/` e `highlight/` - Imagens técnicas e material de apoio visual.
- `data/` - Cenários, registry de tools, base de conhecimento e auditoria.
- `notebooks/` - Notebook interativo.
- `src/` - Launcher do notebook e simulador do agente.

---

### Como Executar

#### Pré-requisitos

<a id="pré-requisitos-da-execução-com-modelos"></a>

- Python 3.14+ (compatível com 3.10+) executando em ambiente virtual isolado (.venv)
- Sem cobrança de API por token após baixar modelos; hardware e energia têm custo
- Conexão de internet apenas para baixar os modelos abertos do Hugging Face na primeira execução

[Baixar Python](https://www.python.org/downloads/).

#### Início rápido

Abra [o log dos cinco cenários de referência](article/ARTICLE.md#4-abra-o-log-antes-de-interpretar-a-taxa-de-acerto) e compare a origem das decisões sem carregar modelos. O código do chamado devolve um resultado local simulado.

#### Preparar o ambiente

```bash
git clone https://github.com/pathbit/pathbit-academy-ai.git
cd pathbit-academy-ai/0007_agentes_tool_calling

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install --upgrade pip
pip install -r requirements.txt
```

#### Abrir o notebook pelo launcher

```bash
python src/main.py
```

#### Rodar o agente diretamente

```bash
python src/agent_runner.py --limit 5
```

O limite percorre os cinco primeiros cenários. Execute em uma cópia do módulo para preservar os registros de referência em `data/`.

#### Executar notebook diretamente

```bash
jupyter notebook notebooks/agentes_tool_calling.ipynb
```

---

### O que você vai aprender

1. Como encadear guardrail, regra de negócio, planner, router e execução.
2. Como usar embeddings tanto para fallback de decisão quanto para retrieval.
3. Como separar arquitetura suportada do que já está demonstrado nos artefatos gerados.
4. Como registrar trilha de auditoria suficiente para revisar cada cenário.

---

### Artefatos gerados

Ao executar o agente, você terá:

- `data/agent_runs.csv` - visão consolidada da execução por cenário
- `data/agent_audit_log.jsonl` - trilha serializada de cada execução
- `data/decision_summary.csv` - resumo por fonte de decisão e acurácia
- `data/retrieval_summary.csv` - detalhe das execuções de `buscar_politica`

Arquivos de suporte usados pelo runner:

- `data/cenarios.json`
- `data/tool_registry.json`
- `data/knowledge_base.json`

---

### Links úteis

- Repositório: [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)
- [Artigo completo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Destaques em PDF](highlight/highlights_0007.pdf)
- [Notebook](notebooks/agentes_tool_calling.ipynb)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
