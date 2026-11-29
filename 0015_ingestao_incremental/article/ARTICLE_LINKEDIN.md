# RAG com documentos atualizados

[English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.es.md)

Seu assistente encontra o prazo antigo porque o documento mudou, mas o índice guardou os dois textos. Neste laboratório, cada documento tem um ID estável, e um hash de conteúdo identifica o que precisa ser refeito. A atualização e a remoção dos trechos acontecem em uma transação SQLite.

Carregue a primeira revisão, aplique a segunda e repita a segunda. O relatório mostra quatro, três e zero escritas de trechos. O formulário retirado deixa o índice junto com o prazo antigo.

[Artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.md) · Veja o código, os dados e os comandos no [laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.md).

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.md)

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Use um índice descartável e repita a revisão para conferir a escrita de zero trechos. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/notebooks/ingestao_incremental.ipynb)

### Como conferir o resultado

Os dois snapshots escrevem 4 e 3 trechos. Reaplicar a segunda revisão escreve zero. Um erro simulado durante a escrita deve deixar a revisão anterior disponível por inteiro. Confira a contagem e o estado persistido.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.md#como-conferir-o-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
