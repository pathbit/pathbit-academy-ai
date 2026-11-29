# Avalie o modelo de decisão antes de automatizar a fila

A regra nova encaminha seis de oito chamados automaticamente. Em três dos seis encaminhamentos aceitos, o destino diverge do gabarito. O painel que só exibe o total processado mostra seis sucessos. Enquanto isso, um chamado crítico foi parar em faturamento porque a primeira frase informava que o pagamento estava confirmado.

Agora suba o limiar de aceitação de 0,70 para 0,85. A rota crítica incorreta cai para revisão. A cobertura automática diminui de seis para três chamados. Um erro permanece com pontuação 0,90. Esse é o trabalho do desenvolvedor que já conseguiu uma resposta tipada: decidir quando a operação pode confiar na proposta e quanto trabalho precisa continuar passando por revisão.

Este módulo usa distribuições didáticas publicadas como dados. Elas servem para executar e entender as decisões do avaliador. Para medir Laya, Jev ou Kev, gere relatórios separados com os adaptadores do [0021](../../0021_decisoes_tipadas/article/ARTICLE.md) e traga seus resultados. O desempenho mostrado pelas distribuições sintéticas pertence ao exercício.

![Tabela com a mudança de cobertura e erros quando o limiar sobe](../assets/01_cobertura.png)

> Figura 1. Ao aumentar o limiar, a política envia mais casos para revisão. O caso `h6` mostra que um erro com alta pontuação pode continuar automático.

## Congele os dados antes de escolher o limiar

O [arquivo de avaliação](../data/holdout.json) contém oito chamados fictícios. O avaliador recebe o identificador, o texto, a fila esperada e o marcador de criticidade. Ele compara por identificador. Se faltar um ID no relatório ou uma rota divergir da política registrada, o avaliador devolve entrada inválida. Remover casos difíceis da matriz poderia melhorar a cobertura e a taxa de acerto de forma enganosa.

Em uma implantação, use um lote para escrever critérios e escolher a margem. Preserve um segundo lote rotulado para o teste final. No exemplo, o conjunto do 0021 é o lote em que conhecemos as regras e as palavras. Os oito casos deste módulo ampliam a variedade e ficam disponíveis para demonstrar o cálculo. Como os gabaritos estão publicados, eles servem para treinamento e revisão de código. Para validar uma política em produção, reserve casos reais inéditos.

Veja quatro motivos pelos quais os exemplos ficaram diferentes.

| Caso | O que o texto exige | Qual erro vale procurar |
| --- | --- | --- |
| `h2` | Separar pagamento confirmado da falha que parou a loja | Um rótulo secundário encobre a urgência técnica |
| `h3` | Entender recuperação de conta pela perda do segundo fator | A descrição usa uma paráfrase em vez da categoria esperada |
| `h6` | Entender que a conta funciona e o pedido é sobre débito | Uma negação ou contextualização muda a classe principal |
| `h7` | Reconhecer que a mensagem não explica o problema | O modelo prefere inventar uma fila específica |

## Calcule o que o time precisa defender

**Cobertura automática** é o número de chamados encaminhados pelo código dividido pelo total. **Erro seletivo** é o número de encaminhamentos automáticos errados dividido pelo número de encaminhamentos automáticos. Se não houver automação, o erro seletivo é `null`, porque o denominador é zero. Zero erros com todos os casos em revisão não comprova que a automação funciona.

No laboratório, **erro crítico** é um chamado marcado pelo gabarito como crítico que foi encaminhado automaticamente para uma fila errada. Se ele foi encaminhado para revisão, fica no total de revisão. Para adotar essa contagem, a equipe precisa ter uma fila humana com SLA e responsável, especialmente para casos críticos. Sem esse atendimento, a abstenção só adia o erro.

Deixe explícito o que conta como automático. Neste experimento, é qualquer fila diferente de `review`. Escolher `billing` para um caso cujo gabarito é `review` conta como erro automático. O avaliador devolve os IDs. A equipe pode abrir `h7` para corrigir a descrição de revisão ou acrescentar casos de informação ausente, em vez de discutir apenas a média.

## Show-Me-The-Code

### 1. Rode os controles no terminal

Abra Bash ou Zsh na raiz do repositório com Python 3.10 ou posterior. O avaliador roda com a biblioteca padrão. Primeiro rode os dois limiares e confira o código de saída. O bloco captura o código 1 esperado para que o roteiro possa continuar.

