# MAGOS (Multi-Agent Git Orchestrator)

Skills-only Claude Code plugin: an orchestrator skill plus seven explicit Git command skills for branch and worktree
coordination between coding agents. It ships Markdown only.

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

The orchestrator skill plans lanes before agents start: each lane names the files it will change, lanes that overlap
are split or ordered, and finished lanes are converged and their branches and worktrees cleaned up.

The full MAGOS package (the lane guard that enforces lane plans, `/GitPlan`, `/GitProtect`, support for other agent hosts,
tests and the full documentation) is maintained in the separate repository `UlyssesLeoLee/magos-directory`, which also
builds this plugin.

Licensed under Apache-2.0.
