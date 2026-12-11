# Resultado da validação prática

## Escopo

A validação foi realizada em ambiente local, utilizando o laboratório Flask e SQLite incluído no repositório e os arquivos de configuração do GuardAI.

## Verificações realizadas

| Verificação | Resultado |
|---|---|
| Preparação do ambiente e instalação das dependências | Concluída sem problemas |
| Execução da aplicação de demonstração com consulta vulnerável | Funcionamento conforme esperado para o cenário didático |
| Análise do código vulnerável pelo agente | SQL Injection identificado e explicado |
| Orientação de correção | Consulta parametrizada recomendada e aplicada na versão corrigida |
| Nova análise após a correção | Comportamento inseguro não identificado na implementação parametrizada |
| Uso da skill de análise de vulnerabilidades | Fluxo de análise utilizado conforme as instruções definidas |
| Análise de contexto antes de recomendar ações | Agente solicitou informações do ambiente antes de orientar procedimentos |

## Resultado

Os testes realizados no laboratório ocorreram sem problemas. A comparação entre as duas implementações demonstrou a diferença entre concatenar valores diretamente na instrução SQL e utilizar parâmetros vinculados.

A versão corrigida mantém os valores de entrada separados da instrução SQL. Dessa forma, a entrada é tratada como dado, e não como parte da sintaxe da consulta.

A skill também organiza a análise em etapas: entendimento do contexto, identificação da evidência, explicação da causa, avaliação do risco, recomendação de correção e validação.

## Observações

- Os testes foram conduzidos com dados fictícios e em ambiente local.
- A aplicação vulnerável é exclusivamente didática e não deve ser exposta em rede.
- A demonstração de SQL Injection não representa uma avaliação completa de segurança de uma aplicação real.
- O exemplo de autenticação é simplificado para fins didáticos e não deve ser utilizado como implementação de login em produção.
- A classificação de risco depende do contexto da aplicação e não deve ser generalizada a partir deste laboratório.
