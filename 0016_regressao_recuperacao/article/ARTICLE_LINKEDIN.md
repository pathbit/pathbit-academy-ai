# Quando a média de recuperação esconde uma regressão

[English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.es.md)

Um ranking novo melhora três consultas de rotina e deixa a consulta urgente sem nenhum acerto nos dois primeiros resultados. Recall@2 e MRR@2 sobem de 0,50 para 0,75 na média, mas caem de 1 para 0 no grupo urgente. A decisão do laboratório leva esse grupo em conta e segura a publicação.

O exercício usa duas listas de resultados e o mesmo gabarito. Aumente o corte para quatro e veja o recall do grupo se recuperar enquanto o primeiro acerto continua mais abaixo.

[Artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.md) · Veja o código, os dados e os comandos no [laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.md).

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.md)

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Compare a média geral com o resultado do grupo urgente no mesmo corte. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/notebooks/regressao_recuperacao.ipynb)

### Como conferir o resultado

Com corte 2, a média sobe de 0,50 para 0,75 e o grupo urgente cai para zero. Com `--enforce`, o comando deve terminar com código 1. Esse caso mostra por que a aprovação depende também do grupo crítico.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.md#como-conferir-o-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
