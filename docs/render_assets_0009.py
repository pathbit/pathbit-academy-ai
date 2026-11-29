#!/usr/bin/env python3
"""Gerador de ativos visuais em altíssima definição para Artigo 0009 (Saída Estruturada).

Renderiza diagramas de arquitetura, comparativos e infográficos técnicos
em HTML5/CSS3 com estética premium (dark mode, glassmorphism, tipografia moderna)
e captura imagens PNG nítidas em 1920x1080 via Google Chrome headless.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Adiciona o diretório atual ao path para importar render_assets
DOCS_DIR = Path(__file__).resolve().parent
ROOT = DOCS_DIR.parent
if str(DOCS_DIR) not in sys.path:
    sys.path.insert(0, str(DOCS_DIR))

from render_assets import BASE_HEAD, render_html_to_png

TEMPLATES: dict[str, str] = {}

# ---------------------------------------------------------------------------
# FIGURA 1: Os Três Níveis de Contrato com Modelos de Linguagem
# ---------------------------------------------------------------------------
TEMPLATES["0009_saida_estruturada/assets/01.png"] = f"""{BASE_HEAD}
<body>
    <div class="header">
        <div class="header-left">
            <div class="brand-pill"><span class="dot"></span> Artigo 0009 • Saída Estruturada</div>
            <div class="title">Três formas de pedir o mesmo objeto</div>
            <div class="subtitle">O campo format muda a geração. O consumidor decide se o resultado pode seguir.</div>
        </div>
        <div class="figure-badge">Figura 1</div>
    </div>

    <div class="main-content" style="gap: 24px; align-items: stretch;">
        <!-- Nível 1 -->
        <div class="card" style="flex: 1; border-color: rgba(239, 68, 68, 0.35); background: rgba(239, 68, 68, 0.04); justify-content: space-between;">
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
                    <span class="badge" style="background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.4);">Nível 1 • Livre</span>
                    <span style="font-size: 12px; color: #94a3b8; font-weight: 600;">Prompt Only</span>
                </div>
                <div style="font-size: 20px; font-weight: 800; color: #fff; margin-bottom: 8px;">Prompt Otimista</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.6; margin-bottom: 16px;">
                    O usuário apenas instrui no prompt: <em>"Responda apenas em formato JSON"</em>. O modelo gera texto aberto sem restrição formal.
                </div>
                <div class="code-block" style="font-size: 12px; margin-bottom: 14px;">
Com certeza! Aqui está o seu JSON:
```json
{{"acao": "buscar", "id": 42}}
```
Espero ter ajudado!
                </div>
            </div>
            <div style="padding: 12px; background: rgba(239, 68, 68, 0.1); border-radius: 8px; font-size: 12.5px; color: #fca5a5; line-height: 1.5;">
                <strong>Vulnerabilidade:</strong> Delimitadores de markdown (fences), preâmbulos conversacionais, quebra de parse no backend e chaves arbitrárias.
            </div>
        </div>

        <!-- Nível 2 -->
        <div class="card" style="flex: 1; border-color: rgba(245, 158, 11, 0.35); background: rgba(245, 158, 11, 0.04); justify-content: space-between;">
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
                    <span class="badge badge-amber">Nível 2 • Modo JSON</span>
                    <span style="font-size: 12px; color: #94a3b8; font-weight: 600;">format: "json"</span>
                </div>
                <div style="font-size: 20px; font-weight: 800; color: #fff; margin-bottom: 8px;">Restrição de sintaxe</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.6; margin-bottom: 16px;">
                    O motor tenta restringir a saída a JSON. Ainda pode haver uma resposta incompleta ou sem os campos esperados.
                </div>
                <div class="code-block" style="font-size: 12px; margin-bottom: 14px;">
{{
  "ferramenta": "buscar_politica",
  "detalhes": null
}}
// ou até objeto vazio:
{{}}
                </div>
            </div>
            <div style="padding: 12px; background: rgba(245, 158, 11, 0.1); border-radius: 8px; font-size: 12.5px; color: #fcd34d; line-height: 1.5;">
                <strong>Armadilha:</strong> <code>json.loads()</code> não estoura exceção, mas faltam campos obrigatórios, tipos vêm trocados (string em vez de int) ou enums são alucinados.
            </div>
        </div>

        <!-- Nível 3 -->
        <div class="card" style="flex: 1; border-color: rgba(16, 185, 129, 0.45); background: rgba(16, 185, 129, 0.05); justify-content: space-between;">
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
                    <span class="badge badge-emerald">Nível 3 • JSON Schema</span>
                    <span style="font-size: 12px; color: #94a3b8; font-weight: 600;">format: &lt;schema&gt;</span>
                </div>
                <div style="font-size: 20px; font-weight: 800; color: #fff; margin-bottom: 8px;">Esquema da tarefa</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.6; margin-bottom: 16px;">
                    O runtime usa as regras de esquema que suporta para orientar a decodificação. O cliente aplica a validação ao objeto completo retornado.
                </div>
                <div class="code-block" style="font-size: 12px; margin-bottom: 14px;">
{{
  "tool": "buscar_politica",
  "confianca": 0.95
}}
// Objeto ilustrativo. Confira tipo e enum no cliente.
                </div>
            </div>
            <div style="padding: 12px; background: rgba(16, 185, 129, 0.12); border-radius: 8px; font-size: 12.5px; color: #6ee7b7; line-height: 1.5;">
                <strong>Próxima pergunta:</strong> este objeto representa a decisão certa para a frase recebida?
            </div>
        </div>
    </div>

    <div class="footer">
        <div><strong>Pathbit Academy AI</strong> • Engenharia de IA para Produção</div>
        <div>Figura 1. Exemplos ilustrativos de saída para leitura, estrutura e decisão em etapas.</div>
    </div>
