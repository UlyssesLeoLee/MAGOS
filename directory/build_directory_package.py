import shutil, pathlib, re, sys
SRC = pathlib.Path(__file__).resolve().parent.parent
OUT = SRC / "directory" / "magos"
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
KEEP = ["recon", "analyze", "recommend", "integrate", "cleanup", "converge", "sweep"]
NAMES = {"recon": "GitRecon", "analyze": "GitAnalyze", "recommend": "GitRecommend", "integrate": "GitIntegrate", "cleanup": "GitCleanup", "converge": "GitConverge", "sweep": "GitSweep"}

def w(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")

def rd(rel):
    return (SRC / rel).read_text(encoding="utf-8")

# plugin manifest + icon + license
w(".claude-plugin/plugin.json", """{
  "name": "magos",
  "version": "1.1.4",
  "description": "Multi-Agent Git Orchestrator (MAGOS): the orchestrator skill and seven explicit Git commands (GitRecon, GitAnalyze, GitRecommend, GitIntegrate, GitCleanup, GitConverge, GitSweep) that inspect, plan, integrate, clean up and converge branches and worktrees for coding agents. Instructions only: no hooks, scripts or servers.",
  "author": {
    "name": "Ulysses Leo Lee"
  },
  "repository": "https://github.com/UlyssesLeoLee/MAGOS",
  "license": "Apache-2.0",
  "keywords": ["git", "worktree", "multi-agent", "branch", "merge"]
}
""")
shutil.copyfile(SRC / ".claude-plugin/icon.png", OUT / ".claude-plugin/icon.png")
shutil.copyfile(SRC / "LICENSE", OUT / "LICENSE")

# commands and skills
for k in KEEP:
    n = NAMES[k]
    (OUT / "commands").mkdir(parents=True, exist_ok=True); (OUT / f"skills/git-{k}").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC / f"commands/{n}.md", OUT / f"commands/{n}.md")
    shutil.copyfile(SRC / f"skills/git-{k}/SKILL.md", OUT / f"skills/git-{k}/SKILL.md")
orch = rd("skills/git-orchestrator/SKILL.md")
orch = orch.replace("(Git 2.36+ for the lane guard) ", "").replace("The nine explicit commands", "The seven explicit commands")
w("skills/git-orchestrator/SKILL.md", orch)

# root SKILL.md
lines = rd("SKILL.md").split("\n")
def chk(n, prefix):
    assert lines[n-1].startswith(prefix), (n, lines[n-1][:60])
drop = set()
repl = {}
chk(5, "compatibility:"); repl[5] = 'compatibility: "Requires Git 2.30+ or harness-native workspace isolation; intended for Agent Skills-compatible coding agents."'
for n, p in [(65, "| `/GitPlan`"), (66, "| `/GitProtect`"), (79, "| `/GitPlan"), (80, "| `/GitProtect"), (94, "- `/GitPlan`"), (95, "- `/GitPlan`"), (96, "- `/GitProtect`"), (204, "- plan the new lane's files first"), (238, "In Codex, when the plugin"), (352, "- delete a lane that holds")]:
    chk(n, p); drop.add(n)
chk(68, "All three hosts"); repl[68] = "Install the package as the Claude Code plugin `magos`: the commands appear as `/magos:GitRecon` and so on, and the skills under `skills/` load with the plugin. Plugin hosts never load this root file as a skill, so the plugin carries `skills/git-orchestrator`, an entry skill with this description that reads this file. See `references/commands.md` **Host Adapter Contract** for argument passing and file resolution."
chk(97, "- All nine commands"); repl[97] = lines[96].replace("All nine commands", "All seven commands")
chk(113, "10. **A lane's files"); repl[113] = "10. **A lane's files are planned before the lane exists.** Before creating a branch or worktree, list the files the lane will own and compare them with the open branches and worktrees; a lane that overlaps another is split or sequenced first. Existing lanes are never stopped."
chk(351, "- create a branch or worktree without"); repl[351] = "- bypass or edit repository safety configuration (`core.hooksPath`, `GIT_CONFIG_*`, `.git/hooks`) on your own: the user decides;"
chk(367, "For planning lane files"); repl[367] = lines[366].replace("For planning lane files and the creation guard, read `references/lane-split.md`. ", "")
out = []
for i, l in enumerate(lines, 1):
    if i in drop: continue
    out.append(repl.get(i, l))
w("SKILL.md", "\n".join(out))

# references
for r in ["reconnaissance", "branch-strategy", "decision-matrix", "handoff-and-state", "design-rationale"]:
    w(f"references/{r}.md", rd(f"references/{r}.md"))
cm = rd("references/commands.md").split("\n")
assert cm[644].startswith("## 8. GitPlan"), cm[644]
w("references/commands.md", "\n".join(cm[:644]).rstrip("\n") + "\n")
print("built")

# post-process references/commands.md and design-rationale.md (guard-free wording)
p = OUT / "references/commands.md"
L = p.read_text(encoding="utf-8").split("\n")
def sub(n, prefix, new):
    assert L[n-1].startswith(prefix), (n, L[n-1][:50])
    L[n-1] = new
def cut(n, old, new=""):
    assert old in L[n-1], (n, old)
    L[n-1] = L[n-1].replace(old, new)
