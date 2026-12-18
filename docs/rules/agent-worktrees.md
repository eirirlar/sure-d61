# Agents run without worktrees — check after every run

A worktree is a separate git copy of the project. Claude Code makes one for an agent only when the agent is started with `isolation: "worktree"`. Start agents without it, unless the agent's changes must be kept apart from the main folder. Without `isolation` the agent works directly in the project folder and no git copy is made. A worktree needs git, which needs the user's permission in the conversation, and the files in `temp/` do not come along to it.

An older version of Claude Code made a worktree per agent regardless, which is how this rule came about. So after every agent run, check that no `agent-*` folders are left, and note the result in the task's solution:

```bash
ls .claude/worktrees/
```

## Cleanup (only when needed)

If there are `agent-*` folders in `.claude/worktrees/` after a task, stop and ask the user. The cleanup needs git, and git is allowed only with explicit permission in the conversation.

With permission, and after the session that made them has ended:

```
git worktree repair
git worktree unlock
git worktree remove --force
git branch -D
git worktree prune
```

Run the cleanup in Git Bash, not Cygwin.

The rest of the rules for agents are in [`agents.md`](agents.md).
