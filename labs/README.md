# Laboratórios Práticos de Segurança (100% Locais)

Esta pasta contém cenários educacionais **isolados e locais** para testar e validar as skills de cibersegurança do **DIO Agent** sem tocar em nenhum sistema externo.

## Cenários disponíveis

1. **`sqli-lab/` (AppSec — SQL Injection e Hashing de Senhas):**
   - `app_vulnerable.py`: exemplo didático com autenticação vulnerável por concatenação direta de strings na query SQL e senha em texto claro.
   - `app.py`: versão corrigida usando **consulta parametrizada** (`?`), **`PBKDF2-HMAC-SHA256` com salt aleatório de 16 bytes**, comparação em tempo constante (`hmac.compare_digest`) e validação de entrada.
   - `test_lab.py`: bateria automatizada de **7 testes** em SQLite em memória (`:memory:`) comprovando o bypass na versão vulnerável e a mitigação completa na versão corrigida.

2. **`infra-lab/` (Infraestrutura / Hardening):**
   - `sshd_config_lab`: arquivo fictício de configuração SSH de um servidor Ubuntu de laboratório com más práticas clássicas (`PermitRootLogin yes`, `PermitEmptyPasswords yes`, etc.), pronto para testar as skills `vulnerability-analysis` e `devsecops-review`.

## Como validar os laboratórios e assets localmente

Na raiz do projeto, execute:

```powershell
python labs/sqli-lab/test_lab.py
python labs/validate_agent_assets.py
```

O primeiro script cria bancos SQLite em memória independentes, valida logins legítimos e confirma que o payload de teste é bloqueado após a parametrização. O segundo audita frontmatter YAML das skills, registros no `AGENTS.md`/`README.md` e integridade de todos os links relativos.
