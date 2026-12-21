# MAGOS (Multi-Agent Git Orchestrator)

Skills-only Claude Code plugin: an orchestrator skill plus seven explicit Git command skills for branch and worktree
coordination between coding agents. It ships Markdown only: no hooks, scripts, servers or downloads.

| Command | Purpose |
|---|---|
| `/magos:git-recon` | Read-only survey of branches, worktrees, HEAD, ahead/behind, dirty state and risks |
| `/magos:git-analyze` | Judge whether a branch or worktree is safe to merge, rebase, cherry-pick or delete |
| `/magos:git-recommend` | Recommend the next Git or multi-agent step from the real repository state |
| `/magos:git-integrate` | Integrate a reviewed branch through the approval and freshness gates |
| `/magos:git-cleanup` | Preview, then remove merged or abandoned branches and worktrees |
| `/magos:git-converge` | Merge finished lanes into one integration branch |
| `/magos:git-sweep` | Converge, then delete merged remote branches one at a time |

Write commands preview by default, act only with `--apply`, and run only when you invoke them. Every command accepts `--help` and `--lang <language>`.

The full MAGOS package (the lane guard, an MCP server, `/GitPlan`, `/GitProtect`, Codex and Hermes support, tests and
the full documentation) is maintained in the separate repository https://github.com/UlyssesLeoLee/magos-directory, which
also builds this plugin.

The lane guard is not part of this plugin. The full package in that repository includes it, with its own setup instructions.

Changes are listed in `CHANGELOG.md`.

Licensed under Apache-2.0.
