# Laboratório de SQL Injection

Aplicação mínima em Flask e SQLite para estudar a diferença entre montar uma consulta por concatenação e utilizar parâmetros vinculados.

O banco é criado localmente com usuários fictícios. As aplicações devem ser executadas somente em `127.0.0.1`.

## Arquivos

- `app_vulnerable.py`: exemplo intencionalmente vulnerável, usado para revisão de código.
- `app_corrigido.py`: implementação com consulta parametrizada.
- `requirements.txt`: dependência Flask.

## Preparar

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Ative o ambiente virtual antes de executar os exemplos.

## Executar o exemplo vulnerável

```bash
python app_vulnerable.py
```

A aplicação fica disponível em `http://127.0.0.1:5001`.

## Executar a versão corrigida

Encerre a aplicação anterior e rode:

```bash
python app_corrigido.py
```

A versão corrigida fica disponível em `http://127.0.0.1:5002`.

## Dados de demonstração

- Usuário: `alice`
- Senha: `laboratorio123`

Essas credenciais são fictícias e servem somente para a atividade local.

## Observação de segurança

O primeiro arquivo contém uma falha proposital. Não o exponha à rede, não o hospede publicamente e não utilize credenciais reais. A aplicação corrigida demonstra o uso de parâmetros vinculados em SQLite.
