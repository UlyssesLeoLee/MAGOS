# MAGOS 1.1.5 — 可提交目录的精简插件 / A directory-ready package

The full package and the guard behave as in 1.1.4. This release adds `directory/magos/`, an instructions-only plugin folder for plugin directories that accept only Markdown, JSON and images.

## 版本概述

插件目录只接受 Markdown、JSON、YAML 与图片，不接受钩子、脚本和本地 MCP 服务，所以完整包（含 lane guard）不能原样提交。1.1.5 新增 `directory/magos/`：编排器 skill、七条命令（GitRecon、GitAnalyze、GitRecommend、GitIntegrate、GitCleanup、GitConverge、GitSweep）及其 skill 与参考文档，不含钩子、脚本或 MCP 服务。`/GitPlan`、`/GitProtect` 与 lane guard 仍只在完整包中。该文件夹由 `directory/build_directory_package.py` 从包根目录生成；文件夹内的 `references/guard-setup.md` 说明如何把 guard 加到自己的 Claude Code 设置里。守卫的所有判定与 1.1.4 相同。

## Highlights

- **`directory/magos/`**: Markdown, JSON and the icon only; no hook, script or server.
- **`directory/build_directory_package.py`**: text-anchored edits that fail on a missing anchor, a build that is checked before it replaces the old folder, the version read from the package manifest.
- **`references/guard-setup.md`**: the `PreToolUse` entries to merge into your own settings to run the full guard next to the folder.

## 已处理的官方审查问题 / Directory review findings addressed

插件目录对完整仓库的校验没有通过策略检查。`directory/magos/` 针对每一条阻断项构建；请提交这个文件夹，而不是仓库根目录。

The directory's validation of the full repository failed its policy check. Each blocking finding no longer applies to `directory/magos/`; submit that folder, not the repository root.

| 审查发现 / Finding | 处理 / Resolution |
|---|---|
| 命令钩子仅限已验证组织（所有类型） / Command hooks only from Verified organizations | 文件夹没有 `hooks/`，清单里也没有钩子 / No `hooks/`, no hook in a manifest |
| 脚本、程序与受限文件（`scripts/`、`run-guard`、`run-guard.cmd`、`__init__.py`、`AGENTS.md`、`GEMINI.md`、点文件、无扩展名文件、`tests/`） / Scripts, programs, restricted files | 一律不复制；只有 Markdown、JSON、PNG 和 Apache `LICENSE`，共 27 个文件 / None copied; only Markdown, JSON, PNG and the Apache `LICENSE`, 27 files |
| 文本总量与单文件上限（500 KiB、256 KB、512 个文件） / Text, file-size and file-count limits | 约 223 KiB，最大文本文件 68 KB / About 223 KiB, largest text file 68 KB |
| `mcp.json` 的内联 shell（长选项串、无法读取的命令） / Inline shell in `mcp.json` | 不随文件夹发布 / Not shipped |
| 解码后运行的数据、coding 行、读取密钥、下载与安装命令 / Decoded-and-run data, coding line, key reading, install commands | 无脚本、不读密钥；文字里没有下载或安装命令，guard 指南只链接到仓库的安装说明 / No script, no key read, no install command in the text; the guard guide links to the repository's install instructions |
| 仅供参考的钩子提示 / Hooks listed for information | 文件夹不声明任何钩子；唯一的图片是 `.claude-plugin/icon.png` / The folder declares none; the only image is `.claude-plugin/icon.png` |

未解决 / Not resolved: lane guard、`/GitPlan`、`/GitProtect` 与 MCP 服务仍只在完整包中（目录只接受已验证组织提交它们），并且校验器尚未在该文件夹上运行。The lane guard, `/GitPlan`, `/GitProtect` and the MCP server stay in the full package, and the validator has not yet been run on the folder.

## Known limits

- The folder has no lane guard, `/GitPlan` or `/GitProtect`; nothing there enforces a planned file manifest.
- A directory may still reject a code block that shows a hook entry; the guide then belongs in the full package only.

## 升级 / Upgrade

1. Upgrade the plugin on each host and restart it: Claude Code `claude plugin marketplace update magos`, then `claude plugin update magos@magos`; Codex `codex plugin marketplace upgrade magos`, then `codex plugin add magos@magos`; Hermes `hermes plugins update magos`.
2. Run `doctor` and refresh separate guard copies under `~/.magos/guard`; they report 1.1.5.
