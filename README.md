# Knowledge Radar

An agent skill that helps you find the words for a problem you can describe but don't yet know how to search for.

## Example

> I keep putting unfinished work aside every time I need to fix another branch.

The agent can introduce **Git worktrees**, explain how separate directories help, and suggest `git worktree list` to see which branches are already checked out. Ask for just the command and the lesson stays out of the way.

## Use

Copy the folder containing SKILL.md into your agent's skills directory under the name `knowledge-radar`. In Codex, try this prompt in a new session:

> Use $knowledge-radar to find one concept I might be missing and give me a small way to test it.

The instructions are in English. Replies follow your language preference. When facts are uncertain or changing, the skill asks the agent to check sources if browsing is available and allowed. It has no background process or independent memory.
