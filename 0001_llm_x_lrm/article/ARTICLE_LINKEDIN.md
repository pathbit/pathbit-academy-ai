# LLM ou LRM? Como escolher entre velocidade de linguagem e raciocínio profundo em produção

[English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.es.md)

Grande parte das discussões sobre Inteligência Artificial aplicada à engenharia de software ainda trata qualquer modelo gerativo sob o mesmo rótulo genérico de modelo de linguagem. Equipes inteiras desenham fluxos agênticos, bots de suporte ou motores de automação assumindo que um modelo treinado para prever a próxima palavra é capaz de raciocinar com rigor lógico diante de problemas encadeados. Essa simplificação cobra um preço alto em produção, manifestando-se em alucinações confiantes, quebra de contratos de dados e custos imprevisíveis de infraestrutura.

Os chamados Large Reasoning Models (LRMs), como as famílias OpenAI o1, DeepSeek-R1 e QwQ, continuam sendo modelos de linguagem. O nome destaca treinamento e estratégias de inferência orientados a problemas de múltiplas etapas, não uma arquitetura oposta à dos LLMs. A decisão prática é quanto orçamento de computação dedicar ao problema antes de entregar a resposta.

Compreender esse trade-off é uma decisão de arquitetura: avaliar qualidade, latência e custo no seu caso de uso. Um modelo conversacional também pode resolver problemas lógicos, e um modelo de raciocínio também pode errar. O objetivo não é escolher uma sigla, mas medir qual configuração cumpre o contrato do produto.

---

## Pré-requisitos obrigatórios

