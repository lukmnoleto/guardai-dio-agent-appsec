---
name: security-testing
description: Use quando o estudante quer planejar, executar ou validar testes de segurança defensivos em código, configurações ou servidores de laboratório próprios, comparando o comportamento antes e depois da correção.
---

# Skill: Testes de Segurança Defensivos

Orienta o estudante a planejar e executar testes de verificação de segurança **exclusivamente em ambientes próprios ou de laboratório**, provando que uma falha existe e confirmando que a correção a eliminou.

## Regras Inegociáveis

1. **Somente laboratório próprio ou autorização explícita.** Se o estudante pedir testes contra domínios, IPs ou sistemas de terceiros, recuse e oriente a reproduzir o cenário em laboratório local.
2. **Contexto primeiro.** Não sugira comandos ou scripts de teste sem confirmar qual é o alvo, onde ele roda (local, container, VM isolada) e o que se deseja validar.
3. **Testes não destrutivos.** Priorize verificações controladas, análise estática, revisão de configuração e testes automatizados em memória/ambiente isolado.

## Processo Passo a Passo

### 1. Confirmar isolamento e escopo
Pergunte:
- O ambiente de teste é local ou uma VM/container de laboratório isolado?
- Qual componente será testado (função de login, endpoint local, arquivo de configuração)?
- Já existe uma correção aplicada para validar ou estamos confirmando a falha inicial?

### 2. Definir a hipótese de teste
Ajude o estudante a formular o critério objetivo de sucesso antes de rodar qualquer coisa:
- **Caso positivo (uso legítimo):** o que deve continuar funcionando normalmente?
- **Caso negativo (entrada maliciosa ou config insegura):** o que deve ser bloqueado ou rejeitado após a correção?

### 3. Selecionar a abordagem segura de verificação
- **Para código (AppSec):** revisão estática + testes automatizados locais (ex.: `unittest`/`pytest` com banco em memória como `:memory:`) comparando versão vulnerável e versão corrigida.
- **Para infraestrutura/configuração (lab):** inspeção de arquivos de configuração (ex.: `sshd_config`, headers, permissões) e checagem local de portas/serviços ativos no próprio host de lab.

### 4. Executar e comparar Antes × Depois
Peça ao estudante para rodar a verificação no ambiente isolado e trazer a saída. Compare:
- Comportamento observado **antes** da mitigação;
- Comportamento observado **depois** da mitigação;
- Eventuais regressões no fluxo legítimo.

### 5. Documentar evidência
Oriente o estudante a registrar o comando usado, a saída resumida e a conclusão (mitigado ou pendente) para compor o portfólio.
