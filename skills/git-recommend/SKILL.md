---
name: git-recommend
description: 基于当前仓库真实状态给出下一步 Git / 多 Agent 编排建议
argument-hint: "[<goal>] [--remote] [--lang <language>] [--help]"
---

Handle `--help` first, even if other arguments are present. `--lang <language>` never changes what you do; it only sets the language of everything you write back, this help included (Chinese when absent; translate the explanations but never flags, commands, or examples). Answer solely from the inline help below, then stop before any tool call, file read, skill load, or repository inspection. Treat a standalone `--remote` token, and `--lang` together with its value, as options wherever they appear; preserve the remaining text as the optional goal. For an unknown option, explain the error, show this help, and stop.

## Inline help

Usage: `/magos:git-recommend [goal] [--remote] [--lang <language>] [--help]`

- `[goal]`: Optional natural-language question or desired outcome; omit it for general next-step recommendations.
- `--remote`: Refresh remote-tracking refs before recommending. It does not change branches, worktrees, or commit history.
- `--lang <language>`: Language of the reply, as a name or code (for example `English`, `ja`); Chinese when absent. Command names, options, branch names, paths, SHAs, and status codes stay untranslated.
- `--help`: Show this help and stop without inspecting the repository.
- Default: Advisory recommendations using a fresh local reconnaissance snapshot; no remote refresh.

Examples: `/magos:git-recommend`, `/magos:git-recommend 哪些分支应该先合并 --remote`, `/magos:git-recommend --lang English`, `/magos:git-recommend --help`.

For a normal invocation, run the Multi-Agent Git Orchestrator command `/GitRecommend` with the arguments the user gave after the skill name.

1. Load the orchestrator skill `magos:git-orchestrator` with the Skill tool and follow it; the `references/` files it names are in its own `references/` folder. In this plugin `/GitRecommend` is invoked as `/magos:git-recommend`. Only if the skill cannot be loaded at all, tell the user, then continue read-only only: report observations, but do not mutate branches, worktrees, refs, or history.
2. Execute `/GitRecommend` exactly as defined in the skill's **Explicit Command Interface** and `references/commands.md`. Write every reply in the language selected by `--lang` (Chinese when absent).
3. Inspect the current repository before giving any state-dependent advice.
4. Before you write the final report, check the reply language again: it is the language selected by `--lang` (Chinese when absent), including headings, tables, and the closing summary.

Safety default (applies even if the skill fails to load): advisory only. Run or reuse a fresh reconnaissance snapshot first; never mutate branches, worktrees, or history. Reply language: Chinese unless `--lang` selects another one; this includes the final report, however long the run was.