```bash
run_dir="$(mktemp -d)"
exit_code=0
python3 0022_avaliacao_decisoes/src/evaluate.py --max-auto-errors 0 > "$run_dir/070.json" || exit_code=$?
cat "$run_dir/070.json"
test "$exit_code" -eq 1

exit_code=0
python3 0022_avaliacao_decisoes/src/evaluate.py --threshold 0.85 --max-auto-errors 0 \
  > "$run_dir/085.json" || exit_code=$?
cat "$run_dir/085.json"
test "$exit_code" -eq 1
```

No primeiro arquivo, confira `coverage: 0.75`, `auto_errors: 3`, `critical_errors: 1` e `automatic_routing_check: "hold"`. Código 1 indica que a política barrou a automação. Código 2 indica um erro de entrada, como IDs que divergem do conjunto completo. Em 0,85, o avaliador reaplica o limiar às mesmas distribuições e mantém a margem.

A cobertura cai para `0.375`. O erro crítico anterior vai para revisão. O caso `h6` permanece como erro automático com 0,90. Como o limite é zero, o resultado ainda é `hold`. Subir o limiar pode mudar a incidência de erros sem corrigi-los individualmente. Para saber se uma medida ajuda, acompanhe os IDs que entram e saem do grupo automático.

### 2. Rode a referência por regras

O primeiro comando usa a mesma base que alimenta o avaliador. A saída fica numa pasta temporária. Não inclua relatórios novos no diretório dos dados de referência.

```bash
run_dir="$(mktemp -d)"
dataset=0022_avaliacao_decisoes/data/holdout.json
python3 0021_decisoes_tipadas/src/route_tickets.py --backend rules \
  --dataset "$dataset" > "$run_dir/rules.json"
python3 0022_avaliacao_decisoes/src/evaluate.py --report "$run_dir/rules.json"
```

O relatório da regra identifica o que ela automatizou e os erros cometidos. O campo de probabilidades aparece como `null`, porque o algoritmo usa pistas. A varredura de limiar atua apenas sobre distribuições produzidas por modelos ou fornecidas como dados didáticos. Use as duas taxas para escolher uma referência mais forte, como regras operacionais, um classificador pequeno treinado com exemplos do domínio ou uma etapa de revisão.

### 3. Confirme o controle de ordem

A ordem das opções parece um detalhe de apresentação. Para uma avaliação pareada, repita os mesmos tickets, modelo, textos dos critérios, limiar e margem, invertendo exclusivamente a ordem. Compare o candidato bruto e a rota final em colunas separadas. Uma opção pode mudar antes da política e continuar em revisão. A mudança de rota representa um efeito que a operação conseguiria perceber.

```bash
python3 0022_avaliacao_decisoes/src/evaluate.py \
  --reversed-report 0022_avaliacao_decisoes/data/illustrative-reversed.json
```

Na demonstração, `candidate_changes` contém `h3` e `route_changes` contém `h7`. Um ticket muda de candidata e continua em revisão. O outro mantém a candidata, mas a pontuação cai e a política troca o encaminhamento automático por revisão. A figura mostra os efeitos. Em uma rodada real, repita o experimento antes de atribuir toda variação à ordem, especialmente quando o serviço não permite controlar todas as fontes de não determinismo.

![A inversão muda a candidata em h3 e muda a fila final em h7](../assets/02_ordem.png)

> Figura 2. Os pares sintéticos isolam dois tipos de efeito. Um teste de publicação pode precisar observar ambos.

### 4. Rode inferência local com Laya

Instale o Laya conforme o [0021](../../0021_decisoes_tipadas/README.md). Na raiz da Academy, gere as duas rodadas completas. `--require-inference` faz cada comando retornar 1 se alguma previsão falhar. Rode o avaliador depois que os dois comandos terminarem com 0.

```bash
run_dir="$(mktemp -d)"
dataset=0022_avaliacao_decisoes/data/holdout.json
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya \
  --dataset "$dataset" --require-inference > "$run_dir/laya.json"
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya --reverse-options \
  --dataset "$dataset" --require-inference > "$run_dir/laya-reversed.json"
python3 0022_avaliacao_decisoes/src/evaluate.py --report "$run_dir/laya.json" \
  --reversed-report "$run_dir/laya-reversed.json"
```

