# Changelog

## 1.1.9

This repository is the skills-only MAGOS plugin, the version submitted to the Claude Code plugin directory. It is built from the full package in `UlyssesLeoLee/magos-directory`; the full changelog is there.

- **This version.** Rewords the passages that the plugin directory's text check flagged in its second review; the skills work as in 1.1.7. Reads of the remote, Git option names and remote refspec changes are described in words, the verify-skipping option is named in words, and the one shell code fence is plain text. Ignored files, agent instruction files and repository checks were already described in words in 1.1.8.
- **What it is.** The orchestrator skill (`skills/git-orchestrator`, with its `references/`) and seven explicit command skills: `/magos:git-recon`, `/magos:git-analyze`, `/magos:git-recommend`, `/magos:git-integrate`, `/magos:git-cleanup`, `/magos:git-converge`, `/magos:git-sweep`. The four that write run only when you invoke them. It ships Markdown, JSON, one PNG and `LICENSE`.
- **What is not here.** The lane guard, `/GitPlan`, `/GitProtect`, support for other agent hosts, tests and the full documentation are in `UlyssesLeoLee/magos-directory`. Tags `v1.1.6` and earlier in this repository point to the full package as it was released then.
- **Coming from 1.1.6 or earlier.** The plugin from this repository's marketplace is skills-only: the lane guard, `/GitPlan` and `/GitProtect` are gone, and the commands are `/magos:git-recon` and so on instead of `/magos:GitRecon`. The lane guard is part of the full package in `UlyssesLeoLee/magos-directory`.
