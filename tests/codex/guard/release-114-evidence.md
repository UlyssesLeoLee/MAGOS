# MAGOS 1.1.4 release metadata candidate

Date: 2026-12-01. This document records the isolated documentation lane, not a published release.

The candidate updates the version in the two plugin manifests, `plugin.yaml`, the root skill and its plugin entry skill. The language-specific READMEs, skill instructions and changelog describe the proposed Codex lane tool and its host limits. The implementation, guard version and command/installation reference updates belong to the integration lane and must be checked against these descriptions before release.

## Checks in this worktree

- JSON parsing and explicit checks of all five owned version fields: passed (`1.1.4`, plugin identity `magos`).
- `py -3 -m pytest tests/codex/guard/test_package.py::test_changelog_has_a_heading_for_the_current_version -q -p no:cacheprovider`: 1 passed.
- `git diff --check`: passed.
- `py -3 -X utf8 tests/claude/scripts/run_claude_contracts.py --check`: 28/29 passed after updating README pin examples. The remaining package-wiring case requires the integration lane to update the version in `references/commands.md` and `references/installation.md`.
- `py -3 -X utf8 tests/codex/contracts/run_contract_cases.py --check`: 23/25 passed before the README pin updates. Package-version checks require the integration lane's guard and `references/commands.md` updates. The checkout discovery replica also rejects the test worktree because its name begins with `.`, which the replica deliberately skips for Codex; rerun from a visible-named test worktree before release.

## Outstanding

The full package, guard, coverage and security gates, actual Codex interaction, remote CI, Git tag, published release and installed plugin upgrade are not proven by this lane. The final owner must run the repository's release checks on the combined source and documentation and verify the tool contract and user-visible behavior.

On 2026-12-02 the completed documentation lane was transferred to the root agent after its reviewer stopped at a usage limit. The root agent narrowed the retry and unknown-checkout wording to match the implementation and documented Git hook/filter side effects.
