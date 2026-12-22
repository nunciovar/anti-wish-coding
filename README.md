# 反许愿式编程（anti-wish-coding）

面向理工科科研（数值仿真、公式推导、数据分析）的轻量级 AI Coding 协作规范。

## 为什么要做这个？
在科研中长期使用 AI Agent（OpenCode / Codex / Antigravity / WorkBuddy / Claude Code 等），往往会在两个极端之间反复摇摆：
1. **许愿式编程（Wishful Coding）**：代码跑通、曲线平滑，但暗藏循环验证、事后选参、日志装饰或推导跳步；机器“懂了”，人却讲不清物理边界。
2. **过度防御与基建膨胀（Defensive Bloat）**：把软件工程的重型测试、审批仪式甚至数百行自动守护/续跑脚本搬进探索期，科研时间全被流程吃掉。

本项目的核心策略是 **“极简常驻宪法 + 按需触发剧本”**：日常默认放开探索，只在准备下结论、对齐符号或发现理解断档时，唤醒对应的专项规则。

## 仓库结构（v0.3 · 多工具原生布局）
```text
anti-wish-coding/
├── README.md
├── AGENTS.md                        # 常驻宪法与路由表（OpenCode / Codex / Antigravity / WorkBuddy 自动读取）
├── LICENSE                          # MIT 协议
├── skills/                          # 规范源：4 个技能（已内置 YAML 头）
│   ├── explore/SKILL.md             # 1档探索：低摩擦试错、禁止基建膨胀
│   ├── strict-claim/SKILL.md        # 2档出结论：防伪独立、参数溯源、4级结论分级
│   ├── symbol-sync/SKILL.md         # 符号与版本对齐：单项目符号表、消除报告漂移
│   └── comprehension-check/SKILL.md # 人类理解权：/how 讲清代码 + /receipt 理解回执
├── commands/                        # 规范源：6 个斜杠命令模板
│   ├── strict.md / sync.md / how.md / receipt.md / explore.md / derive.md
├── .opencode/
│   ├── skills/                      # OpenCode 原生技能（由 skills/ 同步）
│   └── commands/                    # OpenCode 斜杠命令（由 commands/ 同步）
├── .agents/
│   └── skills/                      # Codex + Antigravity 原生技能（由 skills/ 同步）
├── .codebuddy/
│   ├── skills/                      # WorkBuddy / CodeBuddy 原生技能（由 skills/ 同步）
│   └── commands/                    # WorkBuddy 斜杠命令（由 commands/ 同步）
├── .claude/
│   ├── skills/                      # Claude Code 原生技能（由 skills/ 同步，额外兼容）
│   └── commands/                    # Claude Code 斜杠命令（由 commands/ 同步，额外兼容）
├── templates/
│   ├── SYMBOLS.md                   # 项目级唯一符号表模板
│   └── RESULT_SUMMARY.md            # 4级结论与数值诊断摘要模板
├── domains/
│   └── mechanics-checklist.md       # 计算力学 / 统计强度物理不变量清单
├── examples/
│   └── eval_judge_template.py       # 动态读元数据、无硬编码魔法数的只读裁判示例
└── scripts/
    └── sync_skills.py               # 维护者用：把规范源同步到各工具目录
```

## 各工具怎么加载

| 工具 | 技能自动发现 | 手动触发 |
| --- | --- | --- |
| **OpenCode** | `.opencode/skills/` | `/strict` `/sync` `/how` `/receipt` `/explore` `/derive`（`.opencode/commands/`） |
| **Codex** | `.agents/skills/` | `/skills` 或 `$strict-claim` / `$symbol-sync` / `$comprehension-check` / `$explore` |
| **Antigravity** | `.agents/skills/`（旧 `.agent/skills` 也兼容） | 技能直接进 `/` 菜单：`/strict-claim` `/symbol-sync` `/comprehension-check` `/explore` |
| **WorkBuddy / CodeBuddy** | `.codebuddy/skills/` | `/strict` `/sync` `/how` `/receipt` `/explore` `/derive`（`.codebuddy/commands/`），也可用 `/strict-claim` 等技能名 |
| **Claude Code**（额外兼容） | `.claude/skills/` | `/strict` `/sync` `/how` `/receipt` `/explore` `/derive`（`.claude/commands/`），也可用 `/strict-claim` 等技能名 |

