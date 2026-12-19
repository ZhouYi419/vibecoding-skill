# VibeCoding 双模式工作流

用同一套五个 Skill 做需求、技术选型、开发验收、界面设计和源码导读。保留原来的调用名，日常使用不用选分支。

## 直接开始

> 用 $plan-vertical-slices 把 T01 到 T03 做到可验收。从我平时用的入口验证。只暂存，不提交。T04 以后再做。

两种工作流都覆盖这三项。假设 T01 等原型确认，T02 独立，T03 依赖 T01 的写入。先交可操作的原型，等待时完成 T02。T01 确认后再处理它和 T03。没有答复就明确交代尚未完成的部分。

| 工作流 | 安排方式 |
| --- | --- |
| 普通 | 按指定顺序和实际依赖处理，优先验证直接受影响的入口与关键失败。小改动简短交付 |
| 持续 | 在约定顺序内，提前排查影响后续工作的风险，跟进在途结果，跨任务核对真实输入和输出 |

做“导出清单”和“读取清单汇总”时，两种工作流都会拿实际导出的文件查验汇总。持续工作流还会针对容易漏掉的情况做交叉检查，比如换仓库再导出时，汇总是否误读了上一批文件。

## 自动跟随和手动指定

默认跟随当前会话能明确提供的 [Codex 持续模式](https://learn.chatgpt.com/docs/long-running-work?surface=app)状态。开启时用持续工作流，关闭、无法判断或信号冲突时用普通工作流。每个 Skill 只读取所选模式的说明，细节按任务需要加载。每次收到新指示或恢复工作都重新判断。

| 可以这样说 | 效果 |
| --- | --- |
| 这次按普通工作流，只解决这个导出问题 | 本任务使用普通工作流 |
| 这次按持续工作流，把已确认的两项开发到能试用 | 本任务使用持续工作流 |
| 恢复自动，接着做 | 清除手动指定，重新跟随会话状态，保留有效进度 |
| 先停下，只讲下一块，不要动工程 | 暂停开发，在对话里接续导读，不写仓库 |

手动指定默认只对当前任务生效，跨 Skill 沿用，明确限定为单次提问时只作用于该提问。单说“继续”、出现同名分支或文档示例都不会选模式。切换工作流不扩大范围，也不取消已启动的外部任务。

**客户端限制**　[Skill 的公开配置](https://learn.chatgpt.com/docs/build-skills)没有按持续模式开关绑定两套文件的设置。这里通过工作指令选用流程，无法保证每个客户端都传递开关状态。手动指定只影响处理方式，不会打开客户端开关或提供额外的运行时间与权限。

## 按任务选择 Skill

| 入口 | 用法 |
| --- | --- |
| [`$maintain-prd`](.agents/skills/maintain-prd/SKILL.md) | 整理产品构想，确定当前功能的规则、边界和验收条件。后续功能按需细化 |
| [`$design-architecture`](.agents/skills/design-architecture/SKILL.md) | 选择技术方案，用实际代码、数据和运行条件核对关键假设 |
| [`$plan-vertical-slices`](.agents/skills/plan-vertical-slices/SKILL.md) | 拆任务、持续开发一批功能、修复反复出现的问题、验收或安装启动 |
| [`$design-product-ui`](.agents/skills/design-product-ui/SKILL.md) | 制作可操作原型，对比实际画面，验收连续交互、反馈和窄屏表现 |
| [`$explain-feature-source`](.agents/skills/explain-feature-source/SKILL.md) | 同项目说“继续讲下一块”时，从进度接上，先串起一次完整操作，再跨模块合讲相同判断，已讲原理只补差异 |

例如站名、环境和账号都要对照用户原话时，导读会把这条规则讲一次，再对照各处核对什么、对不上怎么办。清单保留原编号，分支只讲了一部分时，下次接着讲剩下的内容。

只要规划时，可直接说“整理需求、技术选型和首批任务卡，先不写代码”。进入新功能开发时，沿用已确认的业务规则和适用原型。首次修改产品代码前说明流程、数据、理由和验证方式。检查后只暂存本轮能安全分开的改动。提交、推送和部署按明确授权执行。

## 获取与更新

默认分支 [main](https://github.com/ZhouYi419/vibecoding-skill) 提供双模式版，[GPT-Adaptive](https://github.com/ZhouYi419/vibecoding-skill/tree/GPT-Adaptive) 保存本次融合版本。可对照 [GPT-6.3-Before](https://github.com/ZhouYi419/vibecoding-skill/tree/GPT-6.3-Before) 和 [GPT-Persistent](https://github.com/ZhouYi419/vibecoding-skill/tree/GPT-Persistent) 查看历史做法。

```sh
git clone https://github.com/ZhouYi419/vibecoding-skill.git
```

1. 在目标项目使用时，把所需的 Skill **完整目录**放入项目根目录的 `.agents/skills/`。保留其中的 `SKILL.md`、`modes/`、`references/` 和 `agents/`。可在克隆的仓库中直接查看和试用。
2. 供个人多个项目使用时，按 [Codex 目录说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) 放在 `~/.agents/skills/`，Windows 对应 `%USERPROFILE%\.agents\skills\`。已有同名安装时，先比对自定义内容，更新正在使用的副本，避免多份版本混用。
3. 新项目可采用 [AGENTS.md](AGENTS.md) 模板。已有项目仅合并适用条目，保留项目自己的路径、运行方式和验收要求。更新 Skill 不会改写已复制的项目模板。项目私有的研发资料按实际路径排除在提交之外。
4. 打开目标项目，用 `$` 查找 Skill。可试问“用 $plan-vertical-slices 看一下当前任务，只说选了哪种工作流和下一步，不改文件”。要回到旧版时，在另一目录获取归档分支，对照还原所需完整目录和模板。

## 维护检查

在仓库根目录运行 `python tests/check_package.py`，离线核对五个目录的模式文件、相对链接和选择规则一致性。检查脚本只用 Python 3 标准库，日常使用无需运行。

按[行为复测场景](tests/workflow.md)另行核对模式选择、切换、交付边界和源码导读接续。接手未完成的任务时可参考[批次、等待与恢复](.agents/skills/plan-vertical-slices/references/continuation.md)。
