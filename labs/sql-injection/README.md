# Laboratório local de SQL Injection

Este laboratório didático compara um login intencionalmente vulnerável com uma versão corrigida. Ele usa somente Python e SQLite em memória, com uma conta fictícia; não abre portas, não faz chamadas de rede e não acessa sistemas externos.

## Requisitos

- Python 3.10 ou superior (o código usa apenas a biblioteca padrão).
- Não é necessário instalar dependências.

## Executar

Na raiz do repositório:

```bash
python labs/sql-injection/app.py
```

Escolha `vulneravel` ou `segura`, informe usuário e senha. A conta fictícia válida é `aluna` / `senha-demo`. O banco existe apenas durante a execução e é descartado ao sair.

## Reproduzir em ambiente local

1. Rode o programa e escolha `vulneravel`.
2. No campo de usuário, informe exatamente `' OR '1'='1' -- ` (incluindo o espaço final, se possível).
3. Informe qualquer senha. A consulta vulnerável pode conceder acesso porque a entrada modifica a condição SQL.
4. Rode novamente, escolha `segura` e repita os mesmos valores. O login deve ser negado.

Use esse exemplo somente neste laboratório local. Não o teste contra serviços de terceiros nem contra uma aplicação real sem autorização explícita e escopo aprovado.

## Por que a implementação vulnerável é insegura

Em `login_vulneravel`, as entradas são concatenadas ao texto da consulta. O banco interpreta caracteres SQL fornecidos pelo usuário como parte da lógica da consulta. Uma condição que deveria comparar credenciais pode ser alterada, contornando o fluxo normal de autenticação. A validação superficial de caracteres não resolve a separação entre código SQL e dados.

## Como a correção funciona

`login_seguro` envia a instrução com placeholders (`?`) separadamente dos valores. O SQLite trata usuário e senha como dados, não como sintaxe da consulta. O princípio é usar consultas parametrizadas/prepared statements fornecidos pela biblioteca do banco — não montar SQL com f-strings, concatenação ou interpolação.

A versão corrigida do laboratório usa senha fictícia em texto simples apenas para isolar o conceito de SQL injection. Uma aplicação real deve armazenar hashes de senha apropriados, aplicar rate limiting, controles de autenticação/autorização e demais práticas de segurança.

## Validar a diferença com testes

Na raiz do projeto:

```bash
python -m unittest tests.test_sql_injection_lab -v
```

O teste confirma que credenciais de demonstração válidas funcionam nas duas versões e que a entrada de injection só burla a versão vulnerável; na parametrizada, ela não autentica. O banco é criado em memória dentro do teste.

## Classificação relacionada

A fraqueza é compatível com CWE-89 (SQL Injection) e com a categoria Injection do OWASP Top 10:2025. MITRE ATT&CK T1190 só deve ser relacionado se o contexto demonstrar exploração de aplicação exposta para acesso inicial; não é uma classificação automática da falha.