说明：
- Codex 的仓库级自定义 `/prompts:` 已弃用、不再通过仓库共享；本仓库按官方推荐走 `.agents/skills/`，所以 Codex 里用 `/skills` 或 `$skill-name`，不提供 `/strict` 这种仓库级斜杠别名。
- Antigravity 的旧 `.agents/workflows/` 已弃用；本仓库直接用 `.agents/skills/`，技能本身会出现在 `/` 菜单，不需要额外 workflows。
- WorkBuddy / CodeBuddy 在项目根目录没有 `CODEBUDDY.md` 时会自动读取 `AGENTS.md`。
- 本仓库所有 `SKILL.md` 已内置 YAML 头（`name` + `description`），克隆后无需再补 frontmatter。

## 30 秒上手
1. **直接使用**：`git clone https://github.com/nunciovar/anti-wish-coding`，用对应工具打开仓库根目录即可；技能与斜杠命令已随仓库自带。
2. **并入现有科研项目**：把本仓库内容放到科研项目根目录（至少复制 `AGENTS.md`、`templates/`、`domains/`，以及你所用工具对应的目录：OpenCode `.opencode/`、Codex/Antigravity `.agents/`、WorkBuddy `.codebuddy/`、Claude Code `.claude/`）。不要只复制 `skills/`，否则斜杠命令目录不会跟着走。
3. 在项目根目录放一份 `SYMBOLS.md`（可从 `templates/SYMBOLS.md` 复制），边做边记，无需一次性写全。
4. **日常探索**：直接让 Agent 在 `scratch/` 里快速写极简脚本看现象，不写测试、不搞仪式。
5. **准备出结论 / 合入 `src/` / 遇到反直觉结果**：在提示词前加 `[strict]`，或输入 `/strict`（OpenCode/WorkBuddy），触发 `strict-claim` 做独立性、诊断与参数溯源核查。
6. **感觉快看不懂或版本变乱**：输入 `/how` 讲解数据流，输入 `/sync` 整理符号与版本差异；准备采用结果前用 `/receipt` 做 4 题理解回执。

## 维护说明（先说在前面）
- 这是作者科研自用的防坑工作流，所有规则均来自真实科研仓库审计与踩坑经验，**随缘更新，不承诺回复所有 Issue**。
- 强烈建议直接 Fork 改成适合你自己的版本；也欢迎不同学科的同学通过 PR 往 `domains/` 提交所在领域的校验清单（纯 Markdown 即可）。
- **规范源与镜像**：只改 `skills/` 和 `commands/`，然后运行 `python scripts/sync_skills.py` 同步 `.opencode/`、`.agents/`、`.codebuddy/`、`.claude/` 镜像；`python scripts/sync_skills.py --check` 可检查是否漂移。部署/克隆时不需要运行该脚本。

## 灵感来源与致谢（Acknowledgments）
本工作流的机制骨架受以下优秀开源项目启发，并针对科学计算场景做了领域化重构（以下项目均采用 MIT 协议）：
- [`cursor/plugins` (`pstack`)](https://github.com/cursor/plugins) — 借鉴其原型探索期倒置验证标准（`prototype.md`）与“可逆改动不阻塞人类”原则。
- [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) — 借鉴实验沙盒与不可变评估裁判分离的设计。
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills) — 借鉴反过度防御（`Simplicity First`）与手术刀式改动原则。
- [`obra/superpowers`](https://github.com/obra/superpowers) — 借鉴全局规则极简化、重流程按需触发的 `SKILL.md` 路由架构。
- [`PolyArch/humanize`](https://github.com/PolyArch/humanize) — 同行在软件工程场景下用理解测验防范 “wishful coding” 的启发。
