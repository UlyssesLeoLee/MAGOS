# MAGOS (Multi-Agent Git Orchestrator)

Instructions-only Claude Code plugin: an orchestrator skill plus seven explicit Git commands for branch and worktree
coordination between coding agents. It ships Markdown only: no hooks, scripts, servers or downloads.

| Command | Purpose |
|---|---|
| `/magos:GitRecon` | Read-only survey of branches, worktrees, HEAD, ahead/behind, dirty state and risks |
| `/magos:GitAnalyze` | Judge whether a branch or worktree is safe to merge, rebase, cherry-pick or delete |
| `/magos:GitRecommend` | Recommend the next Git or multi-agent step from the real repository state |
| `/magos:GitIntegrate` | Integrate a reviewed branch through the approval and freshness gates |
| `/magos:GitCleanup` | Preview, then remove merged or abandoned branches and worktrees |
| `/magos:GitConverge` | Merge finished lanes into one integration branch |
| `/magos:GitSweep` | Converge, then delete merged remote branches one at a time |

Write commands preview by default and act only when invoked explicitly with `--apply`. Every command accepts `--help` and `--lang <language>`.

The full MAGOS package (the lane guard, an MCP server, `/GitPlan`, `/GitProtect`) lives in the repository root:
https://github.com/UlyssesLeoLee/MAGOS

The lane guard is not part of this plugin. The full package in that repository includes it, with its own setup instructions.

Licensed under Apache-2.0.
