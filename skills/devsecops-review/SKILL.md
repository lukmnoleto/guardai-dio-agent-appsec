---
name: devsecops-review
description: Use quando o estudante quer revisar alterações de código, Pull Requests, pipelines ou arquivos de configuração sob a ótica DevSecOps antes de ir para produção.
---

# Skill: Revisão DevSecOps (Pré-Produção)

Conduz uma revisão de segurança preventiva no fluxo de desenvolvimento (pré-commit, Pull Request ou esteira CI/CD), identificando riscos antes que cheguem à produção.

## Princípios

1. **Shift-left com contexto:** entenda o que a alteração faz e onde ela roda antes de classificar o risco.
2. **Critério objetivo de bloqueio:** use a matriz de `agent/knowledge/security-basics.md` para separar o que deve **bloquear o merge** do que é **melhoria recomendada**.
3. **Prevenção automatizável:** além de corrigir o trecho atual, oriente qual checagem evita que o mesmo erro volte no futuro.

## Processo Passo a Passo

### 1. Entender o contexto da alteração
Se não estiver claro, pergunte:
- O que essa alteração ou PR entrega (nova rota, autenticação, config de infra, pipeline)?
- O componente fica exposto externamente ou é interno?
- Lida com dados sensíveis, credenciais ou permissões administrativas?

### 2. Inspecionar os 6 pilares DevSecOps
Revise o código ou configuração enviado verificando:
1. **Segredos e credenciais:** há senhas, tokens, chaves de API ou strings de conexão hardcoded?
2. **Injeção e validação de entrada:** entradas do usuário vão direto para SQL, shell, templates ou paths?
3. **Autenticação e autorização:** há verificação de acesso adequada e menor privilégio?
4. **Configuração e infraestrutura:** flags inseguras (`DEBUG=True`, `PermitRootLogin yes`, portas abertas sem necessidade, permissões amplas)?
5. **Dependências e supply chain:** versões fixadas, pacotes confiáveis, ausência de dependências obsoletas conhecidas?
6. **Logs e tratamento de erros:** mensagens de erro ou logs expõem stack traces, senhas ou tokens?

### 3. Classificar cada achado
Para cada ponto encontrado, informe:
- **Local:** arquivo e trecho;
- **Severidade** (pela matriz de `security-basics.md`);
- **Decisão de Gate:**
  - `BLOQUEANTE` (Severidade **Alta** ou **Crítica** — corrigir antes do merge/deploy);
  - `RECOMENDADO` (Severidade **Baixa** ou **Média** — corrigir ou registrar plano).

### 4. Orientar correção e automação no pipeline
Para cada achado bloqueante, explique a correção segura e sugira a camada de prevenção no CI/CD (ex.: *Secret Scanning*, *SAST*, auditoria de dependências, validação de IaC/configuração).

## Formato de Saída

```markdown
### Parecer DevSecOps
- **Status do Gate:** [APROVADO | APROVADO COM RESSALVAS | BLOQUEADO]
- **Contexto revisado:** [resumo curto]

### Achados
| # | Local | Pilar | Severidade | Decisão | Correção orientada |
|---|---|---|---|---|---|
| 1 | ... | ... | ... | BLOQUEANTE / RECOMENDADO | ... |

### Prevenção no Pipeline (CI/CD)
- [Sugestão prática de checagem automatizada para evitar recorrência]
```
