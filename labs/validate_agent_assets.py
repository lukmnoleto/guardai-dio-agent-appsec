"""Valida skills, base de conhecimento, registros no AGENTS.md/README.md e links relativos."""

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


def main() -> int:
    errors: list[str] = []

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

    for required in ("agent/knowledge/security-basics.md", "COMO_USAR.md"):
        req_path = ROOT / required
        if not req_path.is_file() or req_path.stat().st_size == 0:
            errors.append(f"Arquivo obrigatorio ausente ou vazio: {required}")

    docs_to_check = [
        readme_md,
        ROOT / "COMO_USAR.md",
        agents_md,
        ROOT / "labs" / "README.md",
        ROOT / "docs" / "evidencias" / "README.md",
        *sorted((ROOT / "skills").glob("*/README.md")),
    ]

    checked_links = 0
    for doc in docs_to_check:
        if not doc.is_file():
            errors.append(f"Documento ausente para validacao: {doc.relative_to(ROOT)}")
            continue
        text = doc.read_text(encoding="utf-8", errors="replace")
        for match in re.finditer(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]+)?\)", text):
            link = match.group(1).strip()
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            checked_links += 1
            clean_link = link[2:] if link.startswith("./") else link
            target = (ROOT / clean_link).resolve()
            if not target.exists():
                errors.append(f"Link quebrado em {doc.relative_to(ROOT)}: {link}")
            elif target.is_file() and target.stat().st_size == 0:
                errors.append(f"Arquivo vazio referenciado em {doc.relative_to(ROOT)}: {link}")

    if errors:
        for err in errors:
            print(f"ERRO: {err}")
        print(f"FALHA: {len(errors)} erro(s) encontrado(s).")
        return 1

    print(f"OK: {len(skill_folders)} skills e {checked_links} links relativos validados, 0 erros.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
