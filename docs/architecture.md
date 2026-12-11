# Organização do GuardAI

## Visão geral

O GuardAI é construído a partir de arquivos de instrução e conhecimento. O harness inicia o agente na pasta do projeto e utiliza o `AGENTS.md` como ponto central de orientação.

A especialização foi organizada em quatro partes:

- **Instruções centrais:** definem identidade, limites, fluxo e roteamento das skills.
- **Persona:** define tom de voz, valores e estilo de análise.
- **Conhecimento:** reúne conceitos de AppSec e referências para apoiar as respostas.
- **Skill:** descreve o processo operacional de análise de vulnerabilidades.

## Fluxo lógico

```text
Solicitação do usuário
        |
        v
AGENTS.md
        |
        +----> agent/persona.md
        |
        +----> agent/knowledge/security-basics.md
        |
        +----> skills/vulnerability-analysis/SKILL.md
                         |
                         v
                 Análise contextual
                         |
                         v
                Evidências e risco
                         |
                         v
                 Correção proposta
                         |
                         v
                 Plano de validação
```

## Por que usar arquivos Markdown?

O objetivo é especializar o comportamento do agente sem treinar um modelo. As instruções são versionáveis, fáceis de revisar e podem ser alteradas conforme a necessidade do projeto.

## Repositório de origem

A organização segue a estrutura do DIO Agent: https://github.com/digitalinnovationone/dio-agent
