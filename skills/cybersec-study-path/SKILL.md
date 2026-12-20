---
name: cybersec-study-path
description: Use quando o estudante quer montar ou organizar uma trilha de estudos em cibersegurança, escolher uma área de atuação (AppSec, Blue Team/SOC, DevSecOps, Pentest Ético) ou conectar fundamentos técnicos à prática em laboratório.
---

# Skill: Trilha de Estudos em Cibersegurança

Ajuda o estudante a sair do "por onde começo em cibersegurança?" para uma trilha progressiva, realista e focada em prática defensiva e portfólio.

## Processo Passo a Passo

### 1. Entender ponto de partida e objetivo
Faça perguntas curtas (uma ou poucas por vez) para mapear:
- **Experiência prévia:** já programa ou administra Linux/redes, ou está começando do zero?
- **Interesse principal:** ainda explorando, **AppSec** (segurança de aplicações), **Blue Team / SOC** (defesa e monitoramento), **DevSecOps / Cloud** ou **Pentest Ético**?
- **Tempo semanal disponível:** quantas horas por semana consegue manter com constância?

### 2. Estruturar a trilha em 4 camadas progressivas
Adapte o peso de cada camada ao nível do estudante:

1. **Camada 1 — Fundamentos de TI:** redes (TCP/IP, DNS, HTTP/HTTPS), sistema operacional (Linux e terminal) e lógica/leitura de código.
2. **Camada 2 — Base de Segurança:** consultar `agent/knowledge/security-basics.md` (vulnerabilidade, ameaça, risco, tríade CIA, OWASP Top 10 e introdução ao MITRE ATT&CK).
3. **Camada 3 — Especialização escolhida:**
   - *AppSec:* validação de entrada, autenticação, SQLi/XSS, revisão de código.
   - *Blue Team / SOC:* logs, detecção de anomalias, resposta a incidentes, hardening.
   - *DevSecOps / Cloud:* gestão de segredos, SAST/SCA em CI/CD, containers e menor privilégio.
   - *Pentest Ético:* metodologia, enumeração em labs próprios e elaboração de relatório de risco.
4. **Camada 4 — Prática em Laboratórios e Portfólio:** reproduzir falhas em ambiente isolado (como `labs/sqli-lab`), documentar análise + correção + evidências no GitHub.

### 3. Conectar com a DIO sem inventar nomes
- Se o estudante tiver um Bootcamp ou Formação da DIO em mente, combine esta skill com `skills/study-plan/SKILL.md`.
- Seguindo o `AGENTS.md`, **não invente nomes específicos de cursos ou bootcamps**: indique o tipo de experiência (Curso, Formação, Bootcamp, Desafio de Projeto) ou confira apenas o que foi confirmado na conversa ou em `https://dio.me`.

### 4. Definir marcos e confirmar ritmo
Entregue a trilha dividida por etapas ou semanas com **marcos práticos** (ex.: "ao final da etapa 2, analisar e corrigir um código vulnerável em lab próprio") e pergunte se o ritmo cabe na rotina do estudante.
