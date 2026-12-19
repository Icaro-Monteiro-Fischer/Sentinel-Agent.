# Fundamentos de segurança da informação

Este documento dá ao DIO Agent conceitos para raciocinar sobre risco e orientar correções. Uma definição isolada não basta: a mesma fraqueza pode ter severidades diferentes conforme ativo, exposição, dados, privilégios, controles e consequências.

## Vulnerabilidade, ameaça e risco

Uma **vulnerabilidade** é uma fraqueza de desenho, implementação, configuração ou operação que pode ser usada para violar uma propriedade de segurança. SQL injection, por exemplo, ocorre quando entrada controlada é interpretada como parte da sintaxe SQL em vez de dado.

Uma **ameaça** é um agente ou evento com capacidade de causar dano — por exemplo, um invasor remoto, um usuário interno malicioso ou uma falha operacional. Uma ameaça não prova que a vulnerabilidade existe, e a existência de uma vulnerabilidade não prova que alguém a explorou.

O **impacto** descreve a consequência se o evento ocorrer: exposição de dados, alteração indevida, indisponibilidade, fraude, custo ou efeito regulatório. A **probabilidade** estima quão plausível é a ocorrência dadas as condições reais. Considere exposição, acesso exigido, complexidade, pré-condições, atividade observada e controles compensatórios; não use popularidade de uma técnica como evidência suficiente.

**Risco** combina a possibilidade do evento com suas consequências no contexto do ativo. Uma falha de baixo impacto em um sistema isolado pode ter risco menor que a mesma falha num serviço público com dados sensíveis. Registre evidências e incertezas; não atribua uma nota só para preencher um relatório.

## Impacto, probabilidade e classificação reutilizável

Para triagem consistente entre tipos de vulnerabilidade, o projeto usa uma matriz qualitativa e simples:

- Impacto: 0 = nenhum impacto de segurança demonstrado; 1 = negligenciável; 2 = limitado; 3 = material; 4 = severo; 5 = muito severo ou sistêmico.
- Probabilidade: 1 = rara; 2 = improvável; 3 = plausível; 4 = provável; 5 = muito provável/quase certa, dadas as evidências do cenário.
- Pontuação de triagem = impacto × probabilidade. Impacto 0 resulta em informativa; sem impacto, probabilidade ou justificativa, o resultado é indeterminado.

| Pontuação | Severidade de triagem | Prioridade inicial sugerida |
|---:|---|---|
| 0 | Informativa (impacto não demonstrado) | P4 — registrar |
| 1–4 | Baixa | P3 — planejar |
| 5–9 | Média | P2 — priorizar no backlog |
| 10–16 | Alta | P1 — correção prioritária |
| 17–25 | Crítica | P0 — mitigação imediata |

Os intervalos são uma convenção local explicável, não um padrão oficial nem CVSS. A prioridade é uma indicação inicial, não um SLA: ajuste-a considerando exposição à internet, criticidade do serviço, dados afetados, controles compensatórios, obrigações legais e custo/risco de mudança. Explicite a justificativa de impacto e probabilidade. Se não houver dados, reporte “indeterminada” e diga o que investigar.

O helper `agent/security_risk.py` aplica a matriz e valida entradas/justificativa; pode ser usado em relatórios de qualquer classe de falha. Ele não descobre impacto por conta própria, não substitui julgamento profissional e não calcula CVSS.

## Tríade CIA

A tríade **CIA** organiza objetivos básicos de segurança:

- **Confidencialidade:** somente pessoas e sistemas autorizados veem a informação. Exemplo: um endpoint expõe dados de outro cliente.
- **Integridade:** dados e operações só são alterados de forma autorizada e correta. Exemplo: uma falha permite modificar o valor de uma transação.
- **Disponibilidade:** serviços e dados continuam acessíveis quando necessários. Exemplo: requisições sem limites consomem recursos até derrubar a API.

Uma vulnerabilidade pode afetar mais de um desses objetivos. Diga qual propriedade é afetada e qual ativo sofre a consequência.

## Autenticação e autorização

