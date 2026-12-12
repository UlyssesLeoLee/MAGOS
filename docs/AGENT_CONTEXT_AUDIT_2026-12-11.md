# MAGOS context audit — 2026-12-11

- Root `AGENTS.md` is already a minimal entrypoint (about 310 bytes).
- `GEMINI.md` is a host-specific adapter and includes important explicit-invocation and approval boundaries; it is not a duplicate of root AGENTS.
- The root `SKILL.md` and `directory/magos/SKILL.md` intentionally target different host surfaces. The root skill covers the broader Codex/Hermes/Claude multi-host command surface; the packaged Claude plugin skill has a narrower command set and different guard assumptions. Their differing content must not be overwritten by blind synchronization.
- Skill and reference files are loaded on demand. Large `references/commands.md` and `references/lane-split.md` are not part of the default repository context.
- No context reduction was made because the potential savings must first be measured against safety and task quality.

The controlled A/B/C protocol is in `docs/agent-context-ablation.md`. It requires 27 isolated runs across three task classes and explicitly prohibits running write-intent arms against live user repositories.
