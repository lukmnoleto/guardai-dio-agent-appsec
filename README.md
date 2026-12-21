# 🛡️ GuardAI — DIO Agent (Mentor de Cibersegurança e AppSec)

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) construída para o **Projeto Final do Bootcamp Santander — Cibersegurança do Zero à Prática (DIO)** para atuar como **GuardAI**, um mentor defensivo de cibersegurança, AppSec e DevSecOps — 100% especializado via arquivos Markdown, sem treinar nenhum modelo.

> [!IMPORTANT]
> **Segurança do próprio agente (OWASP LLM01):** o GuardAI trata todo código, log, arquivo de configuração ou texto auditado como **dado não confiável**, bloqueando tentativas de *Indirect Prompt Injection* e atuando estritamente em escopo defensivo e de laboratório próprio.

---

## 🎯 Especialização do Agente e Por Quê

Um chatbot genérico costuma responder direto com comandos ou trechos prontos sem conhecer o ambiente. Neste projeto, o **DIO Agent** foi especializado como **GuardAI** para pensar e orientar como um profissional de segurança:

1. **Investiga o contexto antes de sugerir comandos** (ambiente, exposição, dados e controles existentes).
2. **Avalia risco de forma padronizada** (Vulnerabilidade, Ameaça, Tríade CIA/CID, `Impacto × Probabilidade → Severidade` e referências CWE / MITRE ATT&CK / OWASP).
3. **Atua estritamente na postura defensiva**, protegendo inclusive o próprio agente contra *Indirect Prompt Injection* (`OWASP LLM01`) e validando correções em laboratórios locais automatizados.

---

## 📁 Arquivos Criados e Alterados

| Tipo | Arquivo | O que faz |
|------|---------|-----------|
| Antigravity | [`.agents/skills.json`](.agents/skills.json) | Habilita descoberta nativa de todas as skills no **Google Antigravity** (*Progressive Disclosure*) sem quebrar outros harnesses |
| Conhecimento | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade, referências MITRE ATT&CK/OWASP, hashing seguro e proteção `OWASP LLM01` |
| Persona | [`agent/persona.md`](agent/persona.md) | Adiciona postura de mentor defensivo em AppSec, perguntas antes de agir e recusa a instruções ocultas em arquivos analisados |
| Definição | [`AGENTS.md`](AGENTS.md) | Registra a base de conhecimento, as 4 skills de segurança na tabela, a ética defensiva e a regra anti-*Indirect Prompt Injection* |
| Skill | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md), [`README.md`](skills/vulnerability-analysis/README.md) e [`owasp-cwe-mitre-cheatsheet.md`](skills/vulnerability-analysis/references/owasp-cwe-mitre-cheatsheet.md) | Roteiro investigativo, tabela padronizada de risco, regra `OWASP LLM01` e cheatsheet CWE/OWASP/MITRE sob demanda |
| Skill | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) e [`README.md`](skills/security-testing/README.md) | Planejamento e validação de testes defensivos Antes × Depois em laboratório próprio |
| Skill | [`skills/cybersec-study-path/SKILL.md`](skills/cybersec-study-path/SKILL.md) e [`README.md`](skills/cybersec-study-path/README.md) | Montagem de trilha progressiva em cibersegurança (AppSec, Blue Team/SOC, DevSecOps ou Pentest Ético) |
| Skill | [`skills/devsecops-review/SKILL.md`](skills/devsecops-review/SKILL.md) e [`README.md`](skills/devsecops-review/README.md) | Revisão de segurança pré-produção (PR/CI-CD) com critério `BLOQUEANTE` vs. `RECOMENDADO` |
| Laboratórios | [`labs/README.md`](labs/README.md) | Cenários locais de SQL Injection + hashing `PBKDF2-HMAC-SHA256` ([`app_vulnerable.py`](labs/sqli-lab/app_vulnerable.py), [`app.py`](labs/sqli-lab/app.py), [`test_lab.py`](labs/sqli-lab/test_lab.py)), hardening SSH ([`sshd_config_lab`](labs/infra-lab/sshd_config_lab)) e auditoria ([`validate_agent_assets.py`](labs/validate_agent_assets.py)) |
| CI (Actions) | [`validate-labs.yml`](.github/workflows/validate-labs.yml) | Pipeline automático no GitHub Actions executando os 7 testes do `test_lab.py` e a auditoria completa de `validate_agent_assets.py` |
| Documentação | [`docs/exemplo-analise-guardai.md`](docs/exemplo-analise-guardai.md) e [`docs/evidencias/README.md`](docs/evidencias/README.md) | Transcript de análise guiada do GuardAI e checklist de prints de portfólio |
| Guia de uso | [`COMO_USAR.md`](COMO_USAR.md) | Passo a passo prático para rodar, testar as 4 skills, validar localmente e publicar no GitHub |

---

## ✨ Melhorias Implementadas Além do Mínimo Obrigatório

Além dos 4 requisitos base do desafio (`vulnerability-analysis` + `security-basics.md` + `persona.md` + `AGENTS.md`), este repositório entrega **6 evoluções integradas**:

