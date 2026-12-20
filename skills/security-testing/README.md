# Skill: Testes de Segurança Defensivos (`security-testing`)

Esta skill guia o estudante no planejamento e na validação de **testes de segurança defensivos** em ambiente de laboratório próprio, garantindo que tanto a falha quanto a correção sejam comprovadas por evidências.

## Quando ela é acionada

O agente usa esta skill quando você pede para:
- Testar se um código corrigido (como `app.py`) realmente bloqueou uma vulnerabilidade;
- Montar um roteiro de verificação Antes × Depois em laboratório local;
- Validar configurações de segurança em um servidor ou container de estudos.

## Princípio de segurança

Os testes são sempre **locais, isolados e não destrutivos** (por exemplo, usando banco SQLite em memória ou arquivos de configuração fictícios). O agente não gera comandos contra alvos externos.

## Exemplo de uso

- *"Quero validar em laboratório local se a consulta parametrizada do meu `app.py` realmente bloqueou o SQL Injection sem quebrar o login normal."*
