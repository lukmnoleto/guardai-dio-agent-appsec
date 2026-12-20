# Guia de Evidências para o Portfólio

Use esta pasta (`docs/evidencias/`) para guardar os prints dos seus testes com o **DIO Agent** antes de publicar no GitHub.

## Checklist de prints recomendados

1. **`01-analise-app-vulneravel.png`**
   - Prompt pedindo análise do `labs/sqli-lab/app_vulnerable.py` como especialista em AppSec.
   - Deve mostrar: identificação do SQL Injection, explicação da exploração, referência MITRE ATT&CK (`T1190`), matriz `Impacto × Probabilidade × Severidade` e orientação da consulta parametrizada.
2. **`02-revalidacao-app-corrigido.png`**
   - Nova varredura sobre `labs/sqli-lab/app.py` (e/ou saída do `python labs/sqli-lab/test_lab.py`) confirmando que o SQL Injection foi mitigado.
3. **`03-cenario-ubuntu-perguntas-contexto.png`**
   - Cenário aberto (ex.: *"Tenho um servidor Ubuntu de laboratório exposto na internet, o que devo fazer?"*) provando que o agente **faz perguntas de contexto antes de sugerir comandos**.
4. **`04-comparativo-ou-segundo-cenario.png`** *(opcional, diferencial)*
   - Mesma pergunta em um chat genérico vs. no DIO Agent, ou análise do cenário de infraestrutura (`labs/infra-lab/sshd_config_lab`) / revisão DevSecOps.

## Dica antes de enviar o repositório

Depois de salvar os arquivos `.png` nesta pasta, você pode embuti-los no `README.md` principal usando a sintaxe padrão de imagem Markdown apontando para `docs/evidencias/seu-print.png`.
