"""List, check or print research prompts locally. 列出、校验或输出研究提示词。"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
FLOWS = ROOT / "workflows"
LANGS = {"en": "English", "zh-CN": "中文"}
SKILL_LINK = re.compile(r"\[`([a-z0-9-]+)`\]\(\.\./\.\./skills/\1/SKILL\.md\)")
GUIDE = {
    "en": "Use the methods below only where the workflow calls for them. "
          "Return one result in the workflow's output format.",
    "zh-CN": "仅在工作流指定的步骤中采用下列方法。按工作流的输出要求给出一份结果。",
}


def catalog():
    skills = sorted(p.name for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith("."))
    flows = sorted({p.stem for lang in LANGS for p in (FLOWS / lang).glob("*.md")})
    if not skills or not flows:
        raise ValueError("Missing skills or workflows / 缺少 Skill 或工作流")
    used = {"list", "check"}
    for name in skills + flows:
        if name in used or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError(f"Invalid or duplicate name / 名称无效或重复 — {name}")
        used.add(name)
    return skills, flows


def read(path):
    if not path.resolve().is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"Missing or external file / 文件缺失或位于仓库外 — {path.name}")
    return path.read_text(encoding="utf-8").strip()


def skill(name, lang):
    text = read(SKILLS / name / "SKILL.md")
    header, separator, body = text.partition("\n---\n")
    if (not separator or not header.startswith("---\n")
            or f"name: {name}" not in header.splitlines()
            or not re.search(r"^description: \S.+", header, re.M)):
        raise ValueError(f"{name} — check name / description")
    body = body.partition("\n---\n")[0]
    sections = re.split(r"^## (English|中文)$", body, flags=re.M)
    if len(sections) != 5 or sections[1::2] != list(LANGS.values()):
        raise ValueError(f"{name} — expected English and 中文 sections")
    selected = dict(zip(sections[1::2], sections[2::2]))[LANGS[lang]].strip()
    headings = ("Input", "Method", "Output") if lang == "en" else ("输入", "步骤", "输出")
    check_sections(selected, "###", headings, name)
    return f"## {name}\n\n{selected}"


def check_sections(body, level, headings, name):
    parts = re.split(rf"^{level} (.+)$", body, flags=re.M)
    if parts[1::2] != list(headings) or any(not item.strip() for item in parts[2::2]):
        raise ValueError(f"{name} — expected nonempty sections {' / '.join(headings)}")


def workflow(name, lang):
    text = read(FLOWS / lang / f"{name}.md")
    title, nav, body = text.split("\n\n", 2)
    other = "en" if lang == "zh-CN" else "zh-CN"
    if not title.startswith("# ") or f"(../{other}/{name}.md)" not in nav:
        raise ValueError(f"{name} — missing title or language link / 缺少标题或语言链接")
    headings = ("Input", "Steps", "Output") if lang == "en" else ("输入", "步骤", "输出")
    check_sections(body, "##", headings, name)
    links = SKILL_LINK.findall(body)
    if not links or body.count("skills/") != len(links):
        raise ValueError(f"{name} — check Skill links / 请检查 Skill 链接")
    return title + "\n\n" + SKILL_LINK.sub(r"`\1`", body), list(dict.fromkeys(links))


def check(skills, flows):
    for name in skills:
        for lang in LANGS:
            skill(name, lang)
    for name in flows:
        refs = [workflow(name, lang)[1] for lang in LANGS]
        if refs[0] != refs[1] or set(refs[0]).difference(skills):
            raise ValueError(f"{name} — inconsistent Skill links / 双语 Skill 引用不一致")
    files = [ROOT / "README.md", ROOT / "README.zh-CN.md",
             *SKILLS.glob("*/SKILL.md"), *FLOWS.glob("*/*.md")]
    for path in files:
        for link in re.findall(r"\]\(([^)]+)\)", read(path)):
            target = link.split("#", 1)[0]
            if target and not target.startswith(("https://", "mailto:")):
                dest = (path.parent / target).resolve()
                if not dest.is_relative_to(ROOT) or not dest.exists():
                    raise ValueError(f"{path.name} — broken link / 链接失效 — {target}")
    print(f"OK · {len(skills)} skills · {len(flows)} workflows · English + 中文")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="list | check | skill or workflow name / Skill 或工作流名")
    parser.add_argument("--lang", choices=LANGS, default="en", help="Output language / 输出语言")
    args = parser.parse_args()
    skills, flows = catalog()
    if args.name == "list":
        for label, names in [("Skill", skills), ("Workflow / 工作流", flows)]:
            print(label, *names, sep="\n  ")
    elif args.name == "check":
        check(skills, flows)
    elif args.name in skills:
        print(skill(args.name, args.lang))
    elif args.name in flows:
        prompt, refs = workflow(args.name, args.lang)
        print(prompt, "---", GUIDE[args.lang], *(skill(r, args.lang) for r in refs), sep="\n\n")
    else:
        parser.error("Unknown name. Run 'list' to see options. 请用 list 查看可选名称。")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if not stream.isatty():
            stream.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"Error / 错误 — {error}")
