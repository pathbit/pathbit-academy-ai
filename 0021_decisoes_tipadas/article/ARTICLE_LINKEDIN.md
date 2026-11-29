# O cliente mencionou faturamento. Quem deve resolver o chamado?

“A fatura está certa. O painel fecha sozinho sempre que abro a área de pedidos.”

Uma regra de palavras-chave lê “fatura”, seleciona faturamento e registra o encaminhamento como concluído. A pessoa que abre o chamado precisa transferir o caso. O cliente já havia dito que a fatura estava certa. O trabalho real está na segunda frase.

O laboratório da Pathbit Academy usa essa mensagem para fazer três perguntas diferentes. Qual é a fila correta? Qual fila o modelo propôs? O código aceitou a proposta?

![O texto entra, o modelo propõe, a aplicação valida e escolhe a fila](https://raw.githubusercontent.com/pathbit/pathbit-academy-ai/master/0021_decisoes_tipadas/assets/01_fluxo.png)

## Transforme a pergunta em um contrato

As quatro respostas do exemplo são `billing`, `technical`, `access` e `review`. Defina o que significa cada uma. Se a pessoa quer recuperar sua conta, o pedido pertence a acesso. Um defeito no painel depois de entrar pertence a suporte técnico. Uma mensagem com dois pedidos sem prioridade definida precisa de revisão. Essa última opção merece exemplos na avaliação como qualquer outra.

Um modelo de decisão recebe o texto e a pergunta com opções. A saída pode incluir a opção escolhida e uma distribuição sobre as alternativas. Assim, o consumidor trabalha com identificadores conhecidos. Se a organização também precisa enviar uma mensagem ao cliente, a redação é uma etapa própria. A autorização do efeito, como aprovar um reembolso, pertence ao sistema que possui os dados e as permissões.

## Compare antes de substituir a regra existente

O exercício começa com Python padrão e seis chamados fictícios. Rode o caso `negation`. A regra encaminha para faturamento e o gabarito aponta suporte técnico. Rode `mixed`. O chamado menciona login e fatura, e o algoritmo envia à revisão. A regra funciona em vários casos, expõe os erros e serve como ponto de comparação para decidir se um modelo ajuda.

O mesmo programa tem um adaptador local para Laya e outro para Jev. O Laya do exemplo usa o checkpoint multilíngue via pacote Python. O Jev recebe a mesma pergunta pela API oficial da TypeSafe quando você seleciona esse modo e configura a chave. O Kev pode ser servido em loopback com uma API compatível. Seu cartão especifica inglês para o checkpoint citado. O d1 da Liquid AI vale estudar quando a decisão depende de uma imagem ou de um áudio.

Em uma execução local do Laya com os seis dados fictícios, a proposta para a mensagem da fatura foi `technical`, mas a política do laboratório pediu revisão. O modelo automatizou incorretamente dois outros tickets cujo gabarito pedia revisão. Essas saídas mostram por que a melhora de um caso precisa ser conferida junto dos erros novos.

## Leia o resultado que a aplicação vai usar

O relatório tem `candidate` e `route`. A primeira é a proposta. A segunda é o que o consumidor faria. O programa confere se a distribuição tem todas as opções, respeita a abstenção do provedor quando presente e observa o limiar e a diferença para a segunda opção. Quando o serviço falha, devolve uma rota de revisão. O método é igual para os adaptadores que produzem distribuições, mas os valores continuam dependentes de cada modelo e domínio.

Para aplicar no seu dia a dia, pegue uma decisão repetitiva que tenha quatro ou cinco destinos reais. Separe exemplos claros, ambíguos e críticos. Rotule os casos antes de olhar as previsões. Comece com uma referência simples e compare cobertura e erros antes de automatizar a fila. O módulo seguinte da série ensina como fazer essa avaliação com JSONs que você consegue inspecionar.

[Abra o módulo 0021 no catálogo da Pathbit Academy](https://github.com/pathbit/pathbit-academy-ai/blob/master/README.md).
