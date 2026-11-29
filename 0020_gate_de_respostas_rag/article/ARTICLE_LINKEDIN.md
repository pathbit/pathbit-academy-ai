# Gate de release para respostas de RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.es.md)

Um candidato responde rapidamente, mas ainda cita a política vencida. Outro responde usando uma fonte que a equipe não tem autorização para consultar. Uma avaliação de release precisa provar que essas respostas são barradas e que casos sem resultado também aparecem.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Rotule cenários em vez de comparar frases

Declare se cada caso deve responder ou se abster. Ao responder, o resultado precisa citar as fontes obrigatórias dentro da lista permitida. O laboratório compara decisões e IDs de revisão em saídas gravadas. A ausência de um resultado é uma falha do conjunto avaliado.

## Use o código de saída para segurar a entrega

Os três casos do laboratório são obrigatórios. O gate devolve código 1 quando algum falha e 2 para entrada inválida. O histórico da versão candidata deve registrar o conjunto de rótulos e a versão do corpus. Para avaliar apoio semântico, combine este gate com revisão de afirmações e evidências.

## Abra o relatório pelo ID do caso

Em `active-policy`, o candidato acertou a ação `answer` e citou `refund-v1`. O caso exige `refund-v2`. A origem permitida sem a revisão exigida também seria insuficiente. Já `support-procedure` admite `faq` como complemento, desde que `portal-guide` apareça. Esses tipos de falha levam a investigações diferentes ao revisar a candidata.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/README.md)

O candidato padrão passa em 3 de 3. O segundo recebe `hold`. O relatório aponta a revisão vencida, a decisão indevida com fonte de outro escopo e um resultado ausente.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

[Testes automatizados](https://github.com/pathbit/pathbit-academy-ai/blob/master/tests/test_evidence_delivery.py)

### Como conferir o resultado

Exercite um candidato que omite um caso e outro com ID duplicado. O primeiro recebe `hold` por falta de prova. O segundo é recusado como entrada inválida. Nenhum desses resultados mede a qualidade linguística da resposta.

[Artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
