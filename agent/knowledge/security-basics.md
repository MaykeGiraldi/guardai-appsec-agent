# Fundamentos de segurança para análise de aplicações

## Vulnerabilidade, ameaça e risco

**Vulnerabilidade** é uma fraqueza em um sistema, processo ou controle que pode ser explorada ou causar impacto.

**Ameaça** é uma condição, evento ou agente capaz de causar dano a um ativo.

**Risco** representa a possibilidade de um evento afetar um ativo, considerando a probabilidade e as consequências. A avaliação depende do contexto: exposição, facilidade de exploração, privilégio necessário, valor do ativo e controles existentes.

Não trate os três termos como sinônimos.

## Tríade CIA

A segurança da informação é frequentemente organizada em três propriedades:

- **Confidencialidade:** somente pessoas e sistemas autorizados podem acessar a informação.
- **Integridade:** a informação deve permanecer correta e protegida contra alterações indevidas.
- **Disponibilidade:** dados e serviços devem estar acessíveis quando necessários.

Uma vulnerabilidade pode afetar uma ou mais propriedades. Por exemplo, uma falha de injeção SQL pode permitir leitura indevida de dados, alteração de registros ou, dependendo do contexto e das permissões, impacto na disponibilidade.

## SQL Injection

SQL Injection ocorre quando dados controlados pelo usuário são incorporados à estrutura de uma consulta SQL de forma insegura. O problema aparece quando a aplicação trata entrada como parte do comando, em vez de tratá-la somente como valor.

### Exemplo conceitual vulnerável

```python
query = "SELECT id FROM users WHERE username = '" + username + "'"
```

A concatenação mistura a instrução SQL com a entrada. O comportamento pode ser alterado por conteúdo especialmente construído.

### Correção preferencial: consulta parametrizada

```python
cursor.execute(
    "SELECT id FROM users WHERE username = ?",
    (username,)
)
```

O mecanismo do banco trata o valor separadamente da instrução SQL. Isso impede que a entrada seja interpretada como parte da sintaxe da consulta.

Outras boas práticas:

- utilizar consultas parametrizadas em todos os pontos que recebem valores externos;
- aplicar privilégio mínimo à conta do banco;
- evitar revelar detalhes internos em mensagens de erro;
- validar entradas conforme a regra de negócio, sem usar validação como substituto de parametrização;
- registrar eventos relevantes sem armazenar senhas ou dados sensíveis.

## CWE e MITRE ATT&CK

CWE descreve tipos de fraqueza em software. **CWE-89** corresponde à neutralização inadequada de elementos especiais usados em comandos SQL, caracterizando SQL Injection.

MITRE ATT&CK organiza táticas e técnicas observadas em comportamentos adversários. **T1190 - Exploit Public-Facing Application** descreve a exploração de aplicações acessíveis externamente para obter acesso inicial. Não é um identificador específico de SQL Injection. A relação com um cenário concreto depende de a aplicação estar exposta e de o comportamento corresponder à técnica.

Não atribua uma técnica ATT&CK apenas porque uma vulnerabilidade existe no código.

## Avaliação de severidade

A severidade não deve ser definida apenas pelo nome da vulnerabilidade. Considere:

- **Impacto:** quais dados, usuários ou operações poderiam ser afetados?
- **Probabilidade:** quais condições são necessárias para que o problema seja explorado?
- **Exposição:** a função está acessível localmente, em rede interna ou publicamente?
- **Privilégios:** qual nível de acesso a aplicação ou banco concede?
- **Controles:** autenticação, segmentação, monitoramento e restrições reduzem o risco?

Explique os critérios e as incertezas. Quando faltarem informações, apresente uma avaliação preliminar e indique quais dados são necessários.

## Processo de correção

1. Reproduzir o comportamento em ambiente controlado e com dados fictícios.
2. Identificar a origem da entrada e o ponto em que ela chega à operação sensível.
3. Corrigir a causa, preferindo parametrização para SQL.
4. Revisar outros pontos semelhantes no código.
5. Validar o caso que demonstrava a falha.
6. Executar testes funcionais para verificar que o comportamento esperado foi mantido.
7. Documentar a alteração e os limites da validação.

## Referências

- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- NIST SP 800-218 (SSDF): https://csrc.nist.gov/pubs/sp/800/218/final
