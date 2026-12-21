# MAGOS 1.1.6 — 只含 skill 的目录包 / A skills-only directory package

The full package and the guard behave as in 1.1.5. This release reworks the plugin directory package so that every file Claude reads is a skill, and publishes it from the separate repository `UlyssesLeoLee/magos-directory`.

## 版本概述

插件目录对未认证组织不接受"Claude Code 能作为命令加载的文件"，并要求把 skill 和给 Claude 的说明放进 `skills/`。1.1.6 的目录包因此不再带 `commands/`、根目录的 `SKILL.md` 和 `references/`：`skills/git-orchestrator/SKILL.md` 就是完整的编排器，参考文档放在 `skills/git-orchestrator/references/`，七条命令各是一个 skill（`/magos:git-recon`、`/magos:git-analyze`、`/magos:git-recommend`、`/magos:git-integrate`、`/magos:git-cleanup`、`/magos:git-converge`、`/magos:git-sweep`），会写入的四个仍设 `disable-model-invocation: true`。带钩子条目的 `references/guard-setup.md` 已删除。目录包由 `directory/build_directory_package.py` 构建到 `dist/directory/magos/`，作为 `UlyssesLeoLee/magos-directory` 仓库的根目录发布；本仓库不再提交 `directory/magos/`。完整包和守卫的所有判定与 1.1.5 相同。

## Highlights

- **Skills only**: 18 files — the manifest, the icon, `README.md`, `LICENSE` and eight skills; no `commands/`, hooks, scripts or servers.
- **Published from `UlyssesLeoLee/magos-directory`**: submit the root of its `main` branch to the plugin directory.
- **Stricter build**: the build fails on a file outside `skills/`, a `../` path, a hook entry in any file, and on each of the directory's size and type limits.

## 审查发现与处理 / Directory review findings

| 审查发现 / Finding | 1.1.6 目录包 / In the 1.1.6 directory package |
|---|---|
| 批准工具调用的钩子 / A hook that approves a tool call | 没有钩子，任何文件里都没有钩子条目 / No hook; no file shows a hook entry |
| 远程 MCP `headers`、`userConfig`、读取密钥 / Remote MCP headers, userConfig, key reading | 没有 MCP 服务，不读密钥 / No MCP server, no key read |
| 解码后运行的数据、coding 行 / Decoded data that is run, coding line | 没有脚本 / No script |
| 程序、下载、脚本；超过 256 KB 的文本；`.ico` / Programs, downloads, scripts; text over 256 KB; `.ico` | 没有；最大文本约 67 KiB，图标是 PNG / None; largest text about 67 KiB, PNG icon |
| 长选项串 / Long option cluster | 没有 `mcp.json` 或脚本 / No `mcp.json` or script |
| 命令钩子仅限已验证组织 / Command hooks only from Verified organizations | 没有任何类型的钩子 / No hook of any type |
| 受限文件（可作为命令加载的文件、`AGENTS.md`、点文件、无扩展名文件、超过 500 KiB 的文本） / Restricted files | 没有 `commands/`；只有 Markdown、JSON、一张 PNG 和 `LICENSE`，文本约 173 KiB / No `commands/`; Markdown, JSON, one PNG and `LICENSE`, about 173 KiB of text |
| 部分内容无法读取 / Part of the plugin could not be read | `claude plugin validate --profile directory --strict` 通过 / Passes |

The directory's own safety scan and policy review run only on submission; the local validator runs a subset of its checks.

## Known limits

- The directory package has no lane guard, `/GitPlan` or `/GitProtect`; install the full package for them.
- In the directory package the commands are `/magos:git-recon` and so on, not `/magos:GitRecon`.

## 升级 / Upgrade

1. Upgrade the plugin on each host and restart it: Claude Code `claude plugin marketplace update magos`, then `claude plugin update magos@magos`; Codex `codex plugin marketplace upgrade magos`, then `codex plugin add magos@magos`; Hermes `hermes plugins update magos`.
2. Run `doctor` and refresh separate guard copies under `~/.magos/guard`; they report 1.1.6.
