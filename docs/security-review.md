# Guia de revisão de segurança

Este guia complementa a skill principal com pontos de atenção para revisão de aplicações.

## Entradas e validação

- Identificar de onde vêm os dados: formulário, JSON, query string, cabeçalho, arquivo ou integração.
- Acompanhar o fluxo até consultas, comandos, templates e chamadas externas.
- Aplicar validação de formato conforme a regra de negócio.
- Não considerar validação de entrada como substituta de APIs seguras.

## Banco de dados

- Utilizar consultas parametrizadas.
- Evitar concatenar entrada externa em instruções SQL.
- Aplicar privilégio mínimo às contas de banco.
- Não retornar erros internos, consultas ou detalhes de infraestrutura ao usuário final.

## Autenticação e sessão

- Armazenar senhas utilizando algoritmo próprio para hash de senha, com salt e parâmetros adequados.
- Não registrar senhas, tokens ou cookies em logs.
- Configurar cookies de sessão com atributos de segurança apropriados.
- Aplicar limitação de tentativas conforme o risco e a experiência do usuário.

## Autorização

- Verificar autorização no servidor em cada operação sensível.
- Não confiar em identificadores enviados pelo cliente como prova de permissão.
- Revisar acesso horizontal e vertical a recursos.

## Erros e registros

- Apresentar mensagens genéricas ao usuário, mantendo detalhes técnicos nos logs protegidos.
- Evitar registrar dados pessoais desnecessários.
- Proteger os registros contra acesso e alteração indevidos.
- Correlacionar eventos com identificadores que não exponham segredos.

## Dependências e configuração

- Manter dependências atualizadas.
- Remover configurações de debug em ambientes produtivos.
- Armazenar segredos fora do código-fonte.
- Revisar permissões, portas e serviços expostos.

## Priorização

A prioridade deve considerar impacto, probabilidade, exposição, privilégio exigido, facilidade de correção e controles já existentes. A classificação precisa ser explicada e revisada quando novas informações surgirem.
