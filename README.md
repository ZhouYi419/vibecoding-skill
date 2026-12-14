# VibeCoding 开发工作流

五个 Codex Skill 共用项目里的需求、架构和任务记录。新项目从需求开始，已有项目可以直接指定任务、修复问题或接着读代码。

## 从一次任务开始

在 Codex [持续模式](https://learn.chatgpt.com/docs/long-running-work?surface=app)中，给出要完成的范围、验收入口和操作限制即可。普通会话也可以单独使用每个 Skill。

> 用 $plan-vertical-slices 把 T01 到 T03 做到可验收。从平时用的桌面入口验证。只暂存，不提交。T04 以后再做。

如果 T01 需要你确认原型，Codex 会先给出可操作的预览。T02 独立就继续做，T03 若依赖 T01 的写入就等确认。你在中途问一句“这里怎么保存的”，回答后继续原任务。说“先停下，只讲这段”，就暂停开发。

> 接着上次那批做。导入超时的任务先查回执，核对目标库里的实际记录。

接手时核对当前代码、运行版本、在途任务与上次验收条件。已有卡片只记录有用的变化、待确认项和下一步。无需另起一份进度表。详见[持续推进与接手](.agents/skills/plan-vertical-slices/references/continuation.md)。

## 按任务选择 Skill

| 入口 | 用法 |
| --- | --- |
| [`$maintain-prd`](.agents/skills/maintain-prd/SKILL.md) | 整理产品构想，确定当前功能的规则、边界和验收条件。后续功能按需细化 |
| [`$design-architecture`](.agents/skills/design-architecture/SKILL.md) | 选择技术方案，用实际代码、数据和运行条件核对关键假设 |
| [`$plan-vertical-slices`](.agents/skills/plan-vertical-slices/SKILL.md) | 拆任务、持续开发一批功能、修复反复出现的问题、验收或安装启动 |
| [`$design-product-ui`](.agents/skills/design-product-ui/SKILL.md) | 制作可操作原型，对比实际画面，验收连续交互、反馈和窄屏表现 |
| [`$explain-feature-source`](.agents/skills/explain-feature-source/SKILL.md) | 按真实使用场景讲解，同项目说“继续下一块”可按已有进度接着读 |

只要规划时，可直接说“整理需求、技术选型和首批任务卡，先不写代码”。进入新功能开发时，沿用已确认的业务规则和适用原型。首次修改产品代码前说明流程、数据、理由和验证方式。检查后只暂存本轮能安全分开的改动。提交、推送和部署按明确授权执行。

## 获取与更新

本分支为 [GPT-Persistent](https://github.com/ZhouYi419/vibecoding-skill/tree/GPT-Persistent)。[GPT-6.3-Before](https://github.com/ZhouYi419/vibecoding-skill/tree/GPT-6.3-Before) 保存迭代前的版本。

```sh
git clone --branch GPT-Persistent https://github.com/ZhouYi419/vibecoding-skill.git
```

1. 在目标项目使用时，把所需的 Skill **完整目录**放入项目根目录的 `.agents/skills/`。保留其中的 `SKILL.md`、`references/` 和已有的 `agents/`。可在克隆的仓库中直接查看和试用。
2. 供个人多个项目使用时，按 [Codex 目录说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) 放在 `~/.agents/skills/`，Windows 对应 `%USERPROFILE%\.agents\skills\`。已有同名安装时，先比对自定义内容，更新正在使用的副本，避免多份版本混用。
3. 新项目可采用 [AGENTS.md](AGENTS.md) 模板。已有项目仅合并适用条目，保留项目自己的路径、运行方式和验收要求。更新 Skill 不会改写已复制的项目模板。项目私有的研发资料按实际路径排除在提交之外。
4. 在目标项目确认能找到相应的 `$` 名称。要回到旧版，可在另一目录获取归档分支，对照还原所需目录和模板。维护工作流时可用[行为复测场景](tests/workflow.md)核对改动。
