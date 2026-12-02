# MAGOS 1.1.4 integrated acceptance

The integration candidate at test start was `ed6018a161c46935a7c3e34c9fc882f31f594a7a`, based on remote `main` at `5e4ca69daa5809b8ed1c7a9eed2c88657d4eefd3`. This record is test evidence, not a claim that the package is installed or released.

- Codex source contracts: `py -3 -X utf8 tests/codex/contracts/run_contract_cases.py --check` — 25/25 passed.
- Claude source contracts: `py -3 -X utf8 tests/claude/scripts/run_claude_contracts.py --check` — 29/29 passed.
- Integrated focused approval, timeout, version and documentation checks: 27 passed in 0.79 seconds. Additional cancellation and replay validation passed in the source test worktree.
- Real temporary Git repositories with simulated MCP form responses: approving a recorded conflict rechecked and created its lane; a changed branch-protection record survived an old approval; an unchanged protection was released after simulated explicit approval and the lane was rechecked and created. These were run in the source test worktree; details and timings are in `cli-budget-evidence.md`.
- CypherGraph Guardian passed for the modified guard and test files in the source test worktree. CodeRabbit could not run locally because its executable returned `Permission denied` before review began.
- Integrated Agent Plugin package mutation suite: `py -3 -X utf8 tests/codex/contracts/test_agent_plugin.py` — 24 tests in 745.888 seconds, OK with one skip. The symbolic-link case skipped because this Windows account lacks the privilege to create a symbolic link; that case remains for CI to exercise where supported.

Full cross-platform CI, the live Codex host's actual prompt rendering, plugin installation, remote merge and public release are separate checks and are not evidenced by this document.
