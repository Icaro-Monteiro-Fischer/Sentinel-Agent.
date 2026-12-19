# 🛡️ Sentinel Agent

> Agente de IA especializado em cibersegurança, análise de vulnerabilidades e avaliação de riscos.

O **Sentinel Agent** é uma evolução do projeto [DIO Agent](https://github.com/digitalinnovationone/dio-agent), desenvolvido originalmente pela Digital Innovation One.

O projeto mantém a estrutura e as funcionalidades originais do agente, adicionando uma especialização voltada à segurança da informação.

Por meio de skills, bases de conhecimento e uma persona personalizada, o Sentinel Agent é capaz de conduzir análises de segurança, identificar vulnerabilidades, avaliar riscos e orientar a implementação de correções.

**O objetivo é transformar o agente em um mentor de cibersegurança que não apenas identifica problemas, mas também explica suas causas, consequências e possíveis soluções.**

---

## ✨ Principais funcionalidades

- 🔍 Análise de vulnerabilidades em código e aplicações.
- 🛡️ Avaliação de impacto, probabilidade e severidade.
- 📊 Classificação e priorização de riscos.
- 🔐 Orientações de Secure Coding e Application Security (AppSec).
- 🧠 Conhecimento estruturado sobre segurança da informação.
- 📚 Análises didáticas que ajudam o usuário a compreender os problemas encontrados.
- ✅ Recomendações de mitigação e validação das correções.

## 🧩 Tecnologias e conceitos

- Python
- Markdown
- SQLite
- OWASP
- CWE
- CVE
- CVSS
- MITRE ATT&CK
- AI Agents
- Engenharia de Prompts

---

## 🚀 Como funciona

O Sentinel Agent utiliza arquivos de instruções, skills e bases de conhecimento para orientar seu comportamento.

Em vez de depender de um modelo treinado especificamente para segurança, sua especialização é construída por meio de instruções estruturadas e conhecimento contextual.

A análise de vulnerabilidades segue um processo organizado:

1. **Contextualização:** compreensão do ambiente, ativo e objetivo da análise.
2. **Autorização:** confirmação de que os testes estão dentro de um escopo autorizado.
3. **Identificação:** investigação de possíveis vulnerabilidades.
4. **Avaliação:** análise de impacto, probabilidade e severidade.
5. **Mitigação:** recomendações técnicas para corrigir os problemas.
6. **Validação:** verificação da efetividade das correções.

O agente deve solicitar informações adicionais sempre que necessário, evitando recomendações precipitadas ou testes fora do escopo autorizado.

---

## 🧩 Skills

O projeto preserva as habilidades originais do DIO Agent e adiciona uma nova especialização em segurança da informação.

| Skill | Descrição |
|---|---|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza objetivos e trilhas de aprendizagem. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Orienta a resolução de desafios sem entregar respostas prontas. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de maneira didática. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Pesquisa informações atuais e apresenta fontes. |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avalia projetos e portfólios de desenvolvimento. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Auxilia no planejamento de carreira na área de IA. |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa vulnerabilidades, avalia riscos e orienta correções de segurança. |

---

## 🛡️ Especialização em análise de vulnerabilidades

### Objetivo e motivação

Esta evolução especializa o DIO Agent para ajudar estudantes e desenvolvedores a compreender e corrigir falhas de segurança em aplicações, APIs e infraestrutura.

A escolha da análise de vulnerabilidades surgiu do interesse em aproximar desenvolvimento de software e segurança da informação, demonstrando como práticas de segurança podem ser incorporadas desde a construção até a validação de uma aplicação.

### Como funciona a especialização

A skill `vulnerability-analysis` conduz o agente por um processo estruturado de análise.

O procedimento considera:

- Contexto e autorização.
- Identificação do ativo e ambiente.
- Evidências da vulnerabilidade.
- Causa técnica e possibilidade de exploração.
- Impacto e probabilidade.
- Classificação de severidade.
- Referências técnicas.
- Recomendações de mitigação.
- Validação da correção.

As análises utilizam um formato padronizado para facilitar a compreensão e comparação dos riscos identificados.

### Arquivos criados e modificados

| Arquivo | Finalidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Define o procedimento de análise de vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Documenta o funcionamento e a utilização da skill. |
| `agent/knowledge/security-basics.md` | Reúne conhecimentos fundamentais de segurança da informação. |
| `agent/security_risk.py` | Implementa um classificador reutilizável de riscos. |
| `.agents/skills/vulnerability-analysis/SKILL.md` | Integra a skill ao mecanismo de descoberta do Hermes. |
| `labs/sql-injection/app.py` | Implementa um laboratório educacional de SQL Injection. |
| `labs/sql-injection/README.md` | Explica o laboratório e seus procedimentos. |
| `tests/test_security_risk.py` | Testa o classificador de riscos. |
| `tests/test_sql_injection_lab.py` | Testa os comportamentos do laboratório. |
| `AGENTS.md` | Registra a nova skill e suas condições de utilização. |
| `agent/persona.md` | Adiciona a especialização em segurança à persona original. |

### Classificação de riscos

O projeto também implementa um mecanismo de classificação baseado em dois fatores:

- **Impacto:** representa as possíveis consequências de uma vulnerabilidade.
- **Probabilidade:** representa a possibilidade de ocorrência ou exploração.

O classificador utiliza uma matriz de risco de 0 a 5 para cada dimensão e apresenta uma classificação de severidade e prioridade sugerida.

Os resultados incluem justificativas técnicas e não substituem metodologias formais de avaliação, como CVSS.

---

## 🧪 Laboratório de SQL Injection

Para demonstrar a identificação e mitigação de vulnerabilidades, foi desenvolvido um laboratório educacional utilizando Python e SQLite.

O laboratório apresenta duas implementações de autenticação:

- **Versão vulnerável:** utiliza concatenação de strings para construir consultas SQL.
- **Versão segura:** utiliza consultas parametrizadas para impedir que entradas do usuário sejam interpretadas como parte da instrução SQL.

O objetivo é demonstrar como uma falha de implementação pode comprometer a autenticação e como uma prática simples de desenvolvimento seguro pode mitigar esse problema.

### Executar o laboratório

Na raiz do projeto, execute:

```bash
python labs/sql-injection/app.py
```