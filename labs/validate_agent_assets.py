"""Valida skills, .agents/skills.json, base de conhecimento, links relativos e higiene de seguranca."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECURITY_SKILLS = (
    "vulnerability-analysis",
    "security-testing",
    "cybersec-study-path",
    "devsecops-review",
)
INVISIBLE_CODEPOINTS = {
    0x200B,
    0x200C,
    0x200D,
    0x200E,
    0x200F,
    0x202A,
    0x202B,
    0x202C,
    0x202D,
    0x202E,
    0x2060,
    0xFEFF,
}
RCE_PATTERN = re.compile(r"irm\s+https?://.*\|\s*iex", re.IGNORECASE)


def main() -> int:
    errors: list[str] = []

    # 1. Validar .agents/skills.json (descoberta nativa Google Antigravity)
    skills_json = ROOT / ".agents" / "skills.json"
    if not skills_json.is_file():
        errors.append("Arquivo obrigatorio ausente: .agents/skills.json")
    else:
        try:
            cfg = json.loads(skills_json.read_text(encoding="utf-8"))
            entries = cfg.get("entries", [])
            if not isinstance(entries, list) or not entries:
                errors.append(".agents/skills.json deve conter lista 'entries' nao vazia")
            else:
                for entry in entries:
                    rel_path = entry.get("path") if isinstance(entry, dict) else None
                    if not rel_path or not (ROOT / rel_path).is_dir():
                        errors.append(f"Caminho invalido em .agents/skills.json: {rel_path}")
        except json.JSONDecodeError as exc:
            errors.append(f"JSON invalido em .agents/skills.json: {exc}")

    # 2. Validar todas as skills (frontmatter + corpo)
    skills_dir = ROOT / "skills"
    skill_folders = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    for folder in skill_folders:
        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"Falta SKILL.md em skills/{folder.name}")
            continue
        content = skill_md.read_text(encoding="utf-8", errors="replace")
        pattern = rf"(?ms)^---\s*\r?\nname:\s*{re.escape(folder.name)}\s*\r?\ndescription:\s*\S+.*?---\s*\r?\n.+\S"
        if not re.search(pattern, content):
            errors.append(f"Frontmatter ou corpo invalido em skills/{folder.name}/SKILL.md")

    agents_md = ROOT / "AGENTS.md"
    readme_md = ROOT / "README.md"
    agents_text = agents_md.read_text(encoding="utf-8", errors="replace")
    readme_text = readme_md.read_text(encoding="utf-8", errors="replace")

    for skill in SECURITY_SKILLS:
        s_readme = skills_dir / skill / "README.md"
        if not s_readme.is_file() or s_readme.stat().st_size == 0:
            errors.append(f"Falta README.md com conteudo em skills/{skill}")
        ref = f"skills/{skill}/SKILL.md"
        if ref not in agents_text:
            errors.append(f"Skill {skill} ausente em AGENTS.md")
        if ref not in readme_text:
            errors.append(f"Skill {skill} ausente em README.md")

    # 3. Validar arquivos obrigatorios de conhecimento, referencias e guias
    required_files = (
        "agent/knowledge/security-basics.md",
        "skills/vulnerability-analysis/references/owasp-cwe-mitre-cheatsheet.md",
        "docs/exemplo-analise-guardai.md",
        "COMO_USAR.md",
    )
    for required in required_files:
        req_path = ROOT / required
        if not req_path.is_file() or req_path.stat().st_size == 0:
            errors.append(f"Arquivo obrigatorio ausente ou vazio: {required}")

    # 4. Validar links relativos (respeitando o diretorio de cada documento, como no GitHub)
    docs_to_check = [
        readme_md,
        ROOT / "COMO_USAR.md",
        agents_md,
        ROOT / "labs" / "README.md",
        ROOT / "docs" / "evidencias" / "README.md",
        ROOT / "docs" / "exemplo-analise-guardai.md",
        *sorted((ROOT / "skills").glob("*/README.md")),
    ]

    checked_links = 0
    for doc in docs_to_check:
        if not doc.is_file():
            errors.append(f"Documento ausente para validacao: {doc.relative_to(ROOT)}")
            continue
        text = doc.read_text(encoding="utf-8", errors="replace")
        # Ignora blocos de codigo e exemplos de link inteiros dentro de crases
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.S)
        text_no_code = re.sub(
            r"`([^`\n]+)`",
            lambda m: "" if "](" in m.group(1) else m.group(0),
            text_no_code,
        )
        for match in re.finditer(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]+)?\)", text_no_code):
            link = match.group(1).strip()
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            checked_links += 1
            clean_link = link[2:] if link.startswith("./") else link
            if clean_link.endswith("..."):
                errors.append(f"Placeholder de link fora de bloco de codigo em {doc.relative_to(ROOT)}: {link}")
                continue
            target = (doc.parent / clean_link).resolve()
            if not target.exists():
                errors.append(f"Link quebrado em {doc.relative_to(ROOT)}: {link}")
            elif target.is_file() and target.stat().st_size == 0:
                errors.append(f"Arquivo vazio referenciado em {doc.relative_to(ROOT)}: {link}")

    # 5. Scanner anti-Unicode invisivel e padroes RCE em .md e .py
    scanned_files = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() not in {".md", ".py", ".json", ".yml", ".yaml"}:
            continue
        scanned_files += 1
        txt = path.read_text(encoding="utf-8", errors="replace")
        for idx, ch in enumerate(txt):
            if ord(ch) in INVISIBLE_CODEPOINTS:
                errors.append(
                    f"Caractere Unicode invisivel U+{ord(ch):04X} em {path.relative_to(ROOT)}@{idx}"
                )
                break
        if path != Path(__file__).resolve() and RCE_PATTERN.search(txt):
            errors.append(f"Padrao de execucao remota (irm|iex) detectado em {path.relative_to(ROOT)}")

    if errors:
        for err in errors:
            print(f"ERRO: {err}")
        print(f"FALHA: {len(errors)} erro(s) encontrado(s).")
        return 1

    print(
        f"OK: {len(skill_folders)} skills, .agents/skills.json, {checked_links} links relativos "
        f"e {scanned_files} arquivos auditados (0 erros)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
