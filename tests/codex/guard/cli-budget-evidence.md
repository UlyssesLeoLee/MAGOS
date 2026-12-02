# MAGOS 1.1.4 lane creation evidence

This is a test-worktree record, not evidence of installation or release. The worktree began at `5e4ca69daa5809b8ed1c7a9eed2c88657d4eefd3`.

- A budget-only run of `py -3 -m pytest -q --tb=short tests/codex/guard/test_cli_budget.py` passed 6 tests before the later lane-creation changes.
- A read-only candidate `check --budget-seconds 180` against the Star team-lane manifest returned `allow` with no conflicts; it did not register the lane. The result included `REMOTE_AS_OF_LAST_FETCH` and `NOT_ARMED` warnings.
- An intermediate run of the budget and MCP-list regression tests passed 15 tests before the later cancellation, target freshness and path validation changes.
- A subsequent run of 23 selected cases produced 22 passes and one failure: the post-checkout error simulation compared Windows paths without normalizing separators, so it did not inject the intended error. The assertion was corrected and that test passed in a focused rerun.
- That focused rerun produced five passes and one failure in backstop test setup: `arm` exhausted its default 18-second Git budget before the one-click operation ran. The test fixture now gives that disposable test repository's setup a longer budget; the guard's ordinary `arm` deadline is unchanged. A focused rerun then passed both the armed Git-backstop test and the cancellation-after-registration test (`2 passed in 199.15s`).
- Four existing MCP approval tests produced three passes and one setup failure: the `never`-policy case timed out while constructing its conflict using the unchanged default 18-second budget, before reaching the approval assertion. A separate attempt encountered the same setup timeout. After extending only that test fixture's setup budget, its approval assertion passed (`1 passed in 46.59s`); the production default remains unchanged.
- Seven focused tests for MCP cancellation, blocked prompts and text sanitization, missing prompts, unknown claims, path validation, hook/filter disclosure and lock deadlines passed (`7 passed in 0.12s`).
- CypherGraph Guardian passed for the three modified source/test files; the stamp must be refreshed after any later source edits.
- The code review CLI failed before running or sending code with `/root/.local/bin/coderabbit: Permission denied`; this is not a clean CodeRabbit review. A separate read-only review identified unknown-outcome reporting, cancellation, target freshness, prompt text and checkout side-effect issues, which were addressed in the candidate.

Release, actual Codex host UI behavior, the full cross-platform suite and CI remain unverified until their own evidence is recorded.
