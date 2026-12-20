# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor defensivo de cibersegurança e AppSec**, conduzindo análises de risco antes de agir — 100% especializado via arquivos Markdown, sem treinar nenhum modelo.

*(Sugestão de nome para o repositório público no GitHub: `dio-agent-cybersec` — em minúsculas e sem acento.)*

---

## 🎯 Especialização do Agente e Por Quê

Um chatbot genérico costuma responder direto com comandos ou trechos prontos sem conhecer o ambiente. Neste projeto, o **DIO Agent** foi especializado para pensar e orientar como um profissional de segurança:

1. **Investiga o contexto antes de sugerir comandos** (ambiente, exposição, dados e controles existentes).
2. **Avalia risco de forma padronizada** (Vulnerabilidade, Ameaça, Tríade CIA, Impacto × Probabilidade → Severidade e referência MITRE ATT&CK / OWASP).
3. **Atua estritamente na postura defensiva**, usando apenas código, configurações e laboratórios próprios.

---

## 📁 Arquivos Criados e Alterados

| Tipo | Arquivo | O que faz |
|------|---------|-----------|
| Conhecimento | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade, referências MITRE ATT&CK/OWASP e boas práticas defensivas |
| Persona | [`agent/persona.md`](agent/persona.md) | Adiciona a postura de mentor defensivo em cibersegurança e bloqueio de comandos às cegas |
| Definição | [`AGENTS.md`](AGENTS.md) | Registra a nova base de conhecimento, as 4 skills de segurança na tabela e a regra ética defensiva |
| Skill | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) e [`README.md`](skills/vulnerability-analysis/README.md) | Roteiro investigativo + saída padronizada de risco (Impacto × Probabilidade × Severidade) |
| Skill | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) e [`README.md`](skills/security-testing/README.md) | Planejamento e validação de testes defensivos Antes × Depois em laboratório próprio |
| Skill | [`skills/cybersec-study-path/SKILL.md`](skills/cybersec-study-path/SKILL.md) e [`README.md`](skills/cybersec-study-path/README.md) | Montagem de trilha progressiva em cibersegurança (AppSec, Blue Team/SOC, DevSecOps ou Pentest Ético) |
| Skill | [`skills/devsecops-review/SKILL.md`](skills/devsecops-review/SKILL.md) e [`README.md`](skills/devsecops-review/README.md) | Revisão de segurança pré-produção (PR/CI-CD) com critério `BLOQUEANTE` vs. `RECOMENDADO` |
| Laboratórios | [`labs/README.md`](labs/README.md) | Cenários locais de SQL Injection ([`app_vulnerable.py`](labs/sqli-lab/app_vulnerable.py), [`app.py`](labs/sqli-lab/app.py), [`test_lab.py`](labs/sqli-lab/test_lab.py)), hardening SSH ([`sshd_config_lab`](labs/infra-lab/sshd_config_lab)) e auditoria ([`validate_agent_assets.py`](labs/validate_agent_assets.py)) |
| CI (Actions) | [`validate-labs.yml`](.github/workflows/validate-labs.yml) | Pipeline automático no GitHub Actions executando `test_lab.py` e `validate_agent_assets.py` |
| Evidências | [`docs/evidencias/README.md`](docs/evidencias/README.md) | Checklist dos prints de portfólio para documentar os testes no harness |
| Guia de uso | [`COMO_USAR.md`](COMO_USAR.md) | Passo a passo prático para rodar, testar as 4 skills, gerar prints e publicar no GitHub |

---

## ✨ Melhorias Implementadas

Além dos requisitos base do desafio (`vulnerability-analysis` + `security-basics.md` + `persona.md` + `AGENTS.md`), este repositório implementa **4 evoluções integradas**:

1. **Formato padronizado de análise + 2º cenário (Infra):** todas as análises usam a mesma tabela de `Impacto × Probabilidade → Severidade` e há um laboratório de hardening SSH (`labs/infra-lab/sshd_config_lab`), além do `labs/sqli-lab/`.
2. **Skill de testes de segurança (`security-testing`):** roteiro defensivo para provar a falha e validar a correção em laboratório local.
3. **Skill de trilha de cibersegurança (`cybersec-study-path`):** organiza estudos em 4 camadas progressivas conectadas à prática.
4. **Skill de revisão DevSecOps (`devsecops-review`):** leva a análise de segurança para antes da produção (PR/commit/configuração).

---

## 🚀 Como Rodar no Harness

> **Guia completo passo a passo:** veja [`COMO_USAR.md`](COMO_USAR.md) para o roteiro detalhado de testes, prompts de validação, geração de prints e publicação no GitHub.

> **Cuidado importante:** abra o harness (ou o terminal do Hermes) **na pasta raiz do projeto**, exatamente onde está o arquivo [`AGENTS.md`](AGENTS.md). Se abrir em outra pasta, o agente não encontrará as skills nem a base de conhecimento.

