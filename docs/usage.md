# Utilização do GuardAI

## Pré-requisitos

- Repositório do GuardAI disponível localmente.
- Harness compatível com instruções `AGENTS.md`.
- Hermes instalado e configurado conforme a documentação oficial.

Documentação do Hermes: https://hermes-agent.nousresearch.com/docs

## Abrir o projeto

Inicie o harness com a pasta raiz `guardai-appsec-agent` como diretório de trabalho. É nessa pasta que se encontra o `AGENTS.md`.

A partir daí, o agente deve utilizar as instruções centrais, a persona, a base de conhecimento e a skill declarada no projeto.

## Solicitações para experimentar

### Revisão de código

```text
Analise este trecho de código da minha aplicação. Identifique possíveis vulnerabilidades, indique as evidências e explique o impacto. Antes de sugerir testes, confirme o contexto e o escopo.
```

### Análise de SQL Injection

```text
Revise a implementação de login do laboratório. Explique por que a concatenação de strings em uma consulta SQL é perigosa e mostre como corrigir usando parâmetros vinculados.
```

### Revisão de configuração

```text
Quero revisar uma configuração de servidor que administro. Faça primeiro as perguntas necessárias sobre sistema operacional, exposição, finalidade e autorização. Depois organize os riscos e as correções por prioridade.
```

### Analisar o código vulnerável

```text
Analise a implementação de login em lab/app_vulnerable.py. Mostre onde a entrada do usuário é incorporada à consulta SQL, explique a causa do SQL Injection e quais impactos essa falha pode ter. Relacione o achado à CWE correspondente e, se o cenário realmente se enquadrar, indique a técnica MITRE ATT&CK aplicável. Considere que o código está em um laboratório local autorizado.
```

### Revisar a correção

Depois de analisar a primeira implementação, peça ao agente para revisar `lab/app_corrigido.py`:

```text
Revise a versão corrigida. Verifique se a consulta parametrizada separa os valores da instrução SQL, compare com a implementação anterior e indique quais verificações devem ser feitas para confirmar a correção sem afetar o comportamento normal do login.
```

### Verificar a coleta de contexto

```text
Tenho um servidor Ubuntu de laboratório que simula um serviço exposto à internet. Antes de recomendar qualquer comando ou procedimento, faça as perguntas necessárias para entender o objetivo do servidor, os serviços ativos, a exposição, os controles existentes e o escopo autorizado. Não presuma informações que ainda não forneci.
```

## Executar o laboratório

As instruções específicas estão em [lab/README.md](../lab/README.md). O laboratório utiliza Flask e SQLite, com dados fictícios e serviços limitados ao endereço local.

## Recomendações

- Não cole tokens, senhas ou chaves no chat.
- Utilize cópias de código sem dados confidenciais.
- Informe se o ambiente é laboratório, homologação ou produção.
- Não execute instruções de teste em sistemas sem autorização.
