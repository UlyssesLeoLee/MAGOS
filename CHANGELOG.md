# Changelog

## 1.1.7

This repository is the skills-only MAGOS plugin, the version submitted to the Claude Code plugin directory. It is built from the full package in `UlyssesLeoLee/magos-directory` by `directory/build_directory_package.py`; the full changelog is there.

- **What it is.** The orchestrator skill (`skills/git-orchestrator`, with its `references/`) and seven explicit command skills: `/magos:git-recon`, `/magos:git-analyze`, `/magos:git-recommend`, `/magos:git-integrate`, `/magos:git-cleanup`, `/magos:git-converge`, `/magos:git-sweep`. The four that write run only when you invoke them. It ships Markdown, JSON, one PNG and `LICENSE`: no hooks, scripts, MCP servers or downloads.
- **What is not here.** The lane guard, the MCP server, `/GitPlan`, `/GitProtect`, Codex and Hermes support, tests and the full documentation are in `UlyssesLeoLee/magos-directory`. Tags `v1.1.6` and earlier in this repository point to the full package as it was released then.
- **Upgrade from 1.1.6 or earlier.** A Claude Code install from this repository's marketplace now gets the skills-only plugin: the lane guard, `/GitPlan` and `/GitProtect` are gone, and the commands are `/magos:git-recon` and so on instead of `/magos:GitRecon`. To keep the lane guard, install the full package from `UlyssesLeoLee/magos-directory`.
