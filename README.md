# Knowledge Radar

An agent skill that helps you find the words for a problem you can describe but don't yet know how to search for.

## Example

> I keep putting unfinished work aside every time I need to fix another branch.

The agent can introduce **Git worktrees**, explain how separate directories help, and suggest `git worktree list` to see which branches are already checked out. Ask for just the command and the lesson stays out of the way.

## Use

Copy the folder containing SKILL.md into your agent's skills directory under the name `knowledge-radar`. In Codex, try this prompt in a new session:

> Use $knowledge-radar to find one concept I might be missing and give me a small way to test it.

The instructions are in English. Replies follow your language preference. When facts are uncertain or changing, the skill asks the agent to check sources if browsing is available and allowed. It has no background process or independent memory.

## Choose the depth

Use plain language or start a request with a mode name. These are prompt cues.

| Mode | Try it |
| --- | --- |
| Auto | I spend an hour rebuilding the same chart every Monday. |
| Quick | Give me one term and a quick way to check it. |
| Explore | Compare ways to collect feedback without building an app. |
| Deep | Teach me sampling with an exercise and a variation. |
| Audit | My report is faster now. How do I tell whether it is still correct? |

## Improve the skill

Run `python evals/check.py` with Python 3.9+ to check the package and two data examples. See [behavior tests](evals/README.md) for model prompts and review criteria. The skill itself requires no Python installation.
