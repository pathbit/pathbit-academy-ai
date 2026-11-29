# Ingestão incremental em RAG com snapshots e SQLite

[English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Um assistente que consulta uma política de estorno precisa encontrar o prazo vigente. Se a fonte altera o prazo de 14 para 30 dias e o índice conserva as duas versões, a busca pode devolver o trecho antigo. A primeira etapa do laboratório monta um índice local. A segunda atualiza só os documentos afetados e remove o formulário desativado.

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](../README.md)

## Dê uma identidade estável a cada documento

Um [snapshot](../data/initial.json) reúne o conjunto completo de documentos de um corpus, identificado por uma revisão crescente. Cada entrada tem um `id` estável e um texto. O ID de `refund` continua igual quando o prazo muda. A impressão digital SHA-256 dos bytes UTF-8 do texto muda e sinaliza que seus trechos precisam ser reconstruídos. A comparação é sensível a espaços e quebras de linha. Use a mesma regra de normalização a cada ingestão se optar por normalizar os textos. [Documentação do hashlib](https://docs.python.org/3/library/hashlib.html)

O laboratório usa um banco por corpus. No snapshot completo, a ausência de um ID autoriza remover esse documento. Por isso, só marque `complete: true` depois de confirmar que coletou todas as páginas da fonte. Um conjunto parcial exige outro contrato, com alterações e exclusões explícitas. A revisão precisa vir da origem em ordem crescente para o índice rejeitar entregas atrasadas.

## Aplique a revisão em uma transação

O script inicia uma transação de escrita com `BEGIN IMMEDIATE` antes de ler os hashes armazenados. Isso mantém a decisão de inserir, substituir ou excluir dentro da mesma transação que publica a nova revisão. Uma chave estrangeira com `ON DELETE CASCADE` retira todos os trechos de cada documento removido ou atualizado. Após isso, o script divide os textos novos e modificados em parágrafos e grava seus trechos. Uma falha de escrita desfaz as mudanças, incluindo a atualização da revisão. [Transações no SQLite](https://www.sqlite.org/lang_transaction.html) · [Chaves estrangeiras no SQLite](https://www.sqlite.org/foreignkeys.html)

O [script](../src/main.py) recusa uma revisão mais antiga e também uma revisão reaproveitada com outro conteúdo. Reaplicar a mesma revisão com os mesmos hashes produz um relatório sem escritas de trechos. Os hashes são calculados de novo ao comparar snapshots completos.

## Confira o que realmente mudou

Execute o [início rápido](../README.md). O primeiro snapshot grava quatro trechos. O segundo grava três, distribuídos entre o novo documento `receipts` e o documento `refund`, atualizado. Ele exclui `legacy-form` e mantém `opening-hours`. A terceira execução repete o segundo snapshot e registra `chunks_written: 0`. A revisão 2 termina com quatro trechos, pois o total incorpora o trecho preservado.

Acompanhe a versão do fragmentador e do modelo de embeddings junto com a versão do texto em um índice real. A troca de algum deles exige recalcular os trechos ou vetores afetados, mesmo quando o documento tem conteúdo idêntico. O laboratório guarda texto em SQLite. Em uma arquitetura com índice vetorial externo, defina como publicar uma revisão consistente entre os dois armazenamentos e como repetir uma publicação interrompida.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Use um índice descartável e repita a revisão para conferir a escrita de zero trechos. [notebook](../notebooks/ingestao_incremental.ipynb)

### Como conferir o resultado

Os dois snapshots escrevem 4 e 3 trechos. Reaplicar a segunda revisão escreve zero. Um erro simulado durante a escrita deve deixar a revisão anterior disponível por inteiro. Confira a contagem e o estado persistido.

[Código do teste](../../tests/test_rag_labs.py)

Na raiz do repositório, execute.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_incremental_ingestion
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
