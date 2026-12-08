[README.md](https://github.com/user-attachments/files/36043780/README.md)
# 🛡️ GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

> Especialização do **DIO Agent** desenvolvida no **Bootcamp Santander Cibersegurança (DIO)** por **Raphael Azevedo** ([GitHub](https://github.com/rafaazv) | [LinkedIn](https://www.linkedin.com/in/raphael-azevedo-ti/)).

---

## 🎯 Especialização do Agente e Objetivo

O **GuardAI** transforma o DIO Agent em um **mentor de Cibersegurança e AppSec**. Em vez de entregar respostas prontas ou comandos soltos, o agente:
1. **Investiga o contexto** primeiro (ambiente de produção vs. laboratório, tecnologias usadas, sintomas observados).
2. **Explica os conceitos** e os princípios de segurança violados (Confidencialidade, Integridade e Disponibilidade).
3. **Analisa o risco** de forma padronizada (**Impacto**, **Probabilidade** e **Severidade**).
4. **Orienta a investigação e a mitigação** com foco 100% defensivo e referências ao **MITRE ATT&CK**.

---

## 📁 Arquivos Criados e Alterados

| Arquivo | O que foi feito |
| :--- | :--- |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Skill completa com o roteiro em 6 etapas (contexto, conceito, risco, investigação, prevenção e verificação de aprendizado) e regras defensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Documentação humana explicando a finalidade e o funcionamento da skill. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com definições de vulnerabilidade, ameaça, risco, tríade CID e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | Ajuste de persona para atuar como mentor analítico em segurança da informação. |
| [`AGENTS.md`](AGENTS.md) | Registro da skill `Vulnerability-analysis` na tabela de skills do agente. |
| [`agent/app.py`](agent/app.py) | Laboratório prático de AppSec: análise de vulnerabilidade em login, mapeamento no MITRE ATT&CK (**T1552 / T1078**) e mitigação com consulta parametrizada (`?`), `hashlib.scrypt` e `hmac.compare_digest`. |

---

## 🚀 Como Rodar no Harness

1. Abra o **Google Antigravity** (ou outro harness compatível como Claude Code / Hermes / Gemini CLI) **diretamente na pasta raiz do projeto** (`dio-agent-main/`).
2. Teste com cenários reais de estudo, por exemplo:
   - *"Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar."* → O agente pergunta o contexto antes de sugerir qualquer ação.
   - *"Atue como especialista em AppSec, leia o `agent/app.py` e verifique se há vulnerabilidades."* → O agente audita o código e valida a mitigação.

---

## ✨ Melhoria Implementada

Além do roteiro base de análise, o projeto inclui:
- **Padronização da análise de risco** (Impacto, Probabilidade e Severidade: Baixa / Média / Alta / Crítica) para facilitar a comparação entre cenários.
- **Validação AppSec ponta a ponta** no [`agent/app.py`](agent/app.py), evoluindo de uma correção de SQL Injection para a mitigação completa de armazenamento de senhas em texto puro com `scrypt` + comparação em tempo constante.

---

> *Projeto desenvolvido sobre a base oficial do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).*
