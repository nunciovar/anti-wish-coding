# 反许愿式编程（anti-wish-coding）

面向理工科科研（数值仿真、公式推导、数据分析）的轻量级 AI Coding 协作规范。

## 为什么要做这个？
在科研中长期使用 AI Agent（Codex / OpenCode / Claude Code 等），往往会在两个极端之间反复摇摆：
1. **许愿式编程（Wishful Coding）**：代码跑通、曲线平滑，但暗藏循环验证、事后选参、日志装饰或推导跳步；机器“懂了”，人却讲不清物理边界。
2. **过度防御与基建膨胀（Defensive Bloat）**：把软件工程的重型测试、审批仪式甚至数百行自动守护/续跑脚本搬进探索期，科研时间全被流程吃掉。

本项目的核心策略是 **“极简常驻宪法 + 按需触发剧本”**：日常默认放开探索，只在准备下结论、对齐符号或发现理解断档时，唤醒对应的专项规则。

## 仓库结构（v0.2）
```text
anti-wish-coding/
├── README.md
├── AGENTS.md                        # 常驻宪法与路由表（~60 行，复制到你的科研项目根目录）
├── LICENSE                          # MIT 协议
├── skills/                          # 按需加载的专项剧本（平时不占用上下文）
│   ├── explore/SKILL.md             # 1档探索：低摩擦试错、禁止基建膨胀
│   ├── strict-claim/SKILL.md        # 2档出结论：防伪独立、参数溯源、4级结论分级
│   ├── symbol-sync/SKILL.md         # 符号与版本对齐：单项目符号表、消除报告漂移
│   └── comprehension-check/SKILL.md # 人类理解权：/how 讲清代码 + /receipt 理解回执
├── templates/
│   ├── SYMBOLS.md                   # 项目级唯一符号表模板
│   └── RESULT_SUMMARY.md            # 4级结论与数值诊断摘要模板
├── domains/
│   └── mechanics-checklist.md       # 计算力学 / 统计强度物理不变量清单
└── examples/
    └── eval_judge_template.py       # 动态读元数据、无硬编码魔法数的只读裁判示例
```

## 30 秒上手
1. 将 `AGENTS.md`（以及你需要的 `skills/` 文件夹）复制到你的科研项目根目录。
2. 在项目根目录放一份 `SYMBOLS.md`（可从 `templates/SYMBOLS.md` 复制），边做边记，无需一次性写全。
3. **日常探索**：直接让 Agent 在 `scratch/` 里快速写极简脚本看现象，不写测试、不搞仪式。
4. **准备出结论 / 合入 `src/` / 遇到反直觉结果**：在提示词前加 `[strict]`，触发 `skills/strict-claim/SKILL.md` 做独立性、诊断与参数溯源核查。
5. **感觉快看不懂或版本变乱**：输入 `/how` 讲解数据流，输入 `/sync` 整理符号与版本差异。

## 维护说明（先说在前面）
- 这是作者科研自用的防坑工作流，所有规则均来自真实科研仓库审计与踩坑经验，**随缘更新，不承诺回复所有 Issue**。
- 强烈建议直接 Fork 改成适合你自己的版本；也欢迎不同学科的同学通过 PR 往 `domains/` 提交所在领域的校验清单（纯 Markdown 即可）。

## 灵感来源与致谢（Acknowledgments）
本工作流的机制骨架受以下优秀开源项目启发，并针对科学计算场景做了领域化重构（以下项目均采用 MIT 协议）：
- [`cursor/plugins` (`pstack`)](https://github.com/cursor/plugins) — 借鉴其原型探索期倒置验证标准（`prototype.md`）与“可逆改动不阻塞人类”原则。
- [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) — 借鉴实验沙盒与不可变评估裁判分离的设计。
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills) — 借鉴反过度防御（`Simplicity First`）与手术刀式改动原则。
- [`obra/superpowers`](https://github.com/obra/superpowers) — 借鉴全局规则极简化、重流程按需触发的 `SKILL.md` 路由架构。
- [`PolyArch/humanize`](https://github.com/PolyArch/humanize) — 同行在软件工程场景下用理解测验防范 “wishful coding” 的启发。
