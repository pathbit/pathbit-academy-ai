# pathbit-academy-ai

## 0022_avaliacao_decisoes · Avaliação de modelos de decisão

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano** 2026 · **ID do Artigo** 0022 · **Autor** Eliel Sousa · **Categoria** Inteligência Artificial / Avaliação e operação

### Resumo

Meça a cobertura, os encaminhamentos errados, os erros críticos e a estabilidade da decisão.

### Tecnologias e Modelos Utilizados

Python e biblioteca padrão. Os relatórios sintéticos oferecem um teste determinístico, e o avaliador também aceita relatórios de modelos do módulo 0021.

### Estrutura do Artigo

- `article/` · Texto e publicações.
- `assets/` · Figuras do artigo.
- `data/` · Conjunto reservado e relatórios sintéticos.
- `src/` · Avaliador de encaminhamentos.

### Como Executar

#### Pré-requisitos

Use [Python 3.10+](https://www.python.org/downloads/). Os testes rápidos usam a biblioteca padrão. Execute a partir da raiz do repositório. No Windows, use `py -3` no lugar de `python3`.

#### Teste rápido

```bash
python3 0022_avaliacao_decisoes/src/evaluate.py
python3 0022_avaliacao_decisoes/src/evaluate.py --threshold 0.85
```

Na amostra sintética, 0,70 automatiza seis casos e comete três erros. Em 0,85, três casos são automáticos e um erro permanece.

Para avaliar seu modelo, execute o [0021](../0021_decisoes_tipadas/README.md) com `--dataset 0022_avaliacao_decisoes/data/holdout.json`. Salve a saída em uma pasta temporária. Passe o arquivo ao avaliador com `--report CAMINHO`.


O [Show-Me-The-Code](article/ARTICLE.md#show-me-the-code) mostra o procedimento com duas rodadas reais de Laya em português e duas de Kev em inglês. A ordem das opções é invertida para medir a estabilidade.

### O que você vai aprender

Compare erro e cobertura ao trocar o limiar, separe erros críticos e repita a avaliação com a ordem das opções invertida.

### Artefatos gerados

O avaliador imprime um resumo JSON. Com limites de erros e cobertura configurados, o código de saída sinaliza se a automação deve ficar em espera.

### Links úteis

- [Artigo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
