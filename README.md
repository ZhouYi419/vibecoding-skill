# Vibecoding 开发工作流

## Skill 列表

| Skill | 适用场景 | 交付物 |
| --- | --- | --- |
| `$maintain-prd` | 从构想梳理需求，或同步已确认的业务与交互变更 | 主 PRD、功能 ID 和验收标准 |
| `$design-architecture` | 首次技术选型、重要架构变化或架构审查 | 架构文档与关键决策 |
| `$plan-vertical-slices` | 拆分或执行功能任务，安装软件或拉取项目 | 任务卡与可用功能，或可启动的环境与用法 |
| `$design-product-ui` | 新页面、视觉优化、原型或 UI 验收 | 可交互原型、UI 规则和实际验收结果 |
| [`$explain-feature-source`](.agents/skills/explain-feature-source/SKILL.md) | 开发后理解刚完成的功能或带读现有源码 | 按项目接续的阅读进度、可切换的跟读图和关键源码讲解 |

UI Skill 以米哈游产品页为质量标杆，按项目定位选择风格，包含主视觉选图和裁切、字体与数字排版、动效反馈和窄屏验收规则。

功能完成后，可以对 Codex 说「帮我解释下我们刚刚做的东西」。源码导读先列出当前项目的链路进度，再从触发条件讲到结果。点选图中的设计问题，结合关键源码理解实现和取舍。普通读写用白话串联。页面交互、后台任务、命令行工具和配置规则都可以这样读。下次说「继续下一块」即可按当前项目的可用记录接着读。

## 从 GitHub 获取

本仓库公开，可通过 GitHub 的 HTTPS 地址克隆。

```sh
git clone https://github.com/ZhouYi419/vibecoding-skill.git
```

克隆后在 Codex 打开 `vibecoding-skill` 根目录，即可使用仓库级 Skill 和 `AGENTS.md`。

## 换电脑或环境后恢复

1. 按上面的命令克隆，或从 GitHub 下载并解压仓库 ZIP。目录里应有 `AGENTS.md` 和 `.agents/skills/`。
2. **只在一个项目使用**时，将整个 `.agents/skills/` 放入该项目根目录。新项目可以复制 `AGENTS.md` 到根目录，并填写项目约定。已有项目按需合并规则到原有 `AGENTS.md`。
3. **供本机所有项目使用**时，将 `.agents/skills/` 下的 Skill 目录复制到用户目录下的 `.agents/skills/`。Windows 示例是 `%USERPROFILE%\.agents\skills\`，macOS 与 Linux 使用 `~/.agents/skills/`。若同名 Skill 已经可用，更新对应的现有副本即可。
4. 在 Codex 打开目标项目，通过 `$` 或 `/skills` 核对上述 Skill 名称。用「按 `AGENTS.md`，把我的产品想法整理成首版 PRD」开始，或者在已有项目中指定要执行的任务卡。小改动按范围使用相关 Skill。

各 Skill 都以各自目录中的 `SKILL.md` 为入口。可保留目录结构直接复用，或按需查看和编辑单个文件。项目自己的 PRD、架构文档和任务卡由各自的仓库管理。

项目自己的 `AGENTS.md`、本机研发文档和 IDE 个人配置按实际路径加入项目的 `.gitignore`。更新共用模板后，对照各项目已有的 `AGENTS.md` 合并适用的变化，保留项目自己的运行和验收约定。

[Codex Skill 目录说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
