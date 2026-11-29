# O que acontece quando uma decisão com 90% de pontuação está errada?

Uma equipe quer automatizar a triagem de oito chamados. Com o limiar em 0,70, seis seguem direto para uma fila e dois vão para revisão. Três dos seis encaminhamentos automáticos erram. Um deles é crítico. A métrica “seis chamados automatizados” mostra volume e esconde o problema que faria a operação interromper o uso da regra.

Suba o limiar para 0,85. A cobertura cai para três chamados automáticos e o erro crítico vai para revisão. Ainda sobra um erro com 0,90. Esse caso é o ponto de partida do laboratório de avaliação da Pathbit Academy.

![Os mesmos oito casos em dois limiares](https://raw.githubusercontent.com/pathbit/pathbit-academy-ai/master/0022_avaliacao_decisoes/assets/01_cobertura.png)

## Decida o que entra no denominador

Cobertura é a parte do conjunto que seguiu automaticamente. Erro seletivo é a parte errada dentro do grupo automático. O total de revisões é o que você precisa dimensionar para o time. E há uma pergunta que as médias não respondem: algum chamado crítico foi encaminhado automaticamente para a fila errada?

Se todos os chamados vão para revisão, o erro seletivo fica sem denominador. O programa imprime `null`. Essa política pode ser útil temporariamente durante uma investigação. Para julgar o produto, a equipe ainda precisa verificar a capacidade da fila humana e a cobertura mínima esperada.

## Rode dois comandos antes de convidar um provedor

O exercício tem oito casos fictícios e distribuições sintéticas. Isso permite reproduzir cada saída com Python padrão. O primeiro comando aplica a política registrada. O segundo recalcula a rota com limiar mais alto.

```bash
python3 0022_avaliacao_decisoes/src/evaluate.py --max-auto-errors 0
python3 0022_avaliacao_decisoes/src/evaluate.py --threshold 0.85 --max-auto-errors 0
```

Ambos terminam em `hold` com código de saída 1. Abra os IDs dos erros e veja qual entrou em revisão e qual permaneceu automático. O exemplo registra a intenção de validar a automação, separada da avaliação de cada resposta.

## Teste a ordem e compare o que muda de verdade

A mesma opção pode parecer mais atraente se estiver em primeiro lugar. O laboratório compara dois relatórios com os mesmos IDs e a ordem das opções invertida. No caso `h3`, muda a candidata e a política continua mandando para revisão. No `h7`, a candidata permanece e muda a fila final. Essa diferença ajuda a entender qual oscilação chega à operação.

Use o mesmo conjunto, modelo e critérios para Laya, Jev ou outro candidato. Prepare o gabarito antes da rodada, conserve falhas de integração no denominador e observe o custo completo. Inclua a chamada do provedor, o caminho alternativo e o tempo de quem verifica uma recusa. Para uma avaliação operacional, mantenha amostras inéditas e acompanhe decisões em paralelo antes de ligar o efeito no sistema.

[Abra o módulo 0022 no catálogo da Pathbit Academy](https://github.com/pathbit/pathbit-academy-ai/blob/master/README.md).
