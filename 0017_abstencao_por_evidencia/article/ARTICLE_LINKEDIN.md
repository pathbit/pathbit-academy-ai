# Quando a busca em RAG não sustenta uma resposta

[English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.es.md)

Uma pergunta sobre estorno exige procedimento e prazo. Dois trechos descrevem o procedimento e deixam o prazo sem evidência. A regra do laboratório usa os rótulos dos trechos e um limiar para decidir se a geração deve começar.

Ao subir o limiar de 0,60 para 0,80, a política evita uma admissão indevida e admite uma consulta a menos. Uma regra de vigência ainda é necessária para tratar uma política arquivada.

[Artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.md) · Veja o código, os dados e os comandos no [laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.md).

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.md)

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Compare a cobertura nos três limiares e examine a política arquivada que ainda passa. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/notebooks/abstencao_por_evidencia.ipynb)

### Como conferir o resultado

No limiar 0,80, três dos seis casos ficam aptos e uma política arquivada passa indevidamente. A 0,95, todos são rejeitados e a taxa entre aptos fica indefinida. Observe o efeito sobre cobertura e validade da evidência.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.md#como-conferir-o-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
