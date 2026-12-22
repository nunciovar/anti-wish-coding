# 反许愿式编程（anti-wish-coding）

面向理工科科研（数值仿真、公式推导、数据分析）的轻量级 AI Coding 协作规范。

## 为什么要做这个？
在科研中用 AI Agent（Codex / OpenCode / Claude Code 等）写代码，很容易滑向两个极端：
1. **许愿式编程**：代码跑通了、曲线很平滑，但推导跳了步、物理假设暗藏偏差，机器看懂了，人却没学到。
2. **过度防御**：把软件工程的重型测试和审批流程直接套在探索期，80% 的时间花在伺候测试框架上。

本项目只做一件事：用一份不到 45 行的 `AGENTS.md`，把科研拆成**“放开试错的探索态”**与**“物理裁判把关的固化态”**两档。

## 仓库结构
```text
anti-wish-coding/
├── README.md
├── AGENTS.md                        # 核心两档规则（复制到你的科研项目根目录）
├── LICENSE                          # MIT 协议
├── domains/
│   └── mechanics-checklist.md       # 计算力学 / 统计强度物理不变量清单
└── examples/
    └── eval_judge_template.py       # 只读物理裁判脚本示例（Agent 禁止修改）
```

## 30 秒上手
1. 将本仓库的 `AGENTS.md` 复制到你的科研项目根目录。
2. 参考 `domains/` 挑选或改写你所在学科的物理不变量清单。
3. 平时直接和 Agent 在 `scratch/` 中快速探索；准备出论文数据、合入 `src/` 核心求解器或出现反常结果时，在提示词前加上 `[strict]` 启动固化验收。

## 维护说明（先说在前面）
- 这是作者科研自用的防坑工作流，**随缘更新，不承诺回复所有 Issue**。
- 强烈建议直接 Fork 改成适合你自己的版本；也欢迎不同学科的同学通过 PR 往 `domains/` 提交所在领域的校验清单（纯 Markdown 即可）。

## 灵感来源与致谢（Acknowledgments）
本工作流的机制骨架受以下优秀开源项目启发，并针对科学计算场景做了领域化重构（以下项目均采用 MIT 协议）：
- [`cursor/plugins` (`pstack`)](https://github.com/cursor/plugins) — 借鉴其原型探索期倒置验证标准（`prototype.md`）与“可逆改动不阻塞人类”原则。
- [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) — 借鉴实验沙盒与不可变评估裁判分离的设计。
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills) — 借鉴反过度防御（`Simplicity First`）与手术刀式改动原则。
- [`obra/superpowers`](https://github.com/obra/superpowers) — 借鉴全局规则极简化、重流程按需触发的架构思路。
- [`PolyArch/humanize`](https://github.com/PolyArch/humanize) — 同行在软件工程场景下用理解测验防范 “wishful coding” 的启发。
