# GuardAI AppSec Agent

Agente de IA especializado em análise e triagem de vulnerabilidades em aplicações, com foco em AppSec, contexto do ambiente e orientação de correções.

O GuardAI é uma especialização do DIO Agent. A proposta é transformar o agente em um apoio para revisão de segurança durante o desenvolvimento, seguindo uma sequência de análise antes de sugerir mudanças: entender o cenário, identificar o problema, avaliar o risco, explicar a correção e orientar a validação.

## Objetivos

- Analisar vulnerabilidades comuns em aplicações.
- Explicar a causa técnica e o possível impacto de cada falha.
- Considerar contexto, exposição e controles existentes antes de avaliar severidade.
- Recomendar correções aplicáveis e justificadas.
- Incentivar a validação da correção em ambiente controlado.

## Especialização

A skill principal é `vulnerability-analysis`. Ela orienta o agente a:

1. Coletar informações sobre aplicação, tecnologia, ambiente e autorização.
2. Identificar evidências e diferenciar fatos de hipóteses.
3. Explicar o cenário de risco sem assumir condições não informadas.
4. Avaliar impacto, probabilidade e severidade de forma contextual.
5. Recomendar medidas de correção e prevenção.
6. Definir como verificar se a correção resolveu o problema.

A base de conhecimento reúne conceitos de vulnerabilidade, ameaça, risco, confidencialidade, integridade, disponibilidade, SQL Injection e práticas de desenvolvimento seguro.

## Estrutura do repositório

```text
guardai-appsec-agent/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── web-search/SKILL.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── lab/
│   ├── README.md
│   ├── app_vulnerable.py
│   ├── app_corrigido.py
│   └── requirements.txt
└── docs/
    ├── architecture.md
    ├── glossary.md
    ├── security-review.md
    ├── usage.md
    ├── validation-results.md
    └── youcom-mcp.md
```

## Base utilizada

O projeto parte da estrutura e das convenções do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), mantido pela Digital Innovation One. O repositório original utiliza `AGENTS.md` como ponto central de instruções, `agent/persona.md` para definir o comportamento e `skills/` para procedimentos especializados.

Esta versão adiciona uma especialização de AppSec e um laboratório local para demonstrar SQL Injection e sua correção com consultas parametrizadas.

## Skills mantidas do DIO Agent

As skills originais de plano de estudos, explicação de conceitos, revisão de portfólio, pesquisa na web e apoio aos desafios foram mantidas. A skill `vulnerability-analysis` foi adicionada para a especialização em AppSec.

## Melhoria adicionada

Além da análise de vulnerabilidades, o GuardAI incorpora uma etapa obrigatória de entendimento do contexto antes de orientar ações. A avaliação diferencia evidências de hipóteses e justifica impacto, probabilidade e severidade. O agente também explica a diferença entre classificações CWE e técnicas MITRE ATT&CK.

## Ambiente

A pasta `lab/` contém uma aplicação didática mínima em Flask e SQLite. Para preparar o ambiente:

```bash
cd lab
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

Instale a dependência:

```bash
python -m pip install -r requirements.txt
```

Consulte [docs/usage.md](docs/usage.md) para os comandos de execução e os cenários de laboratório.

## Como integrar ao DIO Agent

O harness deve abrir a pasta raiz deste repositório, onde está o arquivo `AGENTS.md`. Harnesses compatíveis com esse padrão leem as instruções e usam os caminhos declarados para localizar persona, conhecimento e skills.

A instalação e a inicialização do Hermes devem seguir a documentação oficial: https://hermes-agent.nousresearch.com/docs

## Laboratório de SQL Injection

O arquivo `lab/app_vulnerable.py` contém uma rota de login didática que monta a instrução SQL por concatenação de strings. Ela existe exclusivamente para demonstrar o problema em banco SQLite local, com dados fictícios.

O arquivo `lab/app_corrigido.py` usa parâmetros vinculados na consulta SQL. Essa é a abordagem recomendada para separar a instrução SQL dos valores fornecidos pelo usuário.

**Use somente em localhost e com os dados de demonstração incluídos.** Não publique a aplicação vulnerável em uma rede ou servidor acessível externamente.

## Validação prática

Os testes do laboratório foram realizados em ambiente local e concluídos sem problemas. A aplicação vulnerável apresentou o comportamento esperado para a demonstração de SQL Injection, e a análise do GuardAI identificou a falha e orientou a correção com consulta parametrizada.

Após a alteração, a implementação corrigida foi revisada novamente. O agente também foi utilizado com a skill de análise de vulnerabilidades e solicitou contexto antes de orientar ações.

O detalhamento das verificações está em [docs/validation-results.md](docs/validation-results.md).

## Referências

- DIO Agent: https://github.com/digitalinnovationone/dio-agent
- Hermes Agent: https://hermes-agent.nousresearch.com/docs
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- Flask: https://flask.palletsprojects.com/
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
