# Research Skills

[English](README.md) · **简体中文**

一组用于一级市场和 AI 产业研究的 Agent Skills 和工作流。用它们追溯一条消息的原始出处，核对融资公告到底披露了什么，或在新证据出现后复核投资判断。

每个 Skill 都是一个 Markdown 文件，可以单独用，也可以组合成工作流。准备好研究问题、资料截止日和来源，就能开始。

## Skills

| Skill | 什么时候用 |
| --- | --- |
| [`evidence-review`](skills/evidence-review/SKILL.md) | 多篇报道都提到同一件事，究竟有几个独立信源？ |
| [`company-research`](skills/company-research/SKILL.md) | 公司披露了部署数量，谁付了钱？有没有复购？ |
| [`funding-check`](skills/funding-check/SKILL.md) | 标题里的数字是本轮融资、累计融资，还是估值？ |
| [`industry-research`](skills/industry-research/SKILL.md) | 什么瓶颈促成了采购？按同一质量标准，每单位产出成本是多少？ |
| [`research-revisit`](skills/research-revisit/SKILL.md) | 事实发生了变化，还是原始材料修订了统计口径？ |

打开 Skill，复制中文部分，把它和标好来源编号的材料一起交给 AI。使用支持 `SKILL.md` 的工具时，可[下载五个 Skill](https://github.com/Jialeeeeee/research-skills/releases/download/v0.1.0/research-skills-v0.1.0.zip)，解压后将所需的文件夹复制到工具的技能目录。

## 工作流

| 工作流 | 需要提供 | 得到什么 |
| --- | --- | --- |
| [从材料到研究笔记](workflows/zh-CN/research-pipeline.md) | 一个问题和一组材料 | 一份短笔记，附原文定位、最强质疑和下一步核查动作 |
| [投资假设复核](workflows/zh-CN/investment-thesis-review.md) | 带日期的原判断和新证据 | 逐条对照当时检验条件的复核附记 |
| [基准测试核查](workflows/zh-CN/benchmark-check.md) | 一项性能主张和测试条件 | 可比性判断、复算过程和最小复测方案 |

## 在本地拼好提示词

可以[下载完整仓库](https://github.com/Jialeeeeee/research-skills/archive/refs/tags/v0.1.0.zip)并解压，或用 Git 克隆。命令行工具按需使用，只依赖 Python 3.9 或更高版本的标准库。

```sh
git clone https://github.com/Jialeeeeee/research-skills.git
cd research-skills
python tools/prompt.py list
python tools/prompt.py funding-check --lang zh-CN
python tools/prompt.py research-pipeline --lang zh-CN
```

每次选一个任务运行。脚本会打印指令，选择工作流时会一并附上引用的 Skill。改用 `--lang en` 可输出英文。脚本离线运行，不调用模型。把输出和材料一起交给你选用的 AI 即可。

## 参与贡献

**欢迎分享你在用的 Skill，也欢迎直接[提 PR](https://github.com/Jialeeeeee/research-skills/compare)。** 新增 Skill 时，在 `skills/<name>/SKILL.md` 写上中英文指令。提交前请移除私人材料，并运行 `python tools/prompt.py check` 检查名称、双语章节和链接。

---

[Jiale Wang](https://github.com/Jialeeeeee) · [邮箱](mailto:morgan.wangjiale@gmail.com) · [引用](CITATION.cff) · [许可](LICENSE)

Skill、工作流和文档采用 CC BY 4.0，脚本采用 MIT 许可。
