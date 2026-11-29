# Seu modelo encaminha muitos chamados. Quantos entram na fila errada?

Neste exercício, o limiar de 0,70 deixa passar seis de oito chamados. Três saem para a fila errada, incluindo um crítico. Ao subir para 0,85, três continuam automáticos e um erro permanece com pontuação 0,90.

![Tabela de cobertura e erros em dois limiares](https://raw.githubusercontent.com/pathbit/pathbit-academy-ai/master/0022_avaliacao_decisoes/assets/01_cobertura.png)

Os números são dados didáticos, com gabarito e distribuições publicados. Dá para reproduzir sem chave ou modelo com `python3 0022_avaliacao_decisoes/src/evaluate.py`.

Depois, use a mesma avaliação com as saídas de Laya ou Jev. Meça três coisas antes de ligar o encaminhamento: cobertura, erro entre decisões automáticas e erros críticos. Registre também quem recebe os casos que vão para revisão.

#AvaliacaoDeIA #ModelosDeDecisao #EngenhariaDeSoftware