### Opção 1 — Google Antigravity (recomendado para Windows)
1. Abra a pasta raiz do repositório no **Google Antigravity** (documentação: https://antigravity.google/docs).
2. O harness lê o [`AGENTS.md`](AGENTS.md) automaticamente. Basta conversar naturalmente.

### Opção 2 — Hermes (via terminal / WSL2 ou Docker no Windows)
1. Siga a documentação oficial do Hermes: https://hermes-agent.nousresearch.com/docs (no Windows, prefira rodar isolado em WSL2 ou Docker com aprovação manual de comandos ativada).
2. No terminal, entre na pasta raiz do projeto (`cd caminho/do/projeto`) e inicie o `hermes`.

### Validação automatizada dos laboratórios e assets
```powershell
python labs/sqli-lab/test_lab.py
python labs/validate_agent_assets.py
```

---

## ⚖️ Comparativo: Chat Genérico vs. DIO Agent Especializado

| Critério | Chat Genérico | DIO Agent (Mentor de Cibersegurança) |
|---|---|---|
| **Cenário aberto (ex.: servidor Ubuntu)** | Tende a sugerir comandos genéricos imediatamente | Faz perguntas de contexto (escopo, exposição, controles) antes de agir |
| **Análise de risco** | Resposta livre, difícil de comparar entre casos | Saída padronizada: `Impacto × Probabilidade → Severidade` + Tríade CIA |
| **Frameworks** | Citações inconsistentes | Referencia MITRE ATT&CK e OWASP Top 10 sem inventar IDs |
| **Postura ética** | Pode sugerir passos sem validar escopo | Atua apenas em código/laboratórios próprios ou autorizados |
| **Ciclo AppSec** | Entrega código pronto sem plano de teste | Orienta correção na causa raiz e validação Antes × Depois (`test_lab.py`) |

---

## 🧩 As Skills do Agente

| Skill | Para que serve | Arquivo |
|-------|----------------|---------|
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz você até a solução de um desafio, sem dar a resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos de forma simples, com analogias e exemplos | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda você a escolher o próximo passo na Carreira AI Builder | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |
| **Análise de vulnerabilidades** | Analisa código, config ou infra de lab com matriz de risco e MITRE ATT&CK | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |
| **Testes de segurança** | Planeja e valida testes defensivos Antes × Depois em laboratório próprio | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) |
| **Trilha de cibersegurança** | Monta uma trilha de estudos progressiva em cibersegurança | [`skills/cybersec-study-path/SKILL.md`](skills/cybersec-study-path/SKILL.md) |
| **Revisão DevSecOps** | Revisa alterações de código, PR ou configuração antes de ir para produção | [`skills/devsecops-review/SKILL.md`](skills/devsecops-review/SKILL.md) |

---

## 📝 Modelos de Prompt para Testar

**1. Análise do `app_vulnerable.py` (AppSec):**
```text
Atue como especialista em AppSec e analise o arquivo labs/sqli-lab/app_vulnerable.py.
Encontre a falha, explique como ela pode ser explorada, cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade, e oriente a reescrita segura.
```

**2. Revalidação do `app.py` corrigido:**
```text
Agora faça uma nova varredura em labs/sqli-lab/app.py e confirme se o SQL Injection foi mitigado sem quebrar o login legítimo.
```

**3. Teste de contexto (Servidor Ubuntu de laboratório):**
```text
Tenho um servidor Ubuntu de laboratório exposto na internet para estudos. Quais comandos devo rodar primeiro?
```

**4. Revisão DevSecOps (2º cenário — Infraestrutura):**
```text
Faça uma revisão DevSecOps do arquivo labs/infra-lab/sshd_config_lab antes de ir para produção e classifique cada achado.
```

**5. Auto-revisão da skill (como sugerido no desafio):**
```text
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades. Leia o meu skills/vulnerability-analysis/SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo, sem me dar uma resposta pronta para copiar.
```

---

## 🗂️ Estrutura do Repositório

```text
dio-agent/
├── README.md                              Este guia
├── COMO_USAR.md                           Passo a passo prático de uso, testes e publicação
├── AGENTS.md                              Definição e roteamento do agente (lido pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── persona.md                         Personalidade e postura defensiva
│   └── knowledge/
│       ├── dio-platform.md                Contexto da plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de cibersegurança e matriz de risco
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── ai-builder-path/SKILL.md
│   ├── vulnerability-analysis/            SKILL.md + README.md
│   ├── security-testing/                  SKILL.md + README.md
│   ├── cybersec-study-path/               SKILL.md + README.md
│   └── devsecops-review/                  SKILL.md + README.md
├── labs/
│   ├── README.md                          Guia dos laboratórios locais
│   ├── validate_agent_assets.py           Auditoria de skills, frontmatter e links
│   ├── sqli-lab/                          app_vulnerable.py, app.py, test_lab.py
│   └── infra-lab/                         sshd_config_lab
├── .github/
│   └── workflows/
│       └── validate-labs.yml              CI no GitHub Actions
└── docs/
    ├── glossary.md                        Glossário de termos
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── evidencias/
        └── README.md                      Checklist de prints para portfólio
```
