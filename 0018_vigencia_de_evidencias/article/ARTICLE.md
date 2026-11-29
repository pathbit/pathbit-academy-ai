# Vigência das evidências em RAG

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Uma política de estorno dizia 14 dias até junho. Em julho, o prazo passou a 30. Recuperar os dois textos e pedir ao modelo que escolha transfere a regra de vigência para o lugar errado. O laboratório resolve a versão antes de montar o contexto.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Dê uma identidade à fonte e outra à revisão

`source` identifica a política ao longo do tempo. `revision` identifica uma versão citável. A data da consulta precisa vir do caso de uso, como a data da compra, porque uma pergunta sobre o passado pode exigir uma revisão que já saiu de vigência. A data de ingestão registra quando o sistema viu o arquivo e responde a outra pergunta.

## Trate a transição como um limite testável

Use o intervalo `[valid_from, valid_until)`. O início pertence à revisão e o fim é exclusivo. Em 1º de julho, só a versão nova está ativa. Uma lacuna devolve ausência de evidência. Duas versões sobrepostas invalidam o lote, para que uma ordem de ranking ou uma alteração no índice não decida a política por acaso.

## A data da pergunta escolhe o prazo

Imagine um atendimento aberto em 30 de junho e revisado em 1º de julho. O laboratório recebe a data a que a pergunta se refere. Em 30 de junho a revisão ainda diz 14 dias. Em 1º de julho passa a dizer 30. A data em que o documento entrou no índice é outro dado. Preserve a data de referência e o ID da revisão quando precisar reproduzir por que uma resposta citou aquele prazo.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

Em 30 de junho aparece `refund-v1`. Em 1º de julho aparece `refund-v2`. Antes do início das revisões, `evidence` fica vazio.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

[Código do laboratório](../src/main.py) · [Testes automatizados](../../tests/test_evidence_delivery.py) · [Notebook opcional](../notebooks/vigencia_de_evidencias.ipynb)

### Como conferir o resultado

O teste muda o fim da primeira revisão para 2 de julho. O seletor deve devolver código 2 e deixar a saída padrão vazia. Em um serviço com precisão de horas, troque o contrato de datas por instantes com fuso horário e defina como interpretar a data de referência.

## Referências e continuidade

[Capítulo anterior](../../0017_abstencao_por_evidencia/article/ARTICLE.md) · [Python datetime](https://docs.python.org/3/library/datetime.html#datetime.date.fromisoformat) · [Continue no catálogo da trilha](../../README.md)

Próximo artigo · [Recuperação de evidências por escopo](../../0019_recuperacao_por_escopo/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
