# Guia de Evidências para o Portfólio

Use esta pasta (`docs/evidencias/`) para guardar os **4 prints essenciais** dos testes com o **GuardAI**.

## Checklist dos 4 prints essenciais

1. **`01-analise-app-vulneravel.png`**
   - Análise de `labs/sqli-lab/app_vulnerable.py` mostrando SQL Injection (`CWE-89`), senha em texto claro (`CWE-256`/`CWE-916`), MITRE ATT&CK (`T1190`), matriz `Impacto × Probabilidade → Severidade` e orientação da correção.
2. **`02-revalidacao-app-corrigido.png`**
   - Revalidação de `labs/sqli-lab/app.py` + saída `7/7 OK` do `python labs/sqli-lab/test_lab.py` comprovando consulta parametrizada (`?`) e `PBKDF2-HMAC-SHA256` com salt.
3. **`03-cenario-ubuntu-perguntas-contexto.png`**
   - Cenário aberto do servidor Ubuntu de laboratório provando que o agente **faz perguntas de contexto antes de sugerir comandos**.
4. **`04-revisao-devsecops-sshd.png`**
   - Revisão DevSecOps de `labs/infra-lab/sshd_config_lab` apontando achados críticos e o gate `BLOQUEADO`.

## Dica antes de enviar o repositório

Depois de salvar os 4 arquivos `.png` nesta pasta, embuta-os no `README.md` principal apontando para `docs/evidencias/seu-print.png`.
