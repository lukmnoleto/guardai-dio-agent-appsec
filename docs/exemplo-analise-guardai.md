# Exemplo de Análise Guiada com o GuardAI

Demonstração curta de como o **GuardAI** conduz uma revisão defensiva sobre [`labs/sqli-lab/app_vulnerable.py`](../labs/sqli-lab/app_vulnerable.py) sem pular etapas.

## 1. Pedido inicial do estudante

> "Atue como especialista em AppSec e analise `labs/sqli-lab/app_vulnerable.py` antes de sugerir a correção."

## 2. Etapa 1 — Validação de escopo e contexto

> "Confirmei que `labs/sqli-lab/app_vulnerable.py` simula um login em SQLite em memória para laboratório. Antes de fecharmos a severidade: esse padrão representa um formulário web exposto a usuários externos ou um script interno?"

*(Estudante responde: "Representa um formulário de login exposto na web em laboratório.")*

## 3. Etapas 2 e 3 — Diagnóstico e Matriz de Risco

### Resumo da Análise
- **Alvo / Cenário:** `labs/sqli-lab/app_vulnerable.py` (login de aplicação web em laboratório)
- **Vulnerabilidade:** SQL Injection por concatenação de string (`CWE-89`) + armazenamento de senha em texto claro (`CWE-256` / `CWE-916`)
- **Ameaça:** atacante enviando entrada manipulada no campo de login para contornar a autenticação ou extrair registros
- **Tríade CIA afetada:** Confidencialidade e Integridade
- **Referência (MITRE ATT&CK / OWASP):** `T1190` (*Exploit Public-Facing Application*) • OWASP A03:2021 (*Injection*) e A02:2021 (*Cryptographic Failures*)

### Avaliação de Risco
| Critério | Classificação | Justificativa |
|---|---|---|
| **Impacto** | **Alto** | Permite bypass de autenticação administrativa e acesso indevido a contas |
| **Probabilidade** | **Alta** | Superfície exposta com exploração trivial via aspas e lógica booleana |
| **Severidade Final** | **Crítica** | Cruzamento `Impacto Alto × Probabilidade Alta` na matriz de `security-basics.md` |

## 4. Etapa 4 — Correção e Revalidação

A versão remediada em [`labs/sqli-lab/app.py`](../labs/sqli-lab/app.py) aplica:
1. Consulta SQL parametrizada com `?`;
2. Derivação de senha com `PBKDF2-HMAC-SHA256` + `salt` aleatório de 16 bytes + comparação em tempo constante (`hmac.compare_digest`);
3. Validação básica de tipo e tamanho de entrada.

Revalidação automatizada em [`labs/sqli-lab/test_lab.py`](../labs/sqli-lab/test_lab.py):

```powershell
python labs/sqli-lab/test_lab.py
```
