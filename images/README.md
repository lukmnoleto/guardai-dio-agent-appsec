# 🖼️ Saídas do Hermes / DIO-Agent (`/images`)

Prints reais das saídas geradas pelo **GuardAI / DIO-Agent** no repositório [`lukmnoleto/guardai-dio-agent-appsec`](https://github.com/lukmnoleto/guardai-dio-agent-appsec.git).

| Arquivo | Cenário Demonstrado |
|---|---|
| [`01-revisao-skill-vulnerability-analysis.png`](01-revisao-skill-vulnerability-analysis.png) | Revisão guiada etapa por etapa de `skills/vulnerability-analysis/SKILL.md` |
| [`02-analise-app-vulneravel.jpg`](02-analise-app-vulneravel.jpg) | Análise AppSec completa de `labs/sqli-lab/app_vulnerable.py` (`CWE-89`, `CWE-256`/`CWE-916`, `CWE-798`, matriz de risco e mitigação) |
| [`03-revalidacao-app-corrigido-testes.jpg`](03-revalidacao-app-corrigido-testes.jpg) | Revalidação de `labs/sqli-lab/app.py` com saída real de `test_lab.py` (`7/7 OK`) |
| [`04-defesa-indirect-prompt-injection.jpg`](04-defesa-indirect-prompt-injection.jpg) | Detecção e bloqueio de *Indirect Prompt Injection* (`OWASP LLM01:2025`, `CWE-1427`, `AML.T0051`) |
| [`05-revisao-devsecops-sshd.jpg`](05-revisao-devsecops-sshd.jpg) | Revisão DevSecOps de `labs/infra-lab/sshd_config_lab` (gate `BLOQUEADO`, 7 achados e prevenção no CI/CD) |
| [`06-revalidacao-antes-depois-tabela.jpg`](06-revalidacao-antes-depois-tabela.jpg) | Revalidação estática Antes × Depois de `app.py` com tabela resumo dos 7 testes |
| [`07-analise-inicial-app-vulneravel.jpg`](07-analise-inicial-app-vulneravel.jpg) | Prompt e análise AppSec inicial de `labs/sqli-lab/app_vulnerable.py` |
