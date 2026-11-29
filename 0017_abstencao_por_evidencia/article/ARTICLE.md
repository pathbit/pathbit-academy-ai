# Abstenção em RAG quando falta evidência

[English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Considere a pergunta “Onde peço estorno e qual é o prazo?”. Dois resultados sobre o portal de atendimento podem vir com pontuações altas e ainda faltar o prazo. O laboratório testa uma regra de cobertura que decide se a evidência recuperada basta para iniciar a geração. Se faltar uma parte obrigatória, a aplicação pode pedir o dado necessário, mostrar a limitação ou encaminhar a pergunta a uma pessoa.

## Pré-requisitos obrigatórios

[Python 3.10+](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](../README.md)

## Defina o que a consulta precisa cobrir

O [conjunto de casos](../data/cases.json) configura uma intenção, `refund`, que exige duas partes, `procedure` e `deadline`. Cada trecho tem rótulos de relevância temática e uma pontuação de recuperação, simulados no arquivo. A regra conserva os trechos acima ou no limiar, reúne os rótulos cobertos e compara o conjunto com os requisitos da intenção. Trechos repetidos sobre o procedimento contam uma vez para a cobertura de `procedure` e deixam `deadline` ausente.

O relatório devolve `eligible_to_answer` quando as partes obrigatórias aparecem e `abstained` quando faltam evidências ou a intenção está fora do escopo. Nos casos de falta de evidência, `missing_facets` indica sobre quais partes a interface pode pedir esclarecimento. O laboratório executa somente a decisão anterior à geração. Depois de gerar uma resposta, a aplicação ainda pode validar as citações no contexto realmente entregue, como no [laboratório 0014](../../0014_citacoes_verificaveis/README.md).

## Meça o custo do limiar

Cada caso também registra um julgamento independente, `answerable`, que indica se os trechos disponíveis dão suporte à resposta. Esse rótulo só entra na avaliação. A cobertura é a proporção de consultas aptas a gerar. A taxa de admissões indevidas divide o número de casos aptos sem suporte pelo total de aptos. Quando a política rejeita todos os casos, a taxa fica indefinida e o JSON usa `null`. A comparação aplica o raciocínio de risco e cobertura da classificação seletiva a uma regra didática de RAG. [El-Yaniv e Wiener, 2010](https://jmlr.org/papers/v11/el-yaniv10a.html)

| Limiar de similaridade | Aptos / consultas | Admissões indevidas / aptos |
| --- | --- | --- |
| 0,60 | 4 / 6 | 2 / 4 |
| 0,80 | 3 / 6 | 1 / 3 |
| 0,95 | 0 / 6 | Indefinido |

## Investigue o que a regra ainda deixa passar

O caso `weak-overlap` recupera um prazo de entrega com pontuação baixa. O limiar de 0,80 o exclui. Já `outdated-policy` traz um prazo arquivado, tem os dois rótulos e passa nesse mesmo limiar. A pontuação de similaridade indica proximidade com a busca. A vigência e a autoridade da fonte precisam de dados próprios para serem verificadas.

Use o [início rápido](../README.md) para comparar os limiares. Para levar a lógica a um produto, comece com um conjunto representativo de perguntas rotuladas e monitore quais grupos ficam sem resposta. Um limiar escolhido nesse conjunto precisa de avaliação em casos que não foram usados para escolhê-lo. Se o recuperador ou o corpus mudar, repita a avaliação.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Compare a cobertura nos três limiares e examine a política arquivada que ainda passa. [notebook](../notebooks/abstencao_por_evidencia.ipynb)

### Como conferir o resultado

No limiar 0,80, três dos seis casos ficam aptos e uma política arquivada passa indevidamente. A 0,95, todos são rejeitados e a taxa entre aptos fica indefinida. Observe o efeito sobre cobertura e validade da evidência.

[Código do teste](../../tests/test_rag_labs.py)

Na raiz do repositório, execute.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_abstention_threshold
```

Próximo artigo · [Vigência das evidências em RAG](../../0018_vigencia_de_evidencias/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
