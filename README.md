# AI Infra 公众号排版 Skills

两个面向微信公众号 HTML 排版的 Agent Skills，分别处理 AI Infra 每日新闻和每周活动。它们提供排版规则和参考样式，由支持 Skill 的 AI 工具按用户提供的素材生成 HTML；不是独立执行的排版程序，也不会自动采集新闻或发布文章。

## 包含的 Skill

| Skill | 适用任务 | 核心内容 |
| --- | --- | --- |
| [ai-infra-daily](skills/ai-infra-daily/SKILL.md) | 「Attention 硅基生命 · 每日新闻」 | 忠实保留原稿、新闻编号、图片位置、栏目视觉和互动模块 |
| [ai-infra-events](skills/ai-infra-events/SKILL.md) | 「本周 AI 活动指南」 | 城市分区、AI Infra 独立板块、活动排序、时间地点和报名方式 |

每个 Skill 都包含 `SKILL.md`（规则入口）、`assets`（样式示例）、`references`（交付核对清单）和 `scripts`（静态检查脚本）。目录中各有一个简化的 HTML 样式示例，供理解结构；示例并非历史栏目原稿，也不是原本本机样片的完整副本。正式制作时以 `SKILL.md` 及用户提供的最新样片、内容为准，不要把占位文字当成真实内容。

## 安装到 Codex

1. 下载本仓库或使用 Git 克隆到本地。
2. 把需要的 Skill 文件夹（包含 `SKILL.md` 和 `assets`）复制到工作项目的 `.agents/skills/`；如果要对当前用户的多个项目使用，可放到 `~/.agents/skills/`。目标存在同名文件时请先检查，避免覆盖自己的版本。
3. 让 Codex 使用对应 Skill；若列表未刷新，可重启 Codex。各工具的安装方法可能不同，请查阅其文档。

参见 [Codex Skill 位置和加载说明](https://learn.chatgpt.com/docs/build-skills)。

## 调用示例

```text
使用 $ai-infra-daily，按提供的原稿排版今天的 AI Infra 日报。
保留标题、正文、数据和图片位置，输出可复制的 HTML；列出无法读取的素材。
```

```text
使用 $ai-infra-events，按提供的活动清单排版本周活动指南。
按 AI Infra 专区和城市分区，保留准确的时间、地点与报名方式。
```

## 输入与检查

请提供文章或活动资料、所需日期、图片及其位置、特殊要求；如果有栏目最新版样片，请一并提供。AI 不应编造缺失的活动信息或修改原稿中的事实。完成后应核对正文、数据、图片、日期和链接，并在公众号编辑器中实测复制效果；本地预览不能保证粘贴后所有样式或图片都会保留。

每日新闻 Skill 默认含两个由当期内容提炼的「聊一聊」互动问题；用户可以明确要求不添加。活动 Skill 使用独立版式，不套用日报模板。两个 Skill 内的颜色、栏目名及默认行为都可按需要修改。

## 目录结构

```text
skills/
├── ai-infra-daily/
│   ├── SKILL.md
│   ├── assets/daily-example.html
│   ├── references/publishing-checklist.md
│   └── scripts/check_html.py
└── ai-infra-events/
    ├── SKILL.md
    ├── assets/events-example.html
    ├── references/publishing-checklist.md
    └── scripts/check_html.py
```

注意：两个 Skill 原先分别指向作者本机的历史样片，仓库版本已改为包内简化示例；如需复刻特定期数，请提供对应原稿和样片。

## 静态检查脚本

使用 Python 3 标准库，无需额外安装依赖。把路径替换为你生成的 HTML 文件：

```bash
python3 skills/ai-infra-daily/scripts/check_html.py 日报.html
python3 skills/ai-infra-events/scripts/check_html.py 活动.html
```

脚本检查复制边界和图片地址；活动脚本另外检查固定说明。返回码 0 表示这些静态项通过，1 表示发现问题，2 表示文件无法读取。脚本不能判断内容真实性、完整性、图片是否可访问或公众号粘贴后的效果。`references/` 中有对应的人工核对清单。
