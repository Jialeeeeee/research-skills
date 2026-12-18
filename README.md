# Research Skills

**English** · [简体中文](README.zh-CN.md)

Agent skills and workflows for private markets and AI research. Trace a claim to its source, check what a financing announcement actually discloses, or revisit an investment thesis when new evidence arrives.

Each skill is a Markdown file. Use it on its own or combine several in a workflow. You supply the question, the cutoff date and the sources.

## Skills

| Skill | When to use it |
| --- | --- |
| [`evidence-review`](skills/evidence-review/SKILL.md) | Several articles repeat a claim. How many independent sources support it? |
| [`company-research`](skills/company-research/SKILL.md) | A company reports deployments. Who paid, and did anyone buy again? |
| [`funding-check`](skills/funding-check/SKILL.md) | Does the headline figure refer to this round, total funding or valuation? |
| [`industry-research`](skills/industry-research/SKILL.md) | Which constraint drives demand, and what does a comparable unit of output cost? |
| [`research-revisit`](skills/research-revisit/SKILL.md) | Did the underlying facts change, or did the source revise its definitions? |

Open a skill and copy its English instructions into your AI tool with labeled sources. If your agent supports `SKILL.md`, [download the skills](https://github.com/Jialeeeeee/research-skills/releases/download/v0.1.0/research-skills-v0.1.0.zip) and copy the folders you want to its skills directory.

## Workflows

| Workflow | Start with | Get back |
| --- | --- | --- |
| [Research pipeline](workflows/en/research-pipeline.md) | A question and a set of sources | A short note with source locators, the strongest objection and the next check |
| [Investment thesis review](workflows/en/investment-thesis-review.md) | A dated thesis and new evidence | A review of each premise against the original criteria |
| [Benchmark check](workflows/en/benchmark-check.md) | A performance claim and test conditions | A comparability assessment, the arithmetic and a minimal rerun plan |

## Build a prompt locally

[Download the repository](https://github.com/Jialeeeeee/research-skills/archive/refs/tags/v0.1.0.zip) or clone it. The optional CLI uses Python 3.9+ and the standard library.

```sh
git clone https://github.com/Jialeeeeee/research-skills.git
cd research-skills
python tools/prompt.py list
python tools/prompt.py funding-check --lang en
python tools/prompt.py research-pipeline --lang en
```

Run one command per task. The CLI prints the instructions and includes the skills referenced by a workflow. Use `--lang zh-CN` for Chinese. It runs offline and makes no model calls. Paste the result into your chosen agent with your sources.

## Contribute

**Share a skill you use or [open a pull request](https://github.com/Jialeeeeee/research-skills/compare).** For a new skill, add `skills/<name>/SKILL.md` with English and Chinese instructions. Remove private material and run `python tools/prompt.py check` to validate names, bilingual sections and links.

---

[Jiale Wang](https://github.com/Jialeeeeee) · [Email](mailto:morgan.wangjiale@gmail.com) · [Cite](CITATION.cff) · [License](LICENSE)

Skills, workflows and documentation are licensed under CC BY 4.0. Code is licensed under MIT.
