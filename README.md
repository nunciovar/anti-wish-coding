# anti-wish-coding

面向数值仿真、理论推导与科研数据分析的轻量级 AI Agent 协作规则。

## 为什么做这个

用 OpenCode、Codex 这类工具辅助科研久了，很容易滑向两个极端：

1. **许愿式编程**（Wishful Coding）：代码跑通、曲线平滑，但暗藏同源样本裁切、事后选参伪装理论、未收敛只打印不拦截，或版本漂移导致符号失传。
2. **过度防御**（Defensive Bloat）：把重型软件工程规范搬进科研，写个草稿脚本也要套抽象层和单元测试，甚至长出几百行后台守护脚本，流程维护比物理问题还耗精力。

这个仓库想找的是中间线：**平时近乎静音，不打扰快速试错；只在快踩坑的临界点，用最小成本把你拉住。**

## 设计思路：近乎静音的引导式协作

- **默认静默**：`scratch/` 探索期不写工程测试、不建守护脚本；算例正常不打扰，仅在未收敛或静默截断时附一行计数。
- **按需介入**：[`AGENTS.md`](AGENTS.md) 保持极简，重流程拆为 5 个按需 Skill，仅在改 `src/`、出正式结论或结果反常时触发。
- **单点引导**：多处隐患只拎最致命的一条给一两个选项拍板；符号模糊先补表不停工，只拦“不可追溯的对外引用”。

## 5 个 Skill

规则统一放在 `.agents/skills/` 下，不维护重复镜像。每个技能目录采用双文件分工：**`SKILL.md` 给 AI 执行（精简唯一真源），`README.md` 给人类阅读（说明与示例，不占 AI 上下文）**。点击下方技能名可直接查看说明与示例：

| Skill | 触发场景 | 主要负责什么 |
| :--- | :--- | :--- |
| [`explore`](.agents/skills/explore/) | 日常探索（默认） | 1 档低摩擦试错：用最少代码出图看趋势，禁止过度封装与后台守护脚本 |
| [`strict-claim`](.agents/skills/strict-claim/) | 改 `src/` / 出正式结论 | 2 档验收：核查参数来源标签、样本独立性、数值诊断与动态裁判，输出四级结论及不可声称边界 |
| [`interrogate`](.agents/skills/interrogate/) | 投稿前 / 压力测试（显式点名） | 实证二号审稿人：在 `scratch/` 跑极端边界、换种子与毒丸扰动，只优先汇报复现出反例的致命漏洞 |
| [`symbol-sync`](.agents/skills/symbol-sync/) | 符号冲突 / 归档与复工 | 维护唯一 `SYMBOLS.md`、陈旧报告三档分流与旧猜想复活门禁，兼任 30 秒只读进度回顾 |
| [`comprehension-check`](.agents/skills/comprehension-check/) | 看不懂代码 / 自主推导 / 溯源 | 梳理物理数据流、结论前四题理解回执、苏格拉底引导推导，以及追问历史设计时的证据与推测分离 |

## 典型使用节奏

不需要背复杂口令，按平时做研究的自然节奏用就行：

- **日常试错**：直接让 Agent 在 `scratch/` 写极简脚本算结果、画图看趋势，无需任何前置声明。
- **整理与复工**：版本目录变多、符号记混，或者隔了一两周重新回到课题仓库时，调用 `symbol-sync` 维护项目符号表（可从 [`templates/SYMBOLS.md`](templates/SYMBOLS.md) 起步，边做边记即可）、分流陈旧报告，或做一次 30 秒只读进度回顾。
- **结论把关**：准备合入 `src/`、画组会或论文图，或者结果好得不太真实时，加上 `[strict]` 或调用 `strict-claim`，核查参数来源、样本独立性与数值诊断，并明确写出“当前不能声称什么”；投稿或确认重大结论前，可显式点名 `interrogate` 跑一轮对抗压测。
- **守住理解**：如果觉得 AI 推进太快、某段求解逻辑自己讲不清楚，用 `comprehension-check` 剥离代码噪音讲清物理数据流、做结论前四题回执，或在自己推公式时让它只给引理不代劳。