assert L[6].startswith("The lane guard CLI")
L[6] = None
cut(11, "All nine commands", "All seven commands")
cut(13, "All nine commands", "All seven commands")
sub(33, "- Codex adapters", "- `git-integrate`, `git-cleanup`, `git-converge` and `git-sweep` refuse to write unless invoked explicitly.")
cut(34, ", `GitPlan` must not register a plan, create a branch or worktree, merge, or release a set (preview only), and `GitProtect` must not set or lift a protection (`--status` only).", ".")
cut(34, "`GitSweep` must not merge, delete, or push.", "and `GitSweep` must not merge, delete, or push.")
cut(64, "; when the lane guard is installed, add `magos_guard.py list` (open claims)")
cut(117, "; include the lane's guard manifest (`magos_guard.py list`) when the guard is installed")
cut(176, "; when the lane guard is installed, base lane advice on its open claims (`magos_guard.py list`)")
L[231] = None  # step 9 (guard release) removed
cut(372, ", or holds an open lane-guard claim (`magos_guard.py list`: `planned` or `active`)")
cut(410, " (where the lane guard is armed, register the branch first with `magos_guard.py plan`, see `references/lane-split.md`)")
cut(413, " (where the lane guard is armed, register the branch first with `magos_guard.py plan`)")
L = [x for x in L if x is not None]
p.write_text("\n".join(L), encoding="utf-8", newline="\n")
d = OUT / "references/design-rationale.md"
t = d.read_text(encoding="utf-8")
t = t.replace(", `plugin.yaml`, `SKILL.md` `metadata.version` and the lane guard's `GUARD_VERSION`)", " and `SKILL.md` `metadata.version`)")
d.write_text(t, encoding="utf-8", newline="\n")

# short README
w("README.md", """# MAGOS (Multi-Agent Git Orchestrator)

Instructions-only Claude Code plugin: an orchestrator skill plus seven explicit Git commands for branch and worktree
coordination between coding agents. It ships Markdown only: no hooks, scripts, servers or downloads.

| Command | Purpose |
|---|---|
| `/magos:GitRecon` | Read-only survey of branches, worktrees, HEAD, ahead/behind, dirty state and risks |
| `/magos:GitAnalyze` | Judge whether a branch or worktree is safe to merge, rebase, cherry-pick or delete |
| `/magos:GitRecommend` | Recommend the next Git or multi-agent step from the real repository state |
| `/magos:GitIntegrate` | Integrate a reviewed branch through the approval and freshness gates |
| `/magos:GitCleanup` | Preview, then remove merged or abandoned branches and worktrees |
| `/magos:GitConverge` | Merge finished lanes into one integration branch |
| `/magos:GitSweep` | Converge, then delete merged remote branches one at a time |

Write commands preview by default and act only when invoked explicitly with `--apply`. Every command accepts `--help` and `--lang <language>`.

The full MAGOS package (lane guard hook, MCP server, `/GitPlan`, `/GitProtect`) lives in the repository root:
https://github.com/UlyssesLeoLee/MAGOS

To add the lane guard to your own Claude Code settings, see `references/guard-setup.md`.

Licensed under Apache-2.0.
""")

# guard setup guide (instructions only; the guard itself stays in the GitHub repository)
w("references/guard-setup.md", """# Optional: the MAGOS lane guard

This plugin is instructions only. It ships no hooks, scripts or servers, so nothing here stops an agent from creating
an overlapping branch or worktree. The full MAGOS package adds that enforcement: the **lane guard**, a `PreToolUse` hook
that refuses to create a branch or worktree until its planned file manifest is registered and does not overlap another
lane's. It also adds `/GitPlan` and `/GitProtect`. The guard is not part of this plugin; you add it yourself.

## 1. Get the guard

Take the full package from https://github.com/UlyssesLeoLee/MAGOS and follow `references/installation.md` there.
The guard needs Python 3.9 or later and Git 2.36 or later. Read the scripts before you run them: they run on your
machine with your permissions.

## 2. Register the hook in your own Claude Code settings

Add this to `~/.claude/settings.json` (all repositories) or to a project's `.claude/settings.json`. Replace
`<GUARD_DIR>` with the folder where you put the full package.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "^EnterWorktree$",
        "hooks": [
          { "type": "command", "command": "sh \\"<GUARD_DIR>/hooks/run-guard\\" --strict hook claude pre-tool", "timeout": 25 }
        ]
      },
      {
        "matcher": "^(Bash|PowerShell|Monitor|Agent|Task|Workflow)$",
        "hooks": [
          { "type": "command", "command": "sh \\"<GUARD_DIR>/hooks/run-guard\\" hook claude pre-tool", "timeout": 25 }
        ]
      }
    ]
  }
}
```

The first entry blocks worktree creation when the guard cannot run (`--strict`); the second warns instead of blocking.
The upstream `hooks/hooks.json` carries a longer matcher that also covers MCP shell tools; copy it from there if you
need it.

## 3. Use it

Register a lane before creating it, as the guard's `plan` subcommand describes in the upstream
`references/lane-split.md`. Opt a repository out with `git config --local magos.guard off`.

## Without the guard

The commands in this plugin still work. Before you create a branch or worktree, list the files the lane will own and
compare them with the open branches and worktrees by hand (`git worktree list`, `git branch -vv`).
""")

print("post-processed")
t = d.read_text(encoding="utf-8")
t = t.replace(" in this file, `pressure-tests.md`, and the tests name", " in this file name")
d.write_text(t, encoding="utf-8", newline="\n")