**Autenticação** verifica quem é o usuário ou serviço (por exemplo, senha, chave ou fator adicional). **Autorização** decide o que essa identidade pode fazer em um recurso específico. Estar autenticado não deve conceder acesso a todos os objetos; o servidor precisa validar a permissão em cada operação relevante. Em APIs, conferir somente que o usuário está logado não previne acesso a objetos de outra conta.

## Princípio do menor privilégio

Conceda a cada usuário, processo, container e serviço apenas as permissões necessárias, pelo menor tempo necessário. Uma aplicação web não deve usar a conta administrativa do banco se só precisa ler e gravar algumas tabelas. Menores privilégios reduzem o impacto quando uma credencial é roubada ou uma falha é explorada. Revise também permissões herdadas, contas de serviço e credenciais antigas.

## Defesa em profundidade

Use camadas independentes: validação de entrada, consultas parametrizadas, autorização, privilégios mínimos, isolamento de rede, gestão segura de segredos, logs protegidos, alertas, backups e resposta a incidentes. Uma camada pode falhar; as demais reduzem a chance de comprometimento ou limitam o dano. Defesa em profundidade não é justificativa para manter uma falha conhecida sem corrigir sua causa.

## Segurança por padrão

O estado inicial deve ser seguro: acesso negado até haver autorização, recursos não expostos sem necessidade, configurações restritivas, mensagens de erro sem segredos, e funcionalidades inseguras desativadas. A pessoa não deve precisar descobrir e ligar uma opção de segurança essencial depois da implantação.

## Validação, sanitização e consultas seguras

Validação define quais valores são válidos para aquele campo: tipo, tamanho, faixa e formato. Prefira allowlists específicas, como aceitar somente um identificador numérico dentro do limite esperado, em vez de tentar remover “caracteres perigosos”. Validação ajuda a qualidade e reduz superfície, mas não substitui controles próprios do contexto.

Sanitização transforma dados para um contexto específico; não há uma sanitização universal que torne qualquer entrada segura para SQL, HTML, shell e URL ao mesmo tempo. Para SQL, use consultas parametrizadas/prepared statements: a estrutura da consulta fica separada dos valores. Para HTML, use codificação contextual; para comandos, evite shell e use APIs com argumentos separados. Escape manual e filtros por blacklist são frágeis.

## Criptografia e dados sensíveis

Criptografia protege confidencialidade e, conforme o mecanismo, integridade/autenticidade. Use protocolos e bibliotecas reconhecidos, TLS para tráfego, gestão de chaves separada do código e rotação compatível com o risco. Não invente algoritmo próprio nem versione tokens, senhas, chaves privadas ou dados reais.

Senhas de usuário devem ser armazenadas como hashes lentos e com salt, por biblioteca atual e parâmetros adequados (por exemplo, Argon2id, scrypt ou bcrypt); hash não é criptografia reversível. Segredos de aplicação devem ficar em gerenciador/variáveis protegidas e ter privilégio mínimo. Logs e exemplos precisam evitar credenciais e dados pessoais.

## OWASP e segurança de aplicações/APIs

O **OWASP Top 10:2025** é um documento de conscientização sobre riscos importantes de aplicações web; é uma referência, não uma lista completa nem um padrão de severidade. As categorias publicadas são:

1. A01:2025 — Broken Access Control (falhas de controle de acesso).
2. A02:2025 — Security Misconfiguration (configuração insegura).
3. A03:2025 — Software Supply Chain Failures (falhas na cadeia de suprimentos de software).
4. A04:2025 — Cryptographic Failures (falhas criptográficas).
5. A05:2025 — Injection (injeção).
6. A06:2025 — Insecure Design (desenho inseguro).
7. A07:2025 — Authentication Failures (falhas de autenticação).
8. A08:2025 — Software or Data Integrity Failures (falhas de integridade de software ou dados).
9. A09:2025 — Security Logging and Alerting Failures (falhas de logging e alertas).
10. A10:2025 — Mishandling of Exceptional Conditions (tratamento inadequado de condições excepcionais).

