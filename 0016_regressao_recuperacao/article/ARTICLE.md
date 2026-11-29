# Regressões de recuperação em RAG por grupo de consultas

[English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Uma mudança no ranking melhora a busca de faturas e tutoriais. A mesma mudança empurra o procedimento para recuperar chaves de arquivo para fora dos dois primeiros resultados. Ao verificar só a média, a equipe vê uma melhora e libera o candidato. Este laboratório compara os mesmos rankings por grupo e faz a regressão aparecer na decisão do CI.

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](../README.md)

## Compare as mesmas consultas

O [gabarito](../data/queries.json) traz o ID e o grupo de cada consulta e os documentos julgados relevantes. A [referência](../data/baseline.json) e o [candidato](../data/candidate.json) registram listas ordenadas de IDs para as mesmas consultas. Uma busca executada sem resultados tem uma lista vazia. Se faltar uma consulta inteira em um dos rankings, o avaliador recusa a execução e informa que a comparação está incompleta.

Para isolar uma mudança de ranking, rode as duas versões contra o mesmo snapshot do corpus e congele o gabarito. Se a mudança também altera a ingestão, use rótulos comparáveis entre versões e separe os diagnósticos de documento ausente e de classificação baixa. Registre também a versão da configuração usada para gerar os rankings.

## Calcule duas métricas no mesmo corte

- **Recall@k** mede a fração dos documentos relevantes que aparecem entre os primeiros `k` resultados. Com dois documentos relevantes e um presente no corte, vale 0,5.
- **RR@k** usa o inverso da posição do primeiro relevante dentro do corte. Se o primeiro relevante ocupa a segunda posição, vale 0,5. Se nenhum aparece, vale zero. **MRR@k** é a média de RR@k por consulta. [Recall@k](https://ir-measur.es/en/latest/measures.html#r) · [Reciprocal Rank](https://ir-measur.es/en/latest/measures.html#rr)

Em `lost-keys`, a referência coloca os dois documentos corretos nas primeiras posições. O candidato os move para a terceira e a quarta. Em `k = 4`, o recall de ambos vale 1, mas o RR do candidato vale 1/3. As métricas preservam as duas informações que importam para esse exemplo: se os documentos chegaram e o quão cedo apareceu o primeiro deles.

## Faça o grupo crítico participar da decisão

Com `k = 2`, as duas métricas globais sobem de 0,50 para 0,75. No grupo `urgent`, as duas caem de 1 para 0. Por padrão, a CLI informa `decision: hold` e permite analisar o JSON. Com `--enforce`, a mesma decisão produz código de saída 1. Entrada inválida produz código 2. Veja como reproduzir os três resultados no [início rápido](../README.md).

Escolha `k` a partir do limite do produto. Se o gerador recebe até dois trechos, medir apenas `k = 10` esconderia perdas dentro do contexto que ele realmente recebe. O exemplo dá o mesmo peso a cada consulta na média global e tem uma única consulta urgente. Para decidir uma publicação real, reúna casos representativos por grupo, revise os julgamentos de relevância e investigue as diferenças por consulta.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Compare a média geral com o resultado do grupo urgente no mesmo corte. [notebook](../notebooks/regressao_recuperacao.ipynb)

### Como conferir o resultado

Com corte 2, a média sobe de 0,50 para 0,75 e o grupo urgente cai para zero. Com `--enforce`, o comando deve terminar com código 1. Esse caso mostra por que a aprovação depende também do grupo crítico.

[Código do teste](../../tests/test_rag_labs.py)

Na raiz do repositório, execute.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_retrieval_
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
