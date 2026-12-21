# The plugin directory package

The Claude Code plugin directory refuses hooks, scripts, local MCP servers and every file type other than Markdown, JSON, text, YAML and images when the submitting organization is not Verified. The full MAGOS package at the repository root has all of them (the lane guard's `hooks/hooks.json`, `hooks/run-guard`, `scripts/magos_guard.py`, the Codex `mcp.json`, `AGENTS.md`), so it is not what gets submitted.

What gets submitted is the root of the separate repository `UlyssesLeoLee/magos-directory`. It holds the skills-only plugin. The directory refuses files that Claude Code can load as a command and says to put a skill or instructions for Claude in `skills/`, so everything Claude reads is a skill: `skills/git-orchestrator/` (the orchestrator, with its `references/`) and one skill for each of the seven commands (`/magos:git-recon`, `/magos:git-analyze`, `/magos:git-recommend`, `/magos:git-integrate`, `/magos:git-cleanup`, `/magos:git-converge`, `/magos:git-sweep`). Beside `skills/` it has only `.claude-plugin/plugin.json`, `.claude-plugin/icon.png`, `README.md` and `LICENSE`. It has no `commands/`, no lane guard, no `/GitPlan`, no `/GitProtect` and no MCP server.

The folder is generated here and not committed here: a second copy of every skill and a second plugin manifest in this repository would break the git-clone install layout (`tests/codex/contracts`, `package/install-layout`).

## Build and check

```bash
python -X utf8 directory/build_directory_package.py
```

The script writes `dist/directory/magos/` (git-ignored). It builds beside the previous folder and replaces it only after these checks pass; any failure stops the build and names the file:

- every file is Markdown, JSON or PNG, apart from `LICENSE`;
- every file other than the manifest, the icon, `README.md` and `LICENSE` is under `skills/`, and no file names a path that leaves its skill (`../`);
- at most 512 files, no file over 256 KiB, the icon under 2 MiB, at most 500 KiB of text in all;
- no shipped file shows a hook entry or the guard's wiring (`PreToolUse`, `run-guard`, a `"type": "command"` entry);
- no stale reference to a file that is not shipped, every JSON file parses, every referenced file exists.

`directory/templates/README.md` is the source of the shipped `README.md`. Edit it there, not in the output.

Then run the plugin validator with the directory profile on the output:

```bash
claude plugin validate --profile directory --strict dist/directory/magos
```

It runs a subset of the directory's checks; the directory's safety scan and policy review run when the version is submitted.

## Publish

1. Build and check as above.
2. Replace the files of a `magos-directory` checkout with the contents of `dist/directory/magos/` (keep its `.git`), review the change, commit and push to its `main`.
3. In the directory, submit `UlyssesLeoLee/magos-directory`, branch `main`, folder `/` (the repository root). The directory must be able to read that repository.

The version comes from `.claude-plugin/plugin.json` in this repository. A rejected version may have to be resubmitted under a new version number.

## Review findings and where they stand

| Finding | In `magos-directory` |
| --- | --- |
| Hook that approves a tool call or changes its input | No hook ships; no file shows a hook entry |
| Remote MCP `headers`, `userConfig`, reading a key | No MCP server, no `userConfig`, no key is read |
| Decoded data that is run, a coding line | No script ships |
| Programs, downloads and scripts; text over 256 KiB; `.ico` | None; the largest text file is about 67 KiB and the icon is a PNG |
| Long option cluster in text that reads as a command | No such text |
| Command hooks from an organization that is not Verified | No hook of any type |
| Scripts, programs and restricted files (files Claude Code loads as a command, `AGENTS.md`, dotfiles, files without an extension, more than 500 KiB of text) | No `commands/`; Markdown, JSON, one PNG and `LICENSE`, about 173 KiB of text |
| Part of the plugin could not be read | `claude plugin validate --profile directory --strict` passes on the folder |

The lane guard, `/GitPlan`, `/GitProtect` and the MCP server stay in the full package, installed from this repository; the directory accepts them only from a Verified organization.
