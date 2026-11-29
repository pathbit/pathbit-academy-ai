# Modelos de decisão no suporte. Da mensagem à fila com Laya, Jev e Kev

Um suporte recebe a seguinte mensagem: “A fatura está certa. O painel fecha sozinho sempre que abro a área de pedidos.” Um classificador por palavras-chave vê “fatura” e encaminha o chamado para faturamento. A equipe abre a conversa, descobre que o cliente enfrenta uma falha técnica e transfere o chamado. O texto já explicava isso. A regra capturou o assunto citado e perdeu o assunto que exigia ação.

Este artigo começa com essa falha e termina com um pequeno contrato de triagem que você pode usar para avaliar uma integração. O exercício local funciona com Python e dados fictícios. Depois, a mesma pergunta pode ser executada com Laya, com Jev pela API da TypeSafe ou com um Kev servido na sua máquina. Em qualquer modo, o programa imprime uma proposta de encaminhamento e seu motivo. O efeito no sistema de chamados fica sob responsabilidade da aplicação.

![Estado do chamado, proposta do modelo, política da aplicação e fila esperada](../assets/01_fluxo.png)

> Figura 1. A saída do exemplo representa o que a aplicação encaminharia. Uma falha de contrato ou uma decisão ambígua leva à revisão.

Se você já acompanhou o [0009, Saída Estruturada](../../0009_saida_estruturada/article/ARTICLE.md), conhece a diferença entre objeto válido e decisão correta. Aqui a saída tem um espaço menor: o identificador de uma fila e uma distribuição sobre opções declaradas. A comparação continua verificando o significado.

## Escreva a pergunta que a operação realmente faz

“Classifique o texto” abre espaço para área, urgência, sentimento ou tema. O nosso consumidor só consegue usar uma coisa: qual equipe deve tratar o pedido principal? Deixe os identificadores estáveis e escreva descrições que mostrem a fronteira de cada fila.

| Identificador | Quando usar | Exemplo |
| --- | --- | --- |
| `billing` | O pedido trata de cobrança, fatura, pagamento ou estorno | “Me cobraram em duplicidade.” |
| `technical` | O pedido descreve falha, indisponibilidade ou defeito | “O painel fecha ao abrir pedidos.” |
| `access` | O pedido trata de autenticação ou recuperação de acesso | “Perdi o segundo fator ao trocar de celular.” |
| `review` | Faltam dados ou há duas solicitações sem prioridade clara | “Meu login falha e a fatura veio errada.” |

A fila mais abrangente precisa de uma fronteira. Se todo ticket com “erro de login” puder entrar em técnico ou acesso, dois avaliadores humanos podem marcar respostas diferentes com razão. Combine que o pedido de recuperar conta pertence a acesso. Um erro do painel depois da autenticação segue para suporte técnico. Uma mudança nessa regra altera o gabarito e deve aparecer na versão da pergunta.