</body>
</html>"""

# ---------------------------------------------------------------------------
# FIGURA 2: Mecanismo de Decodificação Constrangida (Grammar-Guided Sampling)
# ---------------------------------------------------------------------------
TEMPLATES["0009_saida_estruturada/assets/02.png"] = f"""{BASE_HEAD}
<body>
    <div class="header">
        <div class="header-left">
            <div class="brand-pill"><span class="dot"></span> Artigo 0009 • Saída Estruturada</div>
            <div class="title">Como Funciona a Decodificação Constrangida</div>
            <div class="subtitle">O prefixo gerado e a gramática restringem os próximos tokens candidatos</div>
        </div>
        <div class="figure-badge">Figura 2</div>
    </div>

    <div class="main-content" style="flex-direction: column; gap: 20px; justify-content: center;">
        <div style="display: grid; grid-template-columns: 1fr 60px 1.4fr 60px 1fr; align-items: center; width: 100%;">
            <!-- Passo 1 -->
            <div class="card" style="padding: 24px; border-color: rgba(59, 130, 246, 0.4);">
                <span class="badge badge-blue">Passo 1 • Predição LLM</span>
                <div style="font-size: 18px; font-weight: 800; margin: 12px 0 8px;">Cálculo dos Logits</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.5;">
                    A rede calcula uma pontuação para cada possível próximo token no vocabulário do modelo.
                </div>
                <div class="code-block" style="font-size: 11.5px; margin-top: 12px;">
"tool": [9.8],
"resposta": [8.4],
"Ol": [7.2],
"```": [6.1]
                </div>
            </div>

            <!-- Seta 1 -->
            <div style="display: flex; justify-content: center; color: #60a5fa; font-size: 28px; font-weight: 800;">→</div>

            <!-- Passo 2 -->
            <div class="card" style="padding: 24px; border-color: rgba(245, 158, 11, 0.4); background: rgba(245, 158, 11, 0.03);">
                <span class="badge badge-amber">Passo 2 • Validador de Gramática</span>
                <div style="font-size: 18px; font-weight: 800; margin: 12px 0 8px;">Filtro de candidatos</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.5;">
                    As regras suportadas pelo motor orientam o próximo token de acordo com o prefixo já escrito.
                </div>
                <div style="margin-top: 12px; padding: 10px; background: rgba(245, 158, 11, 0.1); border-radius: 8px; font-size: 12.5px; color: #fcd34d;">
                    O filtro descarta candidatos incompatíveis com o próximo trecho da gramática.
                </div>
            </div>

            <!-- Seta 2 -->
            <div style="display: flex; justify-content: center; color: #10b981; font-size: 28px; font-weight: 800;">→</div>

            <!-- Passo 3 -->
            <div class="card" style="padding: 24px; border-color: rgba(16, 185, 129, 0.4);">
                <span class="badge badge-emerald">Passo 3 • Token Selecionado</span>
                <div style="font-size: 18px; font-weight: 800; margin: 12px 0 8px;">Continuação compatível</div>
                <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.5;">
                    O próximo token pode ser apenas a primeira parte de um valor. O servidor repete a etapa até concluir ou interromper a geração.
                </div>
                <div class="code-block" style="font-size: 11.5px; margin-top: 12px;">
