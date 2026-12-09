# Optional: the MAGOS lane guard

This plugin is instructions only. It ships no hooks, scripts or servers, so nothing here stops an agent from creating
an overlapping branch or worktree. The full MAGOS package adds that enforcement: the **lane guard**, a `PreToolUse` hook
that refuses to create a branch or worktree until its planned file manifest is registered and does not overlap another
lane's. It also adds `/GitPlan` and `/GitProtect`. The guard is not part of this plugin; you add it yourself.

## 1. Get the guard

Take the full package from https://github.com/UlyssesLeoLee/MAGOS and follow `references/installation.md` there.
The guard needs Python 3.9 or later and Git 2.36 or later. Read the scripts before you run them: they run on your
machine with your permissions.

## 2. Register the hook in your own Claude Code settings

Add this to `~/.claude/settings.json` (all repositories) or to a project's `.claude/settings.json`. Replace
`<GUARD_DIR>` with the folder where you put the full package.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "^EnterWorktree$",
        "hooks": [
          { "type": "command", "command": "sh \"<GUARD_DIR>/hooks/run-guard\" --strict hook claude pre-tool", "timeout": 25 }
        ]
      },
      {
        "matcher": "^(Bash|PowerShell|Monitor|Agent|Task|Workflow)$",
        "hooks": [
          { "type": "command", "command": "sh \"<GUARD_DIR>/hooks/run-guard\" hook claude pre-tool", "timeout": 25 }
        ]
      }
    ]
  }
}
```

The first entry blocks worktree creation when the guard cannot run (`--strict`); the second warns instead of blocking.
The upstream `hooks/hooks.json` carries a longer matcher that also covers MCP shell tools; copy it from there if you
need it.

## 3. Use it

Register a lane before creating it, as the guard's `plan` subcommand describes in the upstream
`references/lane-split.md`. Opt a repository out with `git config --local magos.guard off`.

## Without the guard

The commands in this plugin still work. Before you create a branch or worktree, list the files the lane will own and
compare them with the open branches and worktrees by hand (`git worktree list`, `git branch -vv`).
