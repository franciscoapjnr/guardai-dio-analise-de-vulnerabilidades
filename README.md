# GuardAI — Mentor de segurança para o DIO Agent

Criei esta extensão para ajudar quem está começando a entender uma falha e decidir o que corrigir primeiro. A skill pede o contexto que falta e organiza a análise por impacto, probabilidade e severidade.

| Arquivo | Função |
| --- | --- |
| [Skill](skills/vulnerability-analysis/SKILL.md) | Roteiro e matriz de severidade |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Como pedir e avaliar uma análise |
| [Fundamentos](agent/knowledge/security-basics.md) | Conceitos de segurança e controles |
| [Persona](agent/persona.md) | Trecho para a persona de AppSec |
| [AGENTS.md](AGENTS.md) | Registro da skill |
| [Exemplo em Python](examples/app.py) | Consulta SQL parametrizada e verificações |

## Como usar no Hermes

1. Baixe o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e configure o [Hermes](https://hermes-agent.nousresearch.com/docs).
2. Copie a skill, o arquivo de fundamentos e os exemplos para os mesmos caminhos na base. Acrescente o trecho de persona e a linha da tabela às instruções originais.
3. Abra um terminal na raiz do projeto integrado, onde está o AGENTS.md, e rode hermes.
4. Peça ao agente para revisar examples/app.py e explicar a proteção da consulta parametrizada.
5. Em outra conversa, diga que tem um Ubuntu de laboratório exposto à internet. A resposta esperada deve perguntar pelos serviços expostos, por quem precisa de acesso e pelos controles existentes antes de sugerir mudanças.

## Verificação local

Execute python examples/app.py. Os três casos passaram no Python: conta ativa, conta desativada e nome inexistente com apóstrofo. O cenário de Ubuntu é um roteiro de verificação no Hermes.

Injeção SQL é classificada como CWE-89. MITRE ATT&CK T1190 depende de evidências de exploração de aplicação voltada ao público para acesso inicial.