prefixo: {{"tool":
continuação: token compatível
                </div>
            </div>
        </div>

        <div style="display: flex; gap: 18px; background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 18px 24px; align-items: center;">
            <div style="font-size: 32px;">💡</div>
            <div style="font-size: 14px; color: #cbd5e1; line-height: 1.6;">
                <strong>No consumidor:</strong> valide o objeto completo e aplique as regras da decisão. O exemplo de pontuações acima é ilustrativo.
            </div>
        </div>
    </div>

    <div class="footer">
        <div><strong>Pathbit Academy AI</strong> • Engenharia de IA para Produção</div>
        <div>Figura 2. A restrição opera na escolha do próximo token ao longo da geração.</div>
    </div>
</body>
</html>"""

# ---------------------------------------------------------------------------
# FIGURA 5: Padrão Arquitetural de Integração em Produção
# ---------------------------------------------------------------------------
TEMPLATES["0009_saida_estruturada/assets/05.png"] = f"""{BASE_HEAD}
<body>
    <div class="header">
        <div class="header-left">
            <div class="brand-pill"><span class="dot"></span> Artigo 0009 • Saída Estruturada</div>
            <div class="title">Arquitetura de Integração de Saída Estruturada</div>
            <div class="subtitle">Trate a saída do modelo como uma proposta a ser validada antes do efeito no sistema</div>
        </div>
        <div class="figure-badge">Figura 5</div>
    </div>

    <div class="main-content" style="flex-direction: column; gap: 20px; justify-content: center;">
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 16px; width: 100%;">
            <div class="card" style="padding: 22px; border-color: rgba(59, 130, 246, 0.4);">
                <div style="font-size: 12px; font-weight: 700; color: #60a5fa; text-transform: uppercase;">1. Definição do Contrato</div>
                <div style="font-size: 16px; font-weight: 800; margin: 8px 0;">Pydantic / JSON Schema</div>
                <div style="font-size: 13px; color: #94a3b8; line-height: 1.5;">Defina os campos esperados, tipos, limites e enums da operação.</div>
            </div>

            <div class="card" style="padding: 22px; border-color: rgba(245, 158, 11, 0.4);">
                <div style="font-size: 12px; font-weight: 700; color: #fbbf24; text-transform: uppercase;">2. Injeção no Motor</div>
                <div style="font-size: 16px; font-weight: 800; margin: 8px 0;">Ollama format=&lt;schema&gt;</div>
                <div style="font-size: 13px; color: #94a3b8; line-height: 1.5;">O runtime restringe a geração segundo as regras que suporta.</div>
            </div>

            <div class="card" style="padding: 22px; border-color: rgba(16, 185, 129, 0.4);">
                <div style="font-size: 12px; font-weight: 700; color: #34d399; text-transform: uppercase;">3. Validação no cliente</div>
                <div style="font-size: 16px; font-weight: 800; margin: 8px 0;">Leitura, esquema e política</div>
                <div style="font-size: 13px; color: #94a3b8; line-height: 1.5;">O consumidor verifica o envelope, o objeto e a escolha antes de enviar o pedido.</div>
            </div>

            <div class="card" style="padding: 22px; border-color: rgba(139, 92, 246, 0.4);">
                <div style="font-size: 12px; font-weight: 700; color: #c084fc; text-transform: uppercase;">4. Trilha de Auditoria</div>
                <div style="font-size: 16px; font-weight: 800; margin: 8px 0;">Decisão registrada</div>
                <div style="font-size: 13px; color: #94a3b8; line-height: 1.5;">Registre o estágio, a versão do esquema e o identificador da operação.</div>
            </div>
        </div>

        <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 14px; padding: 20px 28px;">
            <div style="font-size: 15px; font-weight: 700; color: #f1f5f9; margin-bottom: 8px;">A operação tem sua própria fronteira</div>
            <div style="font-size: 13.5px; color: #94a3b8; line-height: 1.6;">
                Uma escrita depende da política, das permissões do chamador e da idempotência. Trate formato incorreto, decisão inválida e timeout separadamente.
            </div>
        </div>
    </div>

    <div class="footer">
        <div><strong>Pathbit Academy AI</strong> • Engenharia de IA para Produção</div>
        <div>Figura 5. Caminho de uma proposta de decisão até o efeito no sistema.</div>
    </div>
</body>
</html>"""

def render_all() -> None:
    from measured_assets import overrides
    measured_templates = {
        path: html for path, html in overrides().items()
        if path.startswith("0009_saida_estruturada/")
    }
    templates = {**TEMPLATES, **measured_templates}
    print(f"Renderizando {len(templates)} ativos visuais para 0009_saida_estruturada...")
    for rel_path, html in templates.items():
        output_png = ROOT / rel_path
        render_html_to_png(html, output_png)
    print("Ativos do artigo 0009 renderizados com sucesso!")


if __name__ == "__main__":
    render_all()
