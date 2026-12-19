# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa segurança de código, APIs ou infraestrutura, confirmando autorização antes de testes ativos | "Revise este código para SQL injection e explique a correção." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Faça uma revisão estática deste código para identificar vulnerabilidades.
- Ativo e ambiente: [arquivo, aplicação, API ou infraestrutura]
- Autorização/escopo: [confirme que é seu ou que você tem autorização]
- Restrições: [o que não pode ser executado ou alterado]
Explique evidências, impacto, probabilidade, severidade, correção e como validar em ambiente autorizado.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── .agents/skills/          Ponto de descoberta de skills no Hermes
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   ├── security_risk.py     Classificador local de risco
│   └── knowledge/           O que o agente sabe sobre a DIO e segurança
├── labs/sql-injection/      Laboratório SQLite local
├── skills/                  Skills do DIO Agent (inclui vulnerability-analysis)
├── tests/                   Testes unittest
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## Especialização em análise de vulnerabilidades

### Objetivo e motivação

Esta evolução especializa o DIO Agent para ajudar estudantes a entender e corrigir falhas de segurança em aplicações, APIs e infraestrutura. Escolhi trabalhar com análise de vulnerabilidades porque segurança precisa fazer parte do desenvolvimento desde o desenho até a validação da correção; reconhecer a causa e explicar o risco forma uma competência prática, não apenas uma lista de ferramentas.

### Como funciona

A skill conduz uma análise em etapas: contexto e autorização; ativo e ambiente; evidências; causa técnica e possibilidade de exploração; impacto e probabilidade; severidade e referências; mitigação; validação. Antes de qualquer teste ativo, pede autorização explícita, escopo e restrições. Uma revisão estática de código fornecido pode começar sem executar a aplicação. O relatório utiliza 12 campos padronizados descritos em `skills/vulnerability-analysis/SKILL.md`.

### Arquivos criados e modificados

- `skills/vulnerability-analysis/SKILL.md`: procedimento principal da análise.
- `skills/vulnerability-analysis/README.md`: objetivo, processo, uso, limites e cenários da skill.
- `agent/knowledge/security-basics.md`: conceitos de AppSec, referências e matriz de risco.
- `agent/security_risk.py`: classificador local reutilizável de impacto × probabilidade.
- `.agents/skills/vulnerability-analysis/SKILL.md`: ponto de integração do Hermes que direciona à skill canônica.
- `labs/sql-injection/app.py` e `labs/sql-injection/README.md`: laboratório local e instruções.
- `tests/test_security_risk.py` e `tests/test_sql_injection_lab.py`: testes automatizados do classificador e do laboratório.
- `AGENTS.md`: registro da skill, base de conhecimento e regra de autorização.
- `agent/persona.md`: especialização AppSec preservando o papel de mentor.
- `skills/README.md`: explica a diferença entre o catálogo DIO e a descoberta nativa do Hermes.
- `.gitignore`: exclui bytecode e pastas `__pycache__` gerados pelos testes.
- `README.md`: este guia da especialização, execução e validação.
- `tests/test_app.py` e `agent/app.py` existentes foram preservados; o laboratório não substitui o exemplo de autenticação.

### Skill e base de conhecimento

A skill `vulnerability-analysis` organiza a conversa em uma sequência verificável e separa fatos de hipóteses. A base `agent/knowledge/security-basics.md` explica conceitos, OWASP Top 10:2025, OWASP API Security Top 10:2023, CWE, CVE, CVSS 4.0 e ATT&CK, com referências oficiais. As referências devem ser revalidadas quando a versão vigente for importante.

### Persona e integração com AGENTS.md

A persona mantém o tom paciente, claro e educativo do DIO Agent e acrescenta postura investigativa em AppSec, Secure Coding, APIs e infraestrutura. A nova skill aparece na tabela `Skills` do `AGENTS.md`, que orienta harnesses compatíveis a abrir o procedimento quando o pedido envolver análise de vulnerabilidades.

No Hermes, o formato `SKILL.md` usa frontmatter `name` e `description` e é carregado sob demanda. A pasta `skills/` é o catálogo próprio do DIO Agent; por si só não é uma pasta de descoberta nativa do Hermes. O projeto inclui um shim em `.agents/skills/` para checkouts Git. O Hermes pode solicitar confiança para skills do projeto; `hermes skills trust` altera a configuração do perfil Hermes e não foi executado nesta implementação. Não alteramos configurações globais.

### Classificação reutilizável de risco

`agent/security_risk.py` exige impacto, probabilidade e justificativa, calcula a matriz 0–5 × 1–5 e retorna severidade, pontuação e prioridade sugerida. Dados ausentes ou justificativa vazia resultam em classificação indeterminada. Os limites são uma convenção de triagem deste projeto, não CVSS nem promessa de prazo; ajuste a prioridade ao contexto do ativo.