[Python 3.13 ou 3.14](https://www.python.org/downloads/)

[Instalação e configuração do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.md)

## O erro conceitual e a física da geração autorregressiva

Para entender onde a fronteira se estabelece, é preciso olhar para a mecânica de inferência de um Large Language Model padrão.

Um LLM autorregressivo estima a distribuição do próximo **token** - uma unidade que pode representar uma palavra, parte dela ou pontuação - a partir dos tokens anteriores. A seleção pode usar amostragem ou uma estratégia gulosa; não é sempre a palavra mais provável. O custo de cada passo depende da arquitetura, do comprimento do contexto, do cache KV e do hardware. Portanto, não é constante nem idêntico para qualquer posição da sequência.

A analogia com o Sistema 1 da psicologia ajuda a explicar respostas rápidas, mas não descreve literalmente o funcionamento de uma rede neural. LLMs podem resumir, traduzir e encadear raciocínios; o desempenho depende do treinamento, do prompt e da tarefa. Fluência não é prova de correção.

O gargalo aparece quando a resposta exige preservar várias restrições ao longo da geração. Um passo incorreto pode contaminar os seguintes. Decomposição, ferramentas de cálculo, verificadores e tentativas adicionais ajudam a reduzir esse risco, inclusive com modelos que não são comercializados como modelos de raciocínio.

---

## A ascensão dos modelos de raciocínio e a computação em tempo de inferência

Os Large Reasoning Models atacam essa limitação alterando a curva de escalabilidade do aprendizado de máquina. Durante anos, a indústria seguiu a lei de escala baseada em aumentar o tamanho dos modelos e o volume dos dados de pré-treinamento. Os LRMs exploram uma nova dimensão: o escalonamento do processamento durante a inferência (conhecido como test-time compute).

Modelos de raciocínio podem produzir tokens intermediários antes da resposta final e aprender estratégias de revisão. Isso não significa que cada execução realize busca explícita, backtracking ou verificação formal. O texto de raciocínio exposto pode ser incompleto ou não refletir fielmente o processo; avalie o resultado e ferramentas de verificação.

Treinamento supervisionado e aprendizado por reforço com resultados verificáveis podem melhorar raciocínio. As receitas variam por modelo, e prompts de decomposição também podem ajudar. Não há garantia de autocorreção: recompensas, dados e testes determinam o que foi aprendido.

“Sistema 2” é uma analogia para modelos que podem empregar mais computação antes da resposta. Aumentar esse orçamento pode ajudar em algumas tarefas, e o resultado ainda precisa de verificação externa.

---

## O perigo da confusão técnica em sistemas corporativos

Confundir essas duas classes de modelos no desenho de uma solução corporativa compromete diretamente a confiabilidade do software e o orçamento da empresa.

Quando um desenvolvedor utiliza um LLM convencional para auditar cláusulas contratuais interdependentes, reconciliar lançamentos contábeis ou projetar migrações de esquemas de banco de dados, o sistema frequentemente falha de forma silenciosa. O texto devolvido possui gramática irretocável e tom assertivo, mas as premissas matemáticas e lógicas subjacentes contêm erros factuais que passam despercebidos até gerarem incidentes operacionais.

Usar mais computação em toda requisição também pode aumentar a latência e o custo de tarefas simples, como triagem de atendimento, busca de uma política e formatação de e-mails. Meça qualidade, latência e uso de tokens com as mesmas entradas antes de decidir.

---

## Comparativo arquitetural e funcional

Para consolidar as diferenças de engenharia, podemos analisar os modelos sob cinco dimensões práticas de operação:

Em geração conversacional e transformação de texto, uma configuração com menor orçamento de inferência pode atender bem a metas de latência e vazão. A adequação depende do modelo e da carga de trabalho. Inclua exemplos com restrições encadeadas quando o fluxo exigir esse comportamento.

Um modelo de raciocínio pode empregar computação extra para resolver uma tarefa em várias etapas. Técnicas de treino e contabilização de tokens variam por modelo e provedor. Compare acertos verificáveis, falhas e latência observada para entender se esse orçamento ajuda.

Para redigir um resumo executivo, compare fidelidade ao documento e facilidade de revisão. Em uma simulação com várias dependências, prepare cenários de referência e valide os resultados com uma ferramenta de cálculo. Use os erros observados para decidir se a tarefa se beneficia de mais computação.

---

## Impacto real no ciclo de vida de um projeto

Imagine a construção de uma plataforma financeira para análise de crédito e atendimento bancário.

Se o cliente precisa saber o horário de uma agência, a aplicação pode recuperar a informação vigente e testar um modelo compacto. Meça a resposta completa desde a consulta ao corpus, pois a busca também afeta o tempo percebido.

Em uma simulação financeira com várias restrições, teste uma configuração de raciocínio contra cenários com resultados conhecidos. Registre entradas, regras e cálculos validados para que uma pessoa possa revisar o resultado.

![Arquitetura e Decisão Técnica: LLM vs LRM](https://raw.githubusercontent.com/pathbit/pathbit-academy-ai/master/0001_llm_x_lrm/assets/05_arquitetura_llm_vs_lrm.png)

> Figura 1. Arquitetura de decisão técnica mostrando o roteamento inteligente entre modelos de linguagem rápidos e motores de raciocínio profundo.

Se os testes mostrarem ganhos em tarefas diferentes, a triagem de intenção pode direcionar cada requisição para a configuração adequada.

---

## Princípios para tomada de decisão técnica

A experiência acumulada em esteiras reais de desenvolvimento aponta três diretrizes objetivas para evitar desperdício de tempo e recursos:

Primeiro, defina a natureza do problema antes de selecionar o modelo. Pergunte se a tarefa exige criatividade linguística, síntese e velocidade, ou se depende de dedução lógica passo a passo com tolerância zero a inconsistências. Se a resposta demandar precisão matemática ou respeito estrito a regras lógicas, a velocidade deve ser secundária e o raciocínio deve ser priorizado.

Segundo, valide o desempenho com os dados reais da sua operação. Resultados apresentados em demonstrações comerciais ou tabelas teóricas de benchmark raramente refletem os desafios de dados ruidosos, contratos incompletos e peculiaridades de processos corporativos. Submeta ambos os modelos a cenários adversos do seu próprio produto para medir taxas reais de acerto, tempo percebido pelo usuário e custos de execução.

Terceiro, rejeite a tentação de usar tecnologias complexas como argumento de marketing. Nenhum cliente corporativo mantém um contrato porque o software utiliza a sigla da moda em seus materiais de venda. O valor percebido depende exclusivamente da estabilidade do sistema, da velocidade de entrega e da capacidade de resolver a dor do negócio com previsibilidade financeira.

---

## Execução prática do laboratório passo a passo

O notebook compara `openai/gpt-oss-20b` com esforço baixo e `openai/gpt-oss-120b` com esforço alto via Groq. **Ambos são modelos de raciocínio**: o experimento varia tamanho e esforço ao mesmo tempo, portanto não isola uma diferença causal entre LLM e LRM. O modo explícito `LAB_PROVIDER=ollama` usa Qwen 0.5B/1.5B como baseline local para testar o fluxo sem chave; não substitui a avaliação dos modelos Groq.

A execução do experimento local pode ser feita pelo terminal seguindo os passos de configuração:

```bash
cd pathbit-academy-ai/0001_llm_x_lrm

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export GROQ_API_KEY="sua_chave_groq"
python src/main.py --check
```

Caso prefira rodar a análise de forma visual e interativa com gráficos e saída detalhada de tokens gerados, abra o notebook interativo:

```bash
LAB_PROVIDER=ollama jupyter notebook notebooks/comparacao_llm_lrm.ipynb
```

O laboratório também pode ser executado diretamente em nuvem sem instalação local por meio do Google Colab acessando o notebook pelo repositório oficial da Pathbit Academy no GitHub.

---

## Conclusão e continuidade na trilha de arquitetura de IA

Compreender o papel do modelo de raciocínio é o primeiro degrau para desenhar sistemas corporativos estáveis. À medida que os sistemas avançam para além da simples geração de texto, surge a necessidade de alimentar esses modelos com documentos da empresa de forma rápida e relevante.

No [Artigo 0002 (Embeddings e Vetorização)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE.md), exploramos os fundamentos matemáticos que transformam textos e documentos em espaços vetoriais contínuos, viabilizando busca semântica em milissegundos e abrindo caminho para a construção de arquiteturas completas de RAG.

---

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.md)

### Opção 2. Reproduza o caso em uma cópia do laboratório

Abra o notebook em uma cópia do repositório para manter os artefatos da sua cópia de trabalho.

Compare latência e qualidade nas mesmas entradas. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/notebooks/comparacao_llm_lrm.ipynb)

### Como conferir o resultado

Na célula “Confira a comparação”, as duas configurações recebem a mesma entrada. A saída deve conter texto e os tempos devem ser positivos. Use o gabarito do cenário para comparar a qualidade e mantenha a latência como uma medida separada.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE.md#como-conferir-o-resultado).

## Referências

- [Anthropic: pesquisas sobre modelos de raciocínio e cadeias de pensamento](https://www.anthropic.com/research/reasoning-models-dont-say-think)
- [OpenAI: documentação oficial sobre modelos de raciocínio da família o1](https://platform.openai.com/docs/guides/reasoning)
- [DeepSeek: relatório técnico do modelo de raciocínio DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1)
- [Groq Cloud: documentação de inferência em unidades de processamento LPU](https://console.groq.com/docs)
- [Sutton, Richard: The Bitter Lesson (ensaio sobre computação geral em inteligência artificial)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

---

Repositório oficial no GitHub no endereço <https://github.com/pathbit/pathbit-academy-ai> no módulo 0001_llm_x_lrm.

#InteligenciaArtificial #LLM #LRM #DeepSeekR1 #OpenAIo1 #Groq #EngenhariaDeSoftware #PathbitAcademy

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