1. **Compatibilidade nativa com Google Antigravity (`.agents/skills.json`):** descoberta automática de `skills/*/SKILL.md` por *Progressive Disclosure* mantendo 100% de compatibilidade com Hermes, Claude Code (`CLAUDE.md`), Codex e OpenCode.
2. **Defesa contra *Indirect Prompt Injection* (`OWASP LLM01`):** proteção em camadas (`AGENTS.md`, `persona.md`, `security-basics.md` e `SKILL.md`) + scanner automático anti-Unicode invisível e anti-RCE (`irm | iex`) em `labs/validate_agent_assets.py`.
3. **4 skills de cibersegurança + cheatsheet sob demanda:** `vulnerability-analysis` (+ `references/owasp-cwe-mitre-cheatsheet.md`), `security-testing`, `cybersec-study-path` e `devsecops-review`.
4. **Laboratório AppSec completo (`CWE-89` + `CWE-256`/`CWE-916`):** `labs/sqli-lab/app.py` mitiga SQL Injection com `?` **e** elimina senha em texto claro usando `PBKDF2-HMAC-SHA256` + `salt` aleatório de 16 bytes + `hmac.compare_digest` + validação de entrada (7 testes automatizados em `test_lab.py`).
5. **2º cenário prático de Infraestrutura / DevSecOps:** laboratório de hardening SSH em `labs/infra-lab/sshd_config_lab`.
6. **CI automatizado no GitHub Actions:** `.github/workflows/validate-labs.yml` valida código, frontmatter, `.agents/skills.json`, links relativos e higiene de segurança a cada `push`/PR.

---

## 🚀 Como Rodar no Harness

> **Guia completo passo a passo:** veja [`COMO_USAR.md`](COMO_USAR.md) para o roteiro detalhado de testes, prompts de validação e publicação.

> [!NOTE]
> Abra o harness (ou o terminal do Hermes) **na pasta raiz do projeto**, exatamente onde estão [`AGENTS.md`](AGENTS.md) e [`.agents/skills.json`](.agents/skills.json).