Use uma pergunta de escolha quando houver opções discretas. Uma pergunta de sim ou não cabe para “este chamado pede estorno?”. Uma pergunta ordinal cabe quando há uma escala descrita, por exemplo “pode aguardar”, “afeta uma tarefa” e “bloqueia a operação”. A TypeSafe chama essas primitivas de `Choice`, `Noul` e `Score`. O laboratório usa apenas `choice` para manter uma saída única por chamado. [Primitivas do Jev](https://docs.typesafe.ai/primitives).

### O que acontece durante a inferência

Em uma chamada de chat com esquema, você pede que o modelo gere uma resposta no formato escolhido. O motor entrega texto ou um objeto estruturado e o consumidor interpreta o conteúdo. No modelo de decisão, a pergunta e as opções entram na inferência. Um mecanismo de leitura devolve valores sobre essas opções. Projetos diferentes fazem isso com encoders ou com um backbone causal executado somente na etapa de entrada, seguido de uma cabeça de decisão. O formato HTTP pode voltar em JSON nos dois casos. Ele, sozinho, não identifica o mecanismo.

Uma passagem de inferência continua tendo custo. O tamanho da entrada, o número de opções, a preparação dos tensores e o hardware influenciam uma execução local. Na API, rede, fila e processamento do serviço também entram na espera do cliente. Meça a operação que você vai colocar no fluxo. [Repo do Laya](https://github.com/NandhaKishorM/laya), [cartão técnico do Kev-0.8B](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md), [modelos e limites da TypeSafe](https://docs.typesafe.ai/models).

## Comece por uma referência que se explica sozinha

O modo `rules` normaliza acentos, compara palavras inteiras e reúne as filas que apareceram nas pistas. Uma fila identificada segue adiante. Zero filas ou várias filas vão para revisão. O resultado registra `candidate`, `route` e `reason`. A regra devolve `probabilities: null` porque ela apenas encontra pistas.

## Show-Me-The-Code

### 1. Confira a referência local

Abra um terminal na raiz da Academy IA. Use Python 3.10 ou posterior para a referência. Os comandos dos próximos passos usam Bash ou Zsh. No PowerShell, use `py -3` e troque `.venv/bin/python` por `.venv\Scripts\python.exe`.

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --case negation
python3 0021_decisoes_tipadas/src/route_tickets.py --case mixed
```

O primeiro caso imprime `candidate: billing` e `route: billing`. Em [`tickets.json`](../data/tickets.json), o gabarito é `technical`. O segundo imprime `route: review` e `reason: ambiguous_or_no_rule`. O teste ensina dois comportamentos distintos, um erro automático que o gabarito detecta e um caso corretamente enviado à revisão. O JSON inclui duração local para diagnóstico. A comparação didática usa rotas e motivos, que são estáveis.

![A palavra fatura envia o caso negation para billing embora o gabarito seja technical](../assets/02_negacao.png)

> Figura 2. A regra identificou uma palavra que o cliente usou para excluir a cobrança do problema. O erro continua visível nos dados do exercício.

Rode os seis casos sem `--case` para observar os demais. A regra resolve diretamente cobrança duplicada, indisponibilidade e recuperação de senha. O caso sem detalhe também segue para revisão. Essa referência ajuda a justificar uma troca de tecnologia. Qualifique o ganho nos casos em que a regra costuma errar e confira se a troca preserva os casos que já funcionam.

### 2. Use um modelo de decisão local

O arquivo [`route_tickets.py`](../src/route_tickets.py) constrói um único contrato `queue` com pergunta e quatro critérios. Cada adaptador recebe o mesmo texto e o mesmo conjunto de respostas possíveis. O laboratório envia apenas `text` ao provedor. `id`, gabarito e marca de criticidade ficam na avaliação local.

#### Laya na própria máquina

O Laya oferece runtime e checkpoints abertos. Para os textos deste exemplo, a implementação chama `Router.predict(..., model="multilingual")` explicitamente. Isso deixa a escolha de checkpoint fora da heurística de detecção de idioma. A primeira chamada pode carregar ou baixar os pesos. Depois, o objeto `Router` pode reaproveitar o modelo entre as requisições. Confira a versão do pacote e a revisão do modelo antes de comparar rodadas.

Instale [uv](https://docs.astral.sh/uv/getting-started/installation/) para preparar o ambiente do Laya. Execute na raiz da Academy.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya --case negation --require-inference
```

Confira `backend: laya`, uma `candidate` válida e a `route` aplicada. Se a candidata for `technical` e a rota for `review`, leia `reason` para entender a abstenção. Uma candidata nula indica que o modelo falhou. Com `--require-inference`, o comando também retorna código 1 nesse caso. [Quickstart do Laya](https://github.com/NandhaKishorM/laya#quickstart).

### 3. Rode Kev localmente

O cartão do **Kev-0.8B** descreve um modelo local, com pesos de adaptação sobre Qwen3.5 e uma cabeça de escolha. O servidor fornece uma API compatível com System One. Abra um segundo terminal fora da pasta da Academy. Com [uv](https://docs.astral.sh/uv/getting-started/installation/) e um ambiente compatível com o cartão, suba o servidor em um terminal. No Apple Silicon, o servidor seleciona MLX. Ele baixa os pesos na primeira execução.

```bash
git clone https://github.com/jaredpalmer/kev.git
cd kev
git checkout --detach 556167b5b151152cb4101629e25d883e9ead5094
uv sync --extra serve --frozen
uv run --extra serve --frozen python -m kev.serve \
  --run jaredpalmer/kev-0.8b@bf75a6a8848ea6960ff2ed108d9ed44c2941174f \
  --host 127.0.0.1 --port 8008
```

Espere o servidor registrar `Uvicorn running on http://127.0.0.1:8008`. Volte ao terminal na raiz da Academy e execute o cliente.

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en \
  --dataset 0021_decisoes_tipadas/data/tickets.en.json --case negation --require-inference
```

O cartão do checkpoint indica inglês. O comando usa um chamado com o mesmo gabarito da frase em português e envia a pergunta e as descrições das filas em inglês. Em uma execução com os pesos reais no Apple Silicon, `technical` foi a candidata com 0,5906 e a política registrou `review` por ficar abaixo de 0,70. Compare `candidate`, `reason` e `route` na sua rodada. A API compatível reduz o trabalho de adaptação do cliente. Você ainda precisa validar nomes de campos, limites e comportamento. [Cartão do Kev-0.8B](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md).

### 4. Jev pela API da TypeSafe

O adaptador usa a API oficial `POST /v1/systemone` do domínio da TypeSafe. O ID padrão `jev-1.14.0` documenta a versão escolhida para este exemplo. Configure `TYPESAFE_API_KEY` no ambiente e teste primeiro um chamado fictício.

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --backend jev --case negation --require-inference
```

A resposta de escolha tem o campo `choice` e uma distribuição `probabilities`. A documentação também define `confidence` a partir da distribuição. Este exercício calcula sua regra a partir da maior probabilidade e da distância para a segunda, o que facilita a leitura do relatório dos diferentes adaptadores. Esse critério precisa ser calibrado com dados locais para se tornar uma política operacional. Consulte o console do fornecedor para uso e cobrança antes de ampliar o teste. Escolha os campos do chamado que a organização autoriza enviar. [Choice na documentação TypeSafe](https://docs.typesafe.ai/primitives/choice), [versões e preços do Jev](https://docs.typesafe.ai/models).

## Avalie outros modelos para outros tipos de entrada

A família **Liquid d1**, por exemplo o `d1-omni-600M`, oferece um candidato quando o estado inclui imagem ou áudio além de texto. A licença, o suporte de idioma por modalidade e o modo de execução fazem parte da escolha. O cartão do modelo documenta as interfaces e as condições de uso. O adaptador deste exercício cobre texto. Compare d1 separadamente quando o anexo trouxer a informação necessária para decidir. [Cartão do Liquid d1-omni-600M](https://huggingface.co/LiquidAI/d1-omni-600M).

## Leia uma execução local caso a caso

Em uma conferência com Laya 0.5.6 e o checkpoint multilíngue, o caso `negation` propôs `technical` e a política final encaminhou a mensagem para revisão. Nos casos `mixed` e `vague`, a política aceitou propostas específicas embora o gabarito pedisse revisão. A mesma configuração melhorou a candidata da frase com negação e introduziu erros automáticos em outros exemplos. O recorte tem seis entradas fictícias. Use-o para exercitar o relatório e use sua amostra inédita para avaliar a implantação.

## Coloque a política ao lado da aplicação

O programa aceita somente as quatro opções declaradas. Para um modelo, a distribuição deve conter exatamente essas opções, números de zero a um e total próximo de um. A seguir, a regra do exemplo exige probabilidade de pelo menos `0,70` e distância de pelo menos `0,15` para a segunda opção. Regras aplicadas no mesmo ponto protegem o restante do fluxo de campos faltando e versões incompatíveis.

Quando a chamada falhar ou a distribuição não passar na validação, a rota é `review` com o tipo de falha e sem uma candidata válida. Por padrão, o comando devolve código 1 se todos os casos falharem. Com `--require-inference`, basta uma previsão inválida para retornar 1. Uma abstenção válida mantém o relatório disponível e pode ser tratada pela fila humana. O consumidor lê esse estado diretamente no JSON e decide o próximo passo.

No suporte real, associe a rota a uma tabela explícita de filas. Se um pedido exige reembolso, o classificador pode mandar para faturamento, mas a autorização do reembolso ainda verifica conta, saldo, políticas e pessoa autorizada. O [módulo de aprovação e idempotência](../../0011_aprovacao_idempotencia/article/ARTICLE.md) tem um exemplo que separa proposta e execução. A triagem deste artigo termina antes do efeito de escrita.

## Leve um caso real de volta ao exercício

A pergunta, as descrições das filas e as palavras da referência ficam em [`data/criteria.json`](../data/criteria.json). Edite uma cópia para ajustar as descrições ao seu domínio. Se mudar os identificadores ou o número de opções, atualize ambos os idiomas, o gabarito e os testes.

Pegue um fluxo de repetição alta. Pode ser escolher a fila de um chamado, marcar o responsável por revisar uma falha de integração ou priorizar uma fila de tarefas. Separe exemplos de casos fáceis, frases com negação, frases que mencionam dois problemas e entradas insuficientes. Peça que alguém rotule os casos sem ver a previsão.

Comece com a referência que o time consegue manter. Rode o modelo que cabe nas restrições de dados e ambiente. Inspecione o que mudou caso a caso. Em seguida, use o [0022, Avaliação de modelos de decisão](../../0022_avaliacao_decisoes/article/ARTICLE.md) para medir cobertura, erros automáticos, casos críticos e estabilidade ao inverter a ordem das opções. A decisão de automatizar depende do que acontece aos chamados quando você põe o roteiro em uso.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
