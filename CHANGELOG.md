# Changelog

## 1.1.7

This repository is now the skills-only MAGOS plugin, the version submitted to the Claude Code plugin directory.

- **What it is.** The orchestrator skill (`skills/git-orchestrator`, with its `references/`) and seven explicit command skills: `/magos:git-recon`, `/magos:git-analyze`, `/magos:git-recommend`, `/magos:git-integrate`, `/magos:git-cleanup`, `/magos:git-converge`, `/magos:git-sweep`. The four that write run only when you invoke them. It ships Markdown, JSON, one PNG and `LICENSE`: no hooks, scripts, MCP servers or downloads.
- **What moved.** The full package (the lane guard and its hooks and scripts, the MCP server, `/GitPlan`, `/GitProtect`, Codex and Hermes support, the tests and the full documentation and changelog) is kept, exactly as released in 1.1.6, in the separate repository `UlyssesLeoLee/magos-directory`. The tags `v1.1.6` and earlier in this repository still point to the full package.
- **Upgrade.** Claude Code installs from this repository's marketplace now get the skills-only plugin: the lane guard, `/GitPlan` and `/GitProtect` are gone after the update, and the commands are `/magos:git-recon` and so on instead of `/magos:GitRecon`. To keep the lane guard, install the full package from `UlyssesLeoLee/magos-directory`. Codex and Hermes installs from this repository stop working; use that repository for them too.