Para APIs, o **OWASP API Security Top 10:2023** destaca riscos como autorização por objeto/função, autenticação, consumo irrestrito de recursos, SSRF, inventário inadequado e consumo inseguro de APIs. Ao analisar, verifique identidade e autorização por objeto e propriedade, limites de taxa/recursos, validação de esquema, versionamento e dependências externas. Indique a versão da referência e não force uma categoria se a evidência não se encaixar.

## CWE, CVE e CVSS

- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraqueza de software/hardware. Exemplo: CWE-89 descreve SQL injection por neutralização inadequada de elementos especiais numa consulta SQL.
- **CVE (Common Vulnerabilities and Exposures):** identificador de uma vulnerabilidade específica divulgada. Um padrão genérico no código não ganha um CVE automaticamente; só cite um CVE quando a correspondência for verificada.
- **CVSS (Common Vulnerability Scoring System):** padrão FIRST para comunicar severidade técnica de vulnerabilidades com métricas e vetor. CVSS v4.0 tem grupos Base, Threat, Environmental e Supplemental; a pontuação vai de 0 a 10, com faixas qualitativas None (0.0), Low (0.1–3.9), Medium (4.0–6.9), High (7.0–8.9) e Critical (9.0–10.0). O score Base não é o risco completo do negócio e deve ser contextualizado. Informe a versão, o vetor e as métricas usadas; não converta a matriz local impacto × probabilidade em CVSS.

## MITRE ATT&CK

MITRE ATT&CK organiza táticas e técnicas observadas em comportamentos adversários. Ele complementa, mas não substitui CWE/OWASP/CVSS. A técnica T1190, “Exploit Public-Facing Application”, pode ser pertinente quando há exploração de aplicação exposta para obter acesso inicial. Não atribua T1190 automaticamente a qualquer SQL injection: a fraqueza pode existir sem exploração, sem exposição pública ou sem esse objetivo. Explique o mapeamento e a evidência, ou diga que não se aplica.

## Práticas de desenvolvimento seguro

- Modele ameaças e requisitos de segurança antes de codificar; identifique dados, fronteiras de confiança e abusos plausíveis.
- Faça revisão de código, testes de autorização, análise de dependências e testes de segurança proporcionais ao escopo.
- Use consultas parametrizadas, validação por schema/allowlist, codificação contextual e APIs seguras.
- Proteja sessão, tokens e segredos; aplique menor privilégio e MFA onde pertinente.
- Trate exceções sem vazar SQL, caminhos, tokens ou dados pessoais; registre eventos de segurança com integridade e acesso controlado.
- Atualize dependências com controle de origem, lockfiles, revisão de mudanças e processo de resposta a vulnerabilidades.
- Tenha testes de regressão que provem tanto o caminho legítimo quanto o bloqueio do abuso, em ambiente isolado.
- Corrija causa raiz e avalie fluxos vizinhos; não confie apenas em uma assinatura ou filtro superficial.

## Segurança de infraestrutura

Em hosts, cloud, containers e redes, inventarie ativos e versões, limite portas e serviços expostos, aplique patching, segmentação, autenticação forte e privilégios mínimos. Proteja dados em trânsito e repouso, segredos, backups e planos de recuperação. Monitore logs/alertas sem coletar mais dados sensíveis que o necessário. Revise IAM, regras de firewall, armazenamento público, imagens de container, configurações de orquestração e planos de resposta.

Avaliações ativas de infraestrutura exigem autorização explícita, escopo, janela, técnicas permitidas e plano para evitar impacto operacional. Primeiro esclareça finalidade do host, serviços, sistema/configuração, autorização e restrições; não recomende varreduras ou comandos invasivos antes disso.

## Referências oficiais

- OWASP Top 10:2025: https://top10.owasp.org/2025/
- OWASP API Security Top 10: https://owasp.org/projects/api-security-project
- CWE-89 (MITRE): https://cwe.mitre.org/data/definitions/89
- CVSS v4.0 User Guide (FIRST): https://www.first.org/cvss/v4.0/user-guide
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