## 配置与工具支持

将本仓库的 [`AGENTS.md`](AGENTS.md) 和 `.agents/skills/` 复制到你的科研项目根目录即可启用（需要模板或力学校验清单时，顺手把 `templates/` 和 `domains/` 一并拷过去）。各客户端的技能读取路径如下：

| 工具 | 技能目录 | 显式调用方式 | 说明 |
| :--- | :--- | :--- | :--- |
| **OpenCode** | `.agents/skills/` | `/skill-name` 或自然语言 | 默认读取；若个别环境未自动识别，手动复制一份到 `.opencode/skills/` 即可 |
| **Codex** | `.agents/skills/` | `$skill-name`（输入 `$` 看列表）或自然语言 | 自动发现；Codex 使用 `$` 前缀调用技能，而非 `/` 斜杠 |
| **Antigravity** | `.agents/skills/` | `/` 菜单选择或自然语言 | 技能会自动注册进 `/` 菜单 |
| **Claude Code** | `.claude/skills/` | `/skill-name` 或自然语言 | 克隆后把 `.agents/skills/` 复制过去一次即可 |
| **WorkBuddy / CodeBuddy** | `.codebuddy/skills/` | 按客户端菜单或自然语言 | 同上，把 `.agents/skills/` 复制过去一次即可 |

> 不同客户端的快捷键前缀略有差异，但底层技能规范一致；**直接用自然语言点名 Skill 名称**（例如“用 `strict-claim` 验收一下”）在各工具中均通用。

## 目录结构（v0.5 · 18 个文件）

~~~text
anti-wish-coding/
├── README.md
├── AGENTS.md                        # 常驻底线与技能路由
├── LICENSE
├── .gitignore
├── .agents/skills/                  # 唯一技能源（每项含 AI 规则 SKILL.md + 人类说明 README.md）
│   ├── explore/                     # SKILL.md + README.md
│   ├── strict-claim/                # SKILL.md + README.md
│   ├── interrogate/                 # SKILL.md + README.md
│   ├── symbol-sync/                 # SKILL.md + README.md
│   └── comprehension-check/         # SKILL.md + README.md
├── templates/
│   ├── SYMBOLS.md                   # 项目统一符号表模板
│   └── RESULT_SUMMARY.md            # 分级结论与数值诊断摘要模板
├── domains/
│   └── mechanics-checklist.md       # 计算力学与统计强度校验清单
└── examples/
    └── eval_judge_template.py       # 动态读取元数据的只读裁判示例
~~~

参考文件：[`templates/SYMBOLS.md`](templates/SYMBOLS.md) | [`templates/RESULT_SUMMARY.md`](templates/RESULT_SUMMARY.md) | [`domains/mechanics-checklist.md`](domains/mechanics-checklist.md) | [`examples/eval_judge_template.py`](examples/eval_judge_template.py)

## 维护与扩展

- 这套规则最初是从我自己的计算力学与统计强度研究仓库里审计、提炼出来的，几乎每条约束背后都对应一次真实踩过的坑。平时科研任务较重，**按需随缘更新，不保证逐条回复 Issue**。
- 建议直接 Fork 并按自己的课题习惯增删；如果你做的是其他理工科方向，欢迎通过 PR 往 `domains/` 里补充一份纯 Markdown 的领域校验清单。

## 参考与致谢

本项目的结构设计与部分交互机制受以下 MIT 协议开源项目启发：
- [`cursor/plugins` (`pstack`)](https://github.com/cursor/plugins) — 探索期“观察本身就是测试”的思路，以及 `/interrogate`、`/why`、`/recall` 的交互设计。
- [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) — 实验代码与只读评估裁判彻底分离的范式。
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills) — 克制改动与反过度防御的编写原则。
- [`obra/superpowers`](https://github.com/obra/superpowers) — 极简全局约束与按需加载 `SKILL.md` 的分层路由架构。
- [`PolyArch/humanize`](https://github.com/PolyArch/humanize) — 通过反向理解核查防范许愿式编程的思路。
