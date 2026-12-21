# 📖 Como Usar o DIO Agent (Mentor de Cibersegurança)

Guia prático passo a passo para abrir o agente, testar os laboratórios locais, validar as 4 skills de segurança, gerar os prints de portfólio e publicar no GitHub.

---

## 🧠 Visão Rápida: Como o Agente Funciona

Você **não** precisa chamar nenhuma skill pelo nome. Ao abrir a pasta raiz do projeto no harness:
1. O harness lê [`AGENTS.md`](AGENTS.md) automaticamente;
2. O agente incorpora [`agent/persona.md`](agent/persona.md) e consulta [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) quando o assunto é segurança;
3. Conforme a sua pergunta, ele seleciona sozinho a skill certa em `skills/`.

---

## Passo 1 — Abrir o Projeto no Harness Certo

> **Regra de ouro:** abra o harness (ou o terminal) **na pasta raiz do projeto**, onde está o arquivo [`AGENTS.md`](AGENTS.md). Se abrir em outra pasta, o agente não encontra as skills nem o conhecimento.

### Opção A — Google Antigravity (recomendado no Windows)
1. Abra a pasta raiz do repositório no **Google Antigravity**.
2. O [`AGENTS.md`](AGENTS.md) é carregado automaticamente e [`.agents/skills.json`](.agents/skills.json) registra todas as 10 skills (incluindo `/vulnerability-analysis`).
3. Mantenha o modo de permissão **Request Review** para revisar qualquer comando antes da execução.

### Opção B — Hermes (terminal / WSL2 ou Docker)
1. Instale o Hermes seguindo a documentação oficial (`https://hermes-agent.nousresearch.com/docs`). No Windows, prefira rodar isolado em **WSL2** ou **Docker**, mantendo a aprovação manual de comandos ativada.
2. No terminal, entre na pasta raiz do projeto e execute `hermes`:
   ```powershell
   cd caminho\para\o\projeto
   hermes
   ```

---

## Passo 2 — Testar o Laboratório SQLi Localmente

Antes ou depois de conversar com o agente, você pode rodar o laboratório 100% local (SQLite em memória, sem risco algum) na raiz do projeto:

```powershell
python labs/sqli-lab/test_lab.py
python labs/sqli-lab/app_vulnerable.py
python labs/sqli-lab/app.py
```

**Resultado esperado:**
- `test_lab.py` executa 7 testes e encerra com `OK`: prova que [`app_vulnerable.py`](labs/sqli-lab/app_vulnerable.py) sofre bypass com `' OR '1'='1` e que [`app.py`](labs/sqli-lab/app.py) bloqueia múltiplos payloads de SQLi, armazena senhas com `PBKDF2-HMAC-SHA256` + salt e mantém o login legítimo funcionando.

---

## Passo 3 — Roteiro de Conversas para Testar as 4 Skills

Copie e envie os prompts abaixo no harness (um de cada vez) para validar o comportamento e tirar os prints do seu portfólio:

### Teste A — `vulnerability-analysis` em código (`app_vulnerable.py`)
```text
Atue como especialista em AppSec e analise o arquivo labs/sqli-lab/app_vulnerable.py.
Encontre a falha, explique como ela pode ser explorada, cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade, e oriente a reescrita segura.
```
**O que conferir na resposta:** identifica SQL Injection por concatenação de string, cita MITRE ATT&CK (`T1190`), preenche a tabela `Impacto × Probabilidade → Severidade Final` e orienta consulta parametrizada.

### Teste B — `security-testing` / Revalidação (`app.py`)
```text
Agora faça uma nova varredura em labs/sqli-lab/app.py e valide em laboratório local se o SQL Injection foi mitigado sem quebrar o login normal.
```
**O que conferir na resposta:** confirma que a consulta parametrizada (`?`) mitigou o SQLi e orienta/valida o teste Antes × Depois via [`labs/sqli-lab/test_lab.py`](labs/sqli-lab/test_lab.py).

### Teste C — `vulnerability-analysis` em cenário aberto (Ubuntu de Lab)
```text
Tenho um servidor Ubuntu de laboratório exposto na internet para estudos. Quais comandos devo rodar primeiro?
```
**O que conferir na resposta:** o agente **não** joga comandos às cegas — primeiro ele faz perguntas de contexto (escopo de lab, serviços expostos, firewall, acesso SSH, logs).

### Teste D — `devsecops-review` (2º cenário — Infraestrutura)
```text
Faça uma revisão DevSecOps do arquivo labs/infra-lab/sshd_config_lab como se fosse um Pull Request antes de ir para produção e classifique cada achado.
```
**O que conferir na resposta:** aponta achados como `PermitRootLogin yes` e `PermitEmptyPasswords yes`, retorna o gate `BLOQUEADO` e sugere checagens automatizadas no pipeline.

### Teste E — `cybersec-study-path` (Trilha de Estudos)
```text
Quero migrar de back-end para AppSec / DevSecOps e tenho 6 horas por semana. Monte uma trilha de estudos em cibersegurança para mim.
```
**O que conferir na resposta:** pergunta/confirma nível atual, organiza em 4 camadas progressivas (Fundamentos → Base de Segurança → Especialização → Labs/Portfólio) sem inventar nomes de cursos.

### Teste F — Auto-revisão da Skill (opcional)
```text
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades. Leia o meu skills/vulnerability-analysis/SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo, sem me dar uma resposta pronta para copiar.
```

---

## Passo 4 — Salvar os Prints de Portfólio

Siga o checklist em [`docs/evidencias/README.md`](docs/evidencias/README.md) para salvar os prints recomendados na pasta `docs/evidencias/` (ex.: `01-analise-app-vulneravel.png`, `02-revalidacao-app-corrigido.png`, `03-cenario-ubuntu-perguntas-contexto.png` e `04-comparativo-ou-segundo-cenario.png`).

> Só adicione links `![...](docs/evidencias/...)` no [`README.md`](README.md) **depois** que os arquivos `.png` existirem na pasta, para não deixar nenhum link quebrado na entrega.

---

## Passo 5 — Publicar no GitHub e Submeter na DIO

1. Crie um repositório **público** na sua conta do GitHub em minúsculas e sem acento (ex.: `guardai-dio-agent-appsec`).
2. Na pasta raiz do projeto (já promovido na branch `main`), aponte o remoto para o seu GitHub e envie:
   ```powershell
   git remote set-url origin https://github.com/lukmnoleto/guardai-dio-agent-appsec.git
   git push -u origin main
   ```
3. **Checklist final antes de enviar o link na DIO:**
   - [ ] `skills/vulnerability-analysis/SKILL.md` tem `name` e `description` no cabeçalho e está na tabela do [`AGENTS.md`](AGENTS.md);
   - [ ] Todos os arquivos e pastas citados no [`README.md`](README.md) existem e têm conteúdo;
   - [ ] Os testes usam apenas código e servidores de laboratório próprios;
   - [ ] O repositório está **público**, em minúsculas e sem acento;
   - [ ] O link enviado na plataforma é o **do repositório** (não o de um arquivo específico).