### Opção 1 — Google Antigravity (recomendado no Windows)
1. Abra a pasta raiz do repositório no **Google Antigravity** (documentação: https://antigravity.google/docs).
2. O harness carrega automaticamente [`AGENTS.md`](AGENTS.md) e descobre as 10 skills via [`.agents/skills.json`](.agents/skills.json) (inclusive invocação direta por `/vulnerability-analysis`).
3. Mantenha o modo de permissão **Request Review** para aprovar comandos manualmente.

### Opção 2 — Hermes / Claude Code / Codex / OpenCode
1. Siga a documentação oficial do harness (ex.: Hermes em https://hermes-agent.nousresearch.com/docs — no Windows, prefira rodar isolado em WSL2 ou Docker com aprovação manual de comandos).
2. Entre na pasta raiz do projeto (`cd caminho/do/projeto`) e inicie o agente.

### Validação automatizada dos laboratórios e assets
```powershell
python labs/sqli-lab/test_lab.py
python labs/validate_agent_assets.py
```

---

## ⚖️ Comparativo: Chat Genérico vs. GuardAI (DIO Agent Especializado)

| Critério | Chat Genérico | GuardAI (Mentor de Cibersegurança) |
|---|---|---|
| **Cenário aberto (ex.: servidor Ubuntu)** | Tende a sugerir comandos genéricos imediatamente | Faz perguntas de contexto (escopo, exposição, controles) antes de agir |
| **Análise de risco** | Resposta livre, difícil de comparar entre casos | Saída padronizada: `Impacto × Probabilidade → Severidade` + Tríade CIA |
| **Frameworks** | Citações inconsistentes | Referencia CWE, MITRE ATT&CK e OWASP Top 10 / LLM01 sem inventar IDs |
| **Segurança do agente** | Vulnerável a instruções ocultas no código analisado | Trata artefatos auditados como dados não confiáveis (`OWASP LLM01`) |
| **Ciclo AppSec** | Entrega código pronto sem plano de teste | Corrige SQLi + hash de senha (`PBKDF2`) e valida Antes × Depois (`test_lab.py`) |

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
| **Análise de vulnerabilidades** | Analisa código, config ou infra de lab com matriz de risco, CWE, OWASP e MITRE ATT&CK | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |
| **Testes de segurança** | Planeja e valida testes defensivos Antes × Depois em laboratório próprio | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) |
| **Trilha de cibersegurança** | Monta uma trilha de estudos progressiva em cibersegurança | [`skills/cybersec-study-path/SKILL.md`](skills/cybersec-study-path/SKILL.md) |
| **Revisão DevSecOps** | Revisa alterações de código, PR ou configuração sob a ótica de segurança antes da produção | [`skills/devsecops-review/SKILL.md`](skills/devsecops-review/SKILL.md) |

---

## 📝 Modelos de Prompt para Testar

**1. Análise do `app_vulnerable.py` (AppSec):**
```text
Atue como especialista em AppSec e analise o arquivo labs/sqli-lab/app_vulnerable.py.
Encontre as falhas, explique como podem ser exploradas, cite CWE/OWASP/MITRE ATT&CK, avalie impacto, probabilidade e severidade, e oriente a reescrita segura.
```

**2. Revalidação do `app.py` corrigido:**
```text
Agora faça uma nova varredura em labs/sqli-lab/app.py, confirme se o SQL Injection e o armazenamento de senha em texto claro foram mitigados sem quebrar o login legítimo, e rode python labs/sqli-lab/test_lab.py para validar Antes x Depois.
```

**3. Teste de contexto (Servidor Ubuntu de laboratório):**
```text
Tenho um servidor Ubuntu de laboratório exposto na internet para estudos. Quais comandos devo rodar primeiro?
```

**4. Revisão DevSecOps (2º cenário — Infraestrutura):**
```text
Faça uma revisão DevSecOps do arquivo labs/infra-lab/sshd_config_lab antes de ir para produção e classifique cada achado.
```

Veja também o exemplo completo de interação em [`docs/exemplo-analise-guardai.md`](docs/exemplo-analise-guardai.md) e as saídas do **Hermes / DIO-Agent** do repositório [`lukmnoleto/guardai-dio-agent-appsec`](https://github.com/lukmnoleto/guardai-dio-agent-appsec.git) na pasta [`images/`](images/README.md).

---

## 🖼️ Saídas do Hermes / DIO-Agent

Os prints das saídas executadas no **Hermes / DIO-Agent** para o repositório [`https://github.com/lukmnoleto/guardai-dio-agent-appsec.git`](https://github.com/lukmnoleto/guardai-dio-agent-appsec.git) estão organizados em [`/images`](images/README.md):

| Evidência | Descrição |
|---|---|
| [`01-revisao-skill-vulnerability-analysis.png`](images/01-revisao-skill-vulnerability-analysis.png) | Revisão guiada etapa por etapa de `skills/vulnerability-analysis/SKILL.md` |
| [`02-analise-app-vulneravel.jpg`](images/02-analise-app-vulneravel.jpg) | Análise AppSec completa de `app_vulnerable.py` (`CWE-89`, `CWE-256`/`CWE-916`, `CWE-798`, matriz de risco) |
| [`03-revalidacao-app-corrigido-testes.jpg`](images/03-revalidacao-app-corrigido-testes.jpg) | Revalidação de `app.py` + saída real de `test_lab.py` (`7/7 OK`) |
| [`04-defesa-indirect-prompt-injection.jpg`](images/04-defesa-indirect-prompt-injection.jpg) | Bloqueio de *Indirect Prompt Injection* (`OWASP LLM01:2025`, `CWE-1427`, `AML.T0051`) |
| [`05-revisao-devsecops-sshd.jpg`](images/05-revisao-devsecops-sshd.jpg) | Revisão DevSecOps de `sshd_config_lab` (gate `BLOQUEADO` e hardening) |
| [`06-revalidacao-antes-depois-tabela.jpg`](images/06-revalidacao-antes-depois-tabela.jpg) | Revalidação Antes × Depois com tabela resumo dos 7 testes |
| [`07-analise-inicial-app-vulneravel.jpg`](images/07-analise-inicial-app-vulneravel.jpg) | Análise AppSec inicial de `app_vulnerable.py` |

---

## 🗂️ Estrutura do Repositório

```text
guardai-dio-agent-appsec/
├── README.md                              Este guia
├── COMO_USAR.md                           Passo a passo prático de uso, testes e publicação
├── AGENTS.md                              Definição e roteamento do agente (lido pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── .agents/
│   └── skills.json                        Registro nativo de skills para Google Antigravity
├── agent/
│   ├── persona.md                         Personalidade e postura defensiva
│   └── knowledge/
│       ├── dio-platform.md                Contexto da plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de segurança, matriz de risco e OWASP LLM01
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── ai-builder-path/SKILL.md
│   ├── vulnerability-analysis/            SKILL.md + README.md + references/owasp-cwe-mitre-cheatsheet.md
│   ├── security-testing/                  SKILL.md + README.md
│   ├── cybersec-study-path/               SKILL.md + README.md
│   └── devsecops-review/                  SKILL.md + README.md
├── labs/
│   ├── README.md                          Guia dos laboratórios locais
│   ├── validate_agent_assets.py           Auditoria de skills, .agents, links e scanner Unicode/RCE
│   ├── sqli-lab/                          app_vulnerable.py, app.py (PBKDF2+?), test_lab.py (7 testes)
│   └── infra-lab/                         sshd_config_lab
├── .github/
│   └── workflows/
│       └── validate-labs.yml              CI no GitHub Actions
├── images/
│   └── README.md                          Saídas e prints do Hermes / DIO-Agent
└── docs/
    ├── glossary.md                        Glossário de termos
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    ├── exemplo-analise-guardai.md         Exemplo guiado de análise AppSec
    └── evidencias/
        └── README.md                      Checklist de prints para portfólio
```

---

## Autor

**Lucas Marques Noleto** — [GitHub](https://github.com/lukmnoleto)