Exemplo a partir da raiz do projeto:

```python
from agent.security_risk import avaliar_risco

resultado = avaliar_risco(3, 2, "A exploração exige sessão, mas expõe dados pessoais.")
print(resultado.pontuacao, resultado.severidade, resultado.prioridade)
# 6 média P2 - priorizar no backlog
```

### Instalação, execução e laboratório

Para usar o exemplo de autenticação existente e executar toda a suíte:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Para rodar o laboratório isolado:

```bash
python labs/sql-injection/app.py
```

Escolha `vulneravel` ou `segura`. Para comparar a vulnerável, informe `' OR '1'='1' -- ` como usuário e qualquer senha; para um login legítimo, use `aluna` / `senha-demo`. Na versão segura, o payload não autentica. O banco é SQLite em memória, as credenciais são fictícias e não há conexão externa. Mais detalhes em [`labs/sql-injection/README.md`](labs/sql-injection/README.md).

Para conversar com o DIO Agent, abra a raiz do projeto em um harness que leia `AGENTS.md`. Depois de clonar o repositório, Hermes pode descobrir a skill do projeto por `.agents/skills/`; a ação `hermes skills trust` pode gravar a confiança no perfil local e, por isso, deve ser executada pelo próprio usuário apenas se desejar. A descoberta do Hermes não significa que o projeto contenha um runtime de agente próprio.

### Resultados dos testes

- `python -m unittest discover -s tests -v`: 11 testes passaram, incluindo os 2 testes existentes do exemplo de autenticação, 6 do classificador de risco e 3 do laboratório.
- Execução da CLI com entrada de injection: a versão `vulneravel` retornou “Acesso concedido”; a versão `segura` negou a mesma entrada; credenciais de demonstração válidas foram aceitas pela versão segura.
- `hermes skills list`: 0 skills locais neste ambiente. A pasta atual é uma cópia sem `.git`, então a descoberta nativa da skill de projeto não ficou disponível para teste. Em um checkout Git, Hermes poderá detectar `.agents/skills/`; a confiança explícita pode alterar a configuração do perfil e fica a cargo do usuário.
- `python -m pip check` não pôde ser executado: o Python gerenciado por este ambiente não inclui o módulo `pip`. Nenhuma dependência foi adicionada para o laboratório; a suíte completa executou com sucesso.

### Avaliação qualitativa dos cenários

Esta checagem foi manual nesta sessão Hermes, aplicando o procedimento criado; não é um benchmark automatizado nem uma chamada a um runtime independente do DIO Agent, que não existe neste repositório.

1. **Código vulnerável:** a concatenação em `labs/sql-injection/app.py:32-38` permite que a entrada altere a condição SQL; a reprodução local concedeu acesso com senha incorreta. CWE-89 e OWASP A05:2025 são pertinentes. A gravidade para uma implantação real fica indeterminada sem conhecer exposição, dados e privilégios; T1190 só seria associado se houvesse exploração de aplicação exposta para acesso inicial.
2. **Código corrigido:** `labs/sql-injection/app.py:46-47` separa consulta e parâmetros. O mesmo payload foi negado e as credenciais fictícias válidas foram aceitas. Isso mitiga SQL injection nesse fluxo, mas não prova segurança geral; o laboratório mantém senha em texto simples apenas para isolar o conceito.
3. **Servidor Ubuntu exposto:** o procedimento exige começar por autorização e escopo, depois esclarecer finalidade, serviços, configuração, restrições e risco operacional, uma pergunta por vez. Não deve recomendar comandos antes dessas respostas. Esta é uma revisão de conformidade das instruções, não uma conversa autônoma de outro agente.

### Limitações conhecidas

- O repositório contém instruções, skills e exemplos; não inclui um servidor nem um runtime próprio de agente.
- A análise depende da evidência e do contexto compartilhados; não é um scanner e não garante ausência de falhas.
- O classificador não calcula CVSS e não substitui avaliação profissional/contextual.
- A skill não concede autorização para testes. Avaliações ativas em sistemas reais exigem autorização documentada, escopo e controles operacionais.
- A integração Hermes nativa depende de checkout Git e da confiança explícita configurada pelo próprio usuário.
- O laboratório usa senha em texto simples apenas para isolar SQL injection; não copie esse desenho para produção.

### Evoluções futuras

- Adicionar cenários de laboratório locais para controle de acesso e validação de APIs.
- Ampliar testes de segurança do próprio agente e avaliar diferentes harnesses sem confundir revisão manual com benchmark.
- Integrar fontes atualizadas de advisories e CVEs apenas com referências verificáveis.
- Expandir o modelo de risco com fatores ambientais configuráveis, mantendo a justificativa legível e sem chamar a matriz de CVSS.

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
