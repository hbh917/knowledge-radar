# Knowledge Radar

[![License MIT](https://img.shields.io/badge/License-MIT-22863a)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/hbh917/knowledge-radar)](https://github.com/hbh917/knowledge-radar/releases/latest) [![Agent Skills](https://img.shields.io/badge/Agent-Skills-e67e22)](SKILL.md)

**Discover what you wish you had known earlier.**

[中文介绍](README.zh-CN.md) · [How it works](SKILL.md) · [Try the evaluation](evals/README.md)

A student finally gets a button and buzzer working. Adding a display breaks both. Several attempts to undo the changes later, the student starts copying entire project folders before every edit.

What if the assistant had mentioned version control the first time the board worked?

> Before adding the display, save the working source and build settings in a local Git commit. That gives you a version to compare against. After the change, press the button again and check that the buzzer still responds.

Knowledge Radar helps an AI assistant notice those moments in ordinary project conversations. It answers the task and adds one useful idea when it changes what you can do next. A request for just a command stays just a command.

## Try it

Copy this folder into your agent's skills directory as `knowledge-radar`. For Codex, place `SKILL.md` at `~/.codex/skills/knowledge-radar/SKILL.md` with its sibling folders. In a new session, try:

> $knowledge-radar I finally got the first version working. Help me plan the next change.

Or describe your project normally if your host supports automatic skill selection. Selection and browsing depend on the host. No background monitoring, learner database or runtime dependencies. Responses follow your language.

## Learn from one small change

Suppose you want to build your first interactive page. Open [MDN's interactivity lesson](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Adding_interactivity) alongside its [JavaScript file](https://github.com/mdn/beginner-html-site-scripted/blob/main/scripts/main.js). Find the image click handler. Predict which image appears after two clicks, then check in the working example. Change the image pair and repeat.

You just practiced tracing an event handler, a technique you can use in the next project.

## Ask for depth when you want it

- **Quick** · What is the term for this, and how can I check?
- **Explore** · Find a free example that works with my setup.
- **Deep** · Show me what to learn now, what can wait, and one exercise.
- **Audit** · Which step in my routine is costing me the most effort?

These cues are optional. If browsing is unavailable, expect a search phrase or a local check.

## Test the package

Run `python -B -m unittest discover -s evals -p "*check.py"` with Python 3.9+. The temporary recovery test needs Git. See the [evaluation guide](evals/README.md) for separate model behavior checks.
