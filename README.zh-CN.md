# Knowledge Radar · 知识雷达

[![License MIT](https://img.shields.io/badge/License-MIT-22863a)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/hbh917/knowledge-radar)](https://github.com/hbh917/knowledge-radar/releases/latest) [![Agent Skills](https://img.shields.io/badge/Agent-Skills-e67e22)](SKILL.md)

**在做项目时，发现那些你希望自己早点知道的知识。**

[English](README.md) · [核心规则](SKILL.md) · [测试方法](evals/README.md)

按键和蜂鸣器终于跑通了。加上显示屏以后，原来的功能却坏了。让 AI 反复修改也回不到之前的状态，于是每次改代码前都复制整个工程。

如果第一次跑通时，有人提一句 Git 呢？

> 先用 Git 做一次本地提交，保存已经验证的源码和构建配置。以后出了问题，就能拿这个版本作对照。加完屏幕后，再按一次按键，检查蜂鸣器是否仍按原来的方式响应。

知识雷达会在你做事的过程中寻找这样的机会。遇到新领域，优先寻找能动手的免费示例。遇到重复操作，介绍可能省事的成熟方法。你只想要一条命令时，就只给命令。

## 使用

把整个目录放进宿主工具的技能目录，文件夹命名为 `knowledge-radar`。在 Codex 中可以将主文件放到 `~/.codex/skills/knowledge-radar/SKILL.md`，保留同级目录。新会话里试试这句话。

> $knowledge-radar 我刚把第一个版本跑通了，接下来想加新功能，帮我安排第一步。

支持自动选择 Skill 的宿主也可以根据普通对话加载它。实际触发和搜索能力取决于宿主。它没有后台监控或独立的学习档案，回复跟随你的语言。

## 从一个小实验开始

想学网页交互，可以对照 [MDN 交互教程](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Adding_interactivity) 和 [GitHub 示例源码](https://github.com/mdn/beginner-html-site-scripted/blob/main/scripts/main.js)。找到处理图片点击的代码，先猜连续点两次会出现哪张图，再实际点击验证。换一组图片，看看判断方法还能不能用。

想深入时，直接说“帮我区分现在要学的和可以暂缓的”或“给我一道自己能验证的小练习”。日常使用不用选择模式。
