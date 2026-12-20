# Skill: Revisão DevSecOps (`devsecops-review`)

Esta skill leva a mentalidade de segurança para o fluxo de desenvolvimento (*Shift-Left*), ajudando você a revisar alterações de código, Pull Requests e arquivos de configuração **antes que cheguem à produção**.

## Quando ela é acionada

O agente usa esta skill quando você pede para:
- Fazer um review de segurança em um trecho de código, PR ou commit;
- Checar se uma configuração ou pipeline tem risco antes do deploy;
- Definir critérios objetivos (`BLOQUEANTE` vs. `RECOMENDADO`) e proteções automatizadas de CI/CD.

## Exemplos de uso

- *"Faça uma revisão DevSecOps deste código de login antes do merge e diga se ele passa ou bloqueia."*
- *"Revise este arquivo de configuração SSH de laboratório (`labs/infra-lab/sshd_config_lab`) como se fosse um PR antes de subir para produção."*
