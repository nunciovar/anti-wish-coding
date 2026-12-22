# anti-wish-coding

面向数值仿真、理论推导与科研数据分析的轻量级 AI Agent 协作规则。

## 为什么做这个

长期用 OpenCode、Codex 这类工具辅助做数值仿真和公式推导，很容易先后遇到两个问题：

1. **许愿式编程**（Wishful Coding）：代码跑通了，曲线也很平滑，但回头复盘时往往藏着隐蔽漏洞——例如用同一套样本做映射或嵌套裁切，制造出看似吻合理论的“伪独立验证”；扫参挑出来的参数，写进报告时成了“理论预测”；求解器其实存在未收敛步或负能量截断，但日志只打印不拦截；或者多版本目录拷来拷去，报告和代码逐渐漂移，甚至连部分字母的物理含义都记混了。
2. **过度防御与基建膨胀**（Defensive Bloat）：为了防出错，把软件工程里的重型规范直接搬进科研。结果平时在草稿脚本里试个想法，AI 也会顺手写一堆多余的抽象层、边界检查和单元测试，甚至为了防长任务中断，自己长出几百行的守护进程和续跑脚本。花在维护流程上的精力，反而盖过了物理问题本身。

这个仓库想找的是中间那条线：**平时近乎静音，不打扰你快速试错；只在快滑向上述误区的临界点，用最小成本把你拉住。**

## 设计思路：近乎静音的引导式协作

- **默认静默，不抢节奏**：探索阶段在 `scratch/` 里用最少代码看现象，不写工程单元测试，不擅自建后台守护脚本，也不在每轮输出里贴模式横幅。算例健康就保持安静；只有真的出现未收敛、静默截断或数值警告时，才在末尾附一行客观计数。
- **按需加载，临界介入**：常驻规则 [`AGENTS.md`](AGENTS.md) 压在 25 行以内，只守住最核心的底线；重流程拆成 5 个按需加载的 Skill，平时不占上下文，仅在修改 `src/` 主代码、产出组会或论文图表、结果好得反常，或重启封存已久的旧猜想时才触发。
- **单点引导，把节奏留给人**：查出多处隐患时，不一次性甩出长问卷，而是先拎出最致命的一条，给出一两个明确选项由研究者拍板。遇到历史符号或参数暂时模糊时，也优先补表对齐而不中断内部探索，只卡死“不可追溯的结果不得对外引用”。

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

| 工具 | 技能目录 | 说明 |
| :--- | :--- | :--- |
| **OpenCode** | `.agents/skills/` | 默认读取；若个别环境未自动识别，手动复制一份到 `.opencode/skills/` 即可 |
| **Codex** | `.agents/skills/` | 自动发现，也可以用 `/skills` 或 `$strict-claim` 显式点名 |
| **Antigravity** | `.agents/skills/` | 技能会自动注册进 `/` 菜单 |
| **Claude Code** | `.claude/skills/` | 克隆后把 `.agents/skills/` 复制过去一次即可 |
| **WorkBuddy / CodeBuddy** | `.codebuddy/skills/` | 同上，把 `.agents/skills/` 复制过去一次即可 |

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
