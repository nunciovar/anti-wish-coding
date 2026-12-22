# 反许愿式编程（anti-wish-coding）

面向理工科科研（数值仿真、公式推导、数据分析）的轻量级 AI Coding 协作规范。

## 为什么要做这个？
在科研中长期使用 AI Agent（OpenCode / Codex / Antigravity / WorkBuddy / Claude Code 等），往往会在两个极端之间反复摇摆：
1. **许愿式编程（Wishful Coding）**：代码跑通、曲线平滑，但暗藏循环验证、事后选参、日志装饰或推导跳步；机器“懂了”，人却讲不清物理边界。
2. **过度防御与基建膨胀（Defensive Bloat）**：把软件工程的重型测试、审批仪式甚至数百行自动守护/续跑脚本搬进探索期，科研时间全被流程吃掉。

本项目的核心策略是 **“极简常驻宪法 + 按需触发剧本”**：日常默认放开探索，只在准备下结论、对齐符号或发现理解断档时，唤醒对应的专项规则。

## 仓库结构（v0.5 · 13 个文件）

```text
anti-wish-coding/
├── README.md
├── AGENTS.md
├── LICENSE
├── .gitignore
├── .agents/
│   └── skills/
│       ├── explore/SKILL.md
│       ├── strict-claim/SKILL.md
│       ├── interrogate/SKILL.md
│       ├── symbol-sync/SKILL.md
│       └── comprehension-check/SKILL.md
├── templates/
│   ├── SYMBOLS.md
│   └── RESULT_SUMMARY.md
├── domains/
│   └── mechanics-checklist.md
└── examples/
    └── eval_judge_template.py
```

> 技能唯一正本在 `.agents/skills/<id>/SKILL.md`，不再维护第二份常驻镜像。
>
> 常驻规则见 [`AGENTS.md`](AGENTS.md)；模板与清单：[`templates/SYMBOLS.md`](templates/SYMBOLS.md)、[`templates/RESULT_SUMMARY.md`](templates/RESULT_SUMMARY.md)、[`domains/mechanics-checklist.md`](domains/mechanics-checklist.md)、[`examples/eval_judge_template.py`](examples/eval_judge_template.py)。

## 核心设计：近乎静音的引导式反许愿编程

- **90% 日常探索保持静音无感**：不贴多余标签、不写工程单元测试、不擅自建守护脚本；仅在出现未收敛或静默截断时，附一行真实计数。
- **仅在临界节点轻声介入**：改核心模块、出论文/汇报图、结果好得反常，或重启旧猜想时，才加载对应技能。
- **引导式交互，而非长问卷**：发现问题先拎最致命的 1 条，最多给 A/B 两个选项，由人类拍板。

## 5 个 Skill 速览

| Skill | 负责什么 | 触发时机 |
| --- | --- | --- |
| [`explore`](.agents/skills/explore/SKILL.md) | 1 档探索：极简脚本快速试错，不搞过度封装 | 默认日常探索、扫参、看趋势 |
| [`strict-claim`](.agents/skills/strict-claim/SKILL.md) | 2 档结论验收：参数溯源、防伪独立、数值诊断、4 级结论 | 改核心模块、出论文/汇报图、结果反直觉 |
| [`interrogate`](.agents/skills/interrogate/SKILL.md) | 实证二号审稿人：主动构造并运行对抗测试，只报跑崩结论的实证反例 | 投稿/重大结论前，或要求压力测试、推翻结论 |
| [`symbol-sync`](.agents/skills/symbol-sync/SKILL.md) | 符号/版本对齐与归档门禁；兼任 30 秒断线重连（Recall 模式） | 符号/版本混乱、隔日回项目、重启旧猜想 |
| [`comprehension-check`](.agents/skills/comprehension-check/SKILL.md) | 讲清物理数据流、理解回执、苏格拉底推导；内置证据/猜测分离（Why 原则） | 看不懂代码、采信结果前、追问历史设计由来 |

## 工具支持

| 工具 | 读取位置 | 使用方式 |
| --- | --- | --- |
| **OpenCode** | `.agents/skills/` | 直接读取；若某台机器上的 OpenCode 未自动识别 `.agents/skills/`，把 `.agents/skills/` 手动复制到 `.opencode/skills/` 即可 |
| **Codex** | `.agents/skills/` | 直接读取；用 `/skills` 或 `$strict-claim` 等点名技能 |
| **Antigravity** | `.agents/skills/` | 直接读取；技能名会进入 `/` 菜单（如 `/strict-claim`） |

- **Claude Code**：读取 `.claude/skills/`；克隆后自行复制一次——把 `.agents/skills/` 复制到 `.claude/skills/` 即可。
- **WorkBuddy / CodeBuddy**：读取 `.codebuddy/skills/`；克隆后自行复制一次——把 `.agents/skills/` 复制到 `.codebuddy/skills/` 即可。

## 30 秒上手
1. `git clone https://github.com/nunciovar/anti-wish-coding`，用 OpenCode / Codex / Antigravity 打开仓库根目录即可；技能会自动发现。
2. 并入已有科研项目时，复制 [`AGENTS.md`](AGENTS.md) 和 `.agents/skills/`（按需带上 `templates/`、`domains/`）到该项目根目录即可。
3. 如果用 Claude Code 或 WorkBuddy / CodeBuddy，按上表把 `.agents/skills/` 复制到对应目录一次。
4. 在科研项目根目录放一份 `SYMBOLS.md`（可从 [`templates/SYMBOLS.md`](templates/SYMBOLS.md) 复制），边做边记，无需一次性写全。
5. 日常探索直接让 Agent 在 `scratch/` 里写极简脚本看现象；准备出结论、合入 `src/` 或遇到反直觉结果时，在提示词前加 `[strict]`，或自然语言点名 `strict-claim` 技能。
6. 需要对齐符号/版本、隔日回项目或补齐理解时，自然语言点名 `symbol-sync` / `comprehension-check` 技能即可；投稿或重大结论前，点名 `interrogate` 做对抗证伪。

## 维护说明（先说在前面）
- 这是作者科研自用的防坑工作流，所有规则均来自真实科研仓库审计与踩坑经验，**随缘更新，不承诺回复所有 Issue**。
- 强烈建议直接 Fork 改成适合你自己的版本；也欢迎不同学科的同学通过 PR 往 `domains/` 提交所在领域的校验清单（纯 Markdown 即可）。
- 技能唯一正本在 `.agents/skills/`；修改后无需同步脚本，也不要再复制第二份常驻镜像。

## 灵感来源与致谢（Acknowledgments）
本工作流的机制骨架受以下优秀开源项目启发，并针对科学计算场景做了领域化重构（以下项目均采用 MIT 协议）：
- [`cursor/plugins` (`pstack`)](https://github.com/cursor/plugins) — 借鉴其原型探索期倒置验证标准（`prototype.md`）、“可逆改动不阻塞人类”原则，以及 `/interrogate`、`/why`、`/recall` 的机制设计。
- [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) — 借鉴实验沙盒与不可变评估裁判分离的设计。
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills) — 借鉴反过度防御（`Simplicity First`）与手术刀式改动原则。
- [`obra/superpowers`](https://github.com/obra/superpowers) — 借鉴全局规则极简化、重流程按需触发的 `SKILL.md` 路由架构。
- [`PolyArch/humanize`](https://github.com/PolyArch/humanize) — 同行在软件工程场景下用理解测验防范 “wishful coding” 的启发。
