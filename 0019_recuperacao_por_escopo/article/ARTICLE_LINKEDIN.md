# Recuperação de evidências por escopo

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.es.md)

Duas equipes usam o mesmo catálogo. O documento que melhor coincide com a consulta pertence à equipe errada. Se o sistema encaminhar esse trecho ao gerador, ocultar o título na interface já será tarde.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Filtre antes de ordenar e limitar

No laboratório, cada trecho pertence a um locatário e a um grupo. Um contexto de identidade sintético informa os grupos autorizados. A busca filtra os dois atributos, descarta trechos sem metadados de acesso e só então ordena as notas. Um trecho fora do escopo fica fora do contexto, mesmo quando tem a maior nota.

## Observe o que sai da fronteira

O relatório inclui somente os trechos autorizados. Em um produto, derive a identidade de uma sessão verificada, aplique o filtro na consulta ao índice e alinhe esse escopo ao cache e à telemetria. A seleção `--principal` só muda a identidade sintética de um programa local.

## A pontuação só ordena as fontes já permitidas

Para `north-support`, os itens de pontuação 0,99 e 0,98 saem por motivos diferentes. O primeiro pertence à empresa `south` e o segundo é do grupo financeiro da própria empresa. O item sem grupo também sai. Só então 0,73 e 0,63 determinam a ordem. Se o sistema cortar os dois primeiros resultados antes de filtrar, os dois itens permitidos ficam fora da resposta por construção.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/README.md)

`north-support` recebe `north-policy` e `north-guide`, apesar das notas maiores dos trechos proibidos. `south-support` recebe `south-policy`. `north-guest` recebe `no_evidence`.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

[Testes automatizados](https://github.com/pathbit/pathbit-academy-ai/blob/master/tests/test_evidence_delivery.py)

### Como conferir o resultado

Reduza para `--top 1`. O primeiro trecho autorizado ainda precisa aparecer. Um filtro aplicado depois do corte poderia perder esse resultado. Confira também que a saída do convidado contém uma lista vazia.

[Artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