Veja o que aconteceu com os mesmos oito chamados fictícios em uma execução local. O Laya 0.5.6 usou o checkpoint multilíngue e a política de exemplo.

| Decisor | Encaminhados automaticamente | Erros automáticos | Erros críticos |
| --- | ---: | ---: | ---: |
| Regra por palavras-chave | 4 de 8 | 1 | 1 |
| Laya com limiar de 0,70 | 6 de 8 | 3 | 0 |

A regra errou o chamado crítico `h2`. O Laya evitou esse erro, encaminhou mais chamados e errou outros três. Ao inverter as opções, mudou a candidata de um chamado e a rota final de outro. Abra os IDs dos erros para entender a troca antes de escolher um decisor. Oito casos fictícios servem para aprender o procedimento. Uma decisão de operação precisa de uma amostra representativa do domínio.

### 5. Repita com Kev e o conjunto em inglês

Inicie o servidor Kev conforme o [passo 3 do 0021](../../0021_decisoes_tipadas/article/ARTICLE.md#3-rode-kev-localmente). Em outro terminal, abra a raiz da Academy. O exemplo inclui oito chamados em inglês com gabarito. Passe esse conjunto também ao avaliador.

```bash
run_dir="$(mktemp -d)"
dataset=0022_avaliacao_decisoes/data/holdout.en.json
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en \
  --dataset "$dataset" --require-inference > "$run_dir/kev.json"
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en --reverse-options \
  --dataset "$dataset" --require-inference > "$run_dir/kev-reversed.json"
python3 0022_avaliacao_decisoes/src/evaluate.py --dataset "$dataset" --report "$run_dir/kev.json" \
  --reversed-report "$run_dir/kev-reversed.json"
```

Confira `backend: kev`, `tickets: 8` e `order_test_at_recorded_policy`. Na execução local, três de oito chamados seguiram automaticamente, com zero erros entre os três. Ao inverter as opções, as candidatas de `h4` e `h6` mudaram e as rotas finais ficaram iguais. O gabarito em inglês permite avaliar o checkpoint Kev. Compare cada experimento no mesmo idioma e com as mesmas opções dentro da rodada.

Inspecione quantas chamadas produziram candidatas nulas antes de comparar a cobertura. Falhas de rede, carregamento e contrato viram revisão no roteiro, o que reduz a cobertura. O campo `reason` mostra a diferença entre um erro de transporte e uma recusa válida. Conserve o modelo normalizado, o checkpoint real ou a versão da API, a ordem, as descrições, a configuração de revisão e o ambiente junto de cada medição.

Um estudo independente de Laya e Jev encontrou resultados diferentes por tarefa e mostrou que omitir uma etapa de pré-triagem distorcia a economia estimada. O número serve para perguntar quais etapas entraram no relógio e quais erros foram considerados. Os resultados deste artigo continuam restritos aos dados que cada leitor conseguir verificar. [Avaliação pareada de Jiawei Li](https://arxiv.org/abs/2610.02267).

## Promova a política com um critério que sobreviva à operação

Antes de automatizar, fixe o que a equipe considera uma cobertura útil. Para exigir uma cobertura mínima no verificador, acrescente `--min-coverage 0.50`. No exercício com limiar de 0,85, `check_reasons` indica que a cobertura ficou abaixo desse mínimo. Defina também a capacidade de revisão e o erro tolerável por grupo. Comece com execução paralela sem alterar o encaminhamento real. Registre a previsão em amostras autorizadas, compare com a triagem humana e investigue incidentes críticos. Ao ligar a automatização, mantenha uma rota para interromper o uso da decisão e preservá-la para análise.

Estude o preço total do caminho, inclusive recuperação de contexto, chamada do decisor, reprocessamento e fila humana. Meça tempo no cliente e mantenha cargas frias separadas das chamadas que reaproveitam processo ou conexão. A primeira carga de um modelo local, a espera de rede de um serviço e a duração do tratamento humano pertencem a etapas diferentes. Juntar tudo numa promessa única de latência dificulta descobrir o que realmente melhorou.

Por fim, uma alteração de prompt, critério, modelo ou checkpoint é uma mudança de comportamento. Rode o mesmo conjunto reservado. Se uma equipe mudou o destino esperado, registre o motivo no gabarito e compare a versão antiga com a nova. Essa disciplina torna a avaliação parte de cada manutenção do fluxo.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
