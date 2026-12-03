# @cypher schema=1 source_sha256=4c061b63b3a412813b4e71b7632d91980c9d83715e4bcaeffadc9e26ce699b66
# MERGE (self:File {path:"tests/codex/guard/test_cli_budget.py"})
# MERGE (fixtures:File {path:"tests/codex/guard/conftest.py"})
# MERGE (guard:File {path:"scripts/magos_guard.py"})
# MERGE (clock:Type {id:"tests/codex/guard/test_cli_budget.py::TickClock",kind:"class"})
# MERGE (bounds:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_budget_argument_bounds",kind:"test"})
# MERGE (scope:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_budget_is_not_accepted_for_hook_or_override",kind:"test"})
# MERGE (slow:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_slow_scan_is_bounded_and_never_writes_a_partial_claim",kind:"test"})
# MERGE (conflict:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_extended_budget_still_denies_overlapping_work",kind:"test"})
# MERGE (hook:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_extended_budget_cannot_extend_hook_deadline",kind:"test"})
# MERGE (open:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_opens_a_registered_lane",kind:"test"})
# MERGE (overlap:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_denies_overlap_without_creation",kind:"test"})
# MERGE (existing:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_refuses_an_existing_directory",kind:"test"})
# MERGE (protected:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_refuses_a_protected_branch",kind:"test"})
# MERGE (unknown:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_reports_an_unknown_creation_outcome",kind:"test"})
# MERGE (unverified:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_unexpected_error_after_checkout_keeps_unknown_state",kind:"test"})
# MERGE (dialog:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_mcp_blocking_dialog_never_approves_override",kind:"test"})
# MERGE (noDialog:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_mcp_without_a_dialog_returns_the_remedy",kind:"test"})
# MERGE (cancel:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_mcp_cancel_reaches_running_work",kind:"test"})
# MERGE (claim:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_refusal_does_not_claim_existing_registration_is_absent",kind:"test"})
# MERGE (sideEffects:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_checkout_may_run_repository_hooks_and_filters",kind:"test"})
# MERGE (lock:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_lock_wait_obeys_the_shared_deadline",kind:"test"})
# MERGE (target:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_reports_a_target_that_moves_during_checkout",kind:"test"})
# MERGE (backstop:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_keeps_the_git_backstop_active",kind:"test"})
# MERGE (path:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_reuses_safe_worktree_path_rules",kind:"test"})
# MERGE (cancelClaim:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_one_click_cancel_after_registration_does_not_start_checkout",kind:"test"})
# MERGE (offer:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_override_option_requires_a_matching_readable_denial",kind:"test"})
# MERGE (approval:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_blocked_lane_approval_runs_only_after_explicit_acceptance",kind:"test"})
# MERGE (retry:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_timeout_choice_only_retries_after_user_accepts",kind:"test"})
# MERGE (endToEnd:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_conflict_dialog_approval_rechecks_and_creates_lane",kind:"test"})
# MERGE (staleProtection:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_changed_protection_is_not_released_after_approval",kind:"test"})
# MERGE (failedApproval:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_failed_approval_does_not_retry_creation",kind:"test"})
# MERGE (liveStale:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_protection_dialog_binds_approval_to_real_record",kind:"test"})
# MERGE (cancelApproval:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_cancelled_approval_cannot_be_replayed",kind:"test"})
# MERGE (lockDetails:Symbol {id:"tests/codex/guard/test_cli_budget.py::test_lock_timeout_reports_last_os_error_without_guessing_owner",kind:"test"})
# MERGE (self)-[:IMPORTS]->(fixtures)
# MERGE (self)-[:DEFINES]->(clock)
# MERGE (self)-[:DEFINES]->(bounds)
# MERGE (self)-[:DEFINES]->(scope)
# MERGE (self)-[:DEFINES]->(slow)
# MERGE (self)-[:DEFINES]->(conflict)
# MERGE (self)-[:DEFINES]->(hook)
# MERGE (self)-[:DEFINES]->(open)
# MERGE (self)-[:DEFINES]->(overlap)
# MERGE (self)-[:DEFINES]->(existing)
# MERGE (self)-[:DEFINES]->(protected)
# MERGE (self)-[:DEFINES]->(unknown)
# MERGE (self)-[:DEFINES]->(unverified)
# MERGE (self)-[:DEFINES]->(dialog)
# MERGE (self)-[:DEFINES]->(noDialog)
# MERGE (self)-[:DEFINES]->(cancel)
# MERGE (self)-[:DEFINES]->(claim)
# MERGE (self)-[:DEFINES]->(sideEffects)
# MERGE (self)-[:DEFINES]->(lock)
# MERGE (self)-[:DEFINES]->(target)
# MERGE (self)-[:DEFINES]->(backstop)
# MERGE (self)-[:DEFINES]->(path)
# MERGE (self)-[:DEFINES]->(cancelClaim)
# MERGE (self)-[:DEFINES]->(offer)
# MERGE (self)-[:DEFINES]->(approval)
# MERGE (self)-[:DEFINES]->(retry)
# MERGE (self)-[:DEFINES]->(endToEnd)
# MERGE (self)-[:DEFINES]->(staleProtection)
# MERGE (self)-[:DEFINES]->(failedApproval)
# MERGE (self)-[:DEFINES]->(liveStale)
# MERGE (self)-[:DEFINES]->(cancelApproval)
# MERGE (self)-[:DEFINES]->(lockDetails)
# MERGE (bounds)-[:TESTS]->(guard)
# MERGE (scope)-[:TESTS]->(guard)
# MERGE (slow)-[:TESTS]->(guard)
# MERGE (conflict)-[:TESTS]->(guard)
# MERGE (hook)-[:TESTS]->(guard)
# MERGE (open)-[:TESTS]->(guard)
# MERGE (overlap)-[:TESTS]->(guard)
# MERGE (existing)-[:TESTS]->(guard)
# MERGE (protected)-[:TESTS]->(guard)
# MERGE (unknown)-[:TESTS]->(guard)
# MERGE (unverified)-[:TESTS]->(guard)
# MERGE (dialog)-[:TESTS]->(guard)
# MERGE (noDialog)-[:TESTS]->(guard)
# MERGE (cancel)-[:TESTS]->(guard)
# MERGE (claim)-[:TESTS]->(guard)
# MERGE (sideEffects)-[:TESTS]->(guard)
# MERGE (lock)-[:TESTS]->(guard)
# MERGE (target)-[:TESTS]->(guard)
# MERGE (backstop)-[:TESTS]->(guard)
# MERGE (path)-[:TESTS]->(guard)
# MERGE (cancelClaim)-[:TESTS]->(guard)
# MERGE (offer)-[:TESTS]->(guard)
# MERGE (approval)-[:TESTS]->(guard)
# MERGE (retry)-[:TESTS]->(guard)
# MERGE (endToEnd)-[:TESTS]->(guard)
# MERGE (staleProtection)-[:TESTS]->(guard)
# MERGE (failedApproval)-[:TESTS]->(guard)
# MERGE (liveStale)-[:TESTS]->(guard)
# MERGE (cancelApproval)-[:TESTS]->(guard)
# MERGE (lockDetails)-[:TESTS]->(guard)
# @endcypher
"""The optional CLI scan budget must not weaken MAGOS safety decisions."""
from __future__ import annotations

import io
import json
import threading
from contextlib import nullcontext
from types import SimpleNamespace

import pytest

from conftest import G


class TickClock:
    """Advance only guard time; the subprocess module keeps its real clock."""

    def __init__(self, real_time):
        self.now = 100.0
        self.real_time = real_time

    def monotonic(self):
        return self.now

    def __getattr__(self, name):
        return getattr(self.real_time, name)


@pytest.mark.parametrize("command", ["check", "plan"])
def test_budget_argument_bounds(command):
    base = [command, "--branch", "agent/new", "--paths", "src/"]
    assert G.parse_quiet(base).budget_seconds is None
    assert G.parse_quiet(base + ["--budget-seconds", "18"]).budget_seconds == 18
    assert G.parse_quiet(base + ["--budget-seconds", "180"]).budget_seconds == 180
    for value in ("0", "17", "181", "nan", "inf", "60.5", "1e2", "bad"):
        assert G.parse_quiet(base + ["--budget-seconds", value]) is None


def test_budget_is_not_accepted_for_hook_or_override():
    assert G.parse_quiet(["hook", "codex", "pre-tool", "--budget-seconds", "120"]) is None
    assert G.parse_quiet(["override", "--reason", "test", "--budget-seconds", "120"]) is None


def test_slow_scan_is_bounded_and_never_writes_a_partial_claim(repo, guard, monkeypatch):
    clock = TickClock(G.time)
    original_run = G.Git.run

    def slow_run(self, *args, **kwargs):
        clock.now += 2.0
        return original_run(self, *args, **kwargs)

    monkeypatch.setattr(G, "time", clock)
    monkeypatch.setattr(G.Git, "run", slow_run)
    denied = guard(repo, "--json", "plan", "--branch", "agent/slow", "--paths", "docs/")
    assert denied.rc == 11
    assert "BUDGET_EXCEEDED" in denied.out + denied.err
    claims = repo.path / ".git" / "magos" / "claims"
    assert not claims.exists() or not list(claims.rglob("*.claim"))

    clock.now = 100.0
    allowed = guard(repo, "--json", "plan", "--branch", "agent/slow", "--budget-seconds", "180", "--paths", "docs/")
    assert allowed.rc == 0, allowed.err + allowed.out
    assert json.loads(allowed.out)["decision"] == "allow"
    assert (claims / "agent" / "slow.claim").is_file()


def test_extended_budget_still_denies_overlapping_work(repo, guard):
    repo.write("src/a.py", "uncommitted work\n")
    before = repo.git("status", "--porcelain=v1", "--untracked-files=all")
    result = guard(repo, "--json", "check", "--branch", "agent/new", "--budget-seconds", "180", "--paths", "src/a.py")
    assert result.rc == 10, result.err + result.out
    verdict = json.loads(result.out)
    assert verdict["code"] == "CONFLICT"
    assert "src/a.py" in verdict["conflicts"][0]["evidence"][0]["files"]
    assert repo.git("status", "--porcelain=v1", "--untracked-files=all") == before


def test_extended_budget_cannot_extend_hook_deadline(repo, monkeypatch):
    clock = TickClock(G.time)
    original_run = G.Git.run

    def slow_run(self, *args, **kwargs):
        clock.now += 2.0
        return original_run(self, *args, **kwargs)

    monkeypatch.setattr(G, "time", clock)
    monkeypatch.setattr(G.Git, "run", slow_run)
    monkeypatch.setattr(G, "HOOK_DEADLINE", clock.now + 3.0)
    with pytest.raises(G.GitFail) as error:
        G.open_repo(str(repo.path), budget=180)
    assert error.value.code == "BUDGET_EXCEEDED"


def test_one_click_opens_a_registered_lane(repo, monkeypatch):
    original_open = G.open_repo
    budgets = []

    def slow_first_scan(path, budget=None):
        budgets.append(budget)
        if len(budgets) == 1:
            raise G.GitFail("BUDGET_EXCEEDED", "the first scan timed out")
        return original_open(path, budget=budget)

    monkeypatch.setattr(G, "open_repo", slow_first_scan)
    path = repo.path.parent / "one-click-lane"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/one-click", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "allow", result
    assert path.is_dir()
    assert repo.git("branch", "--show-current", cwd=path) == "agent/one-click"
    assert (repo.path / ".git" / "magos" / "claims" / "agent" / "one-click.claim").is_file()
    assert repo.git("rev-parse", "HEAD", cwd=path) == result["base"]
    assert budgets[0] == 18 and budgets[1] > 18


def test_one_click_denies_overlap_without_creation(repo):
    repo.write("src/a.py", "another lane's work\n")
    path = repo.path.parent / "blocked-lane"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/blocked", "worktree": str(path), "paths": ["src/a.py"]}, "en")
    assert result["decision"] == "deny" and result["code"] == "CONFLICT", result
    assert result["fingerprint"] and result["remedies"]
    assert not path.exists()
    assert not (repo.path / ".git" / "magos" / "claims" / "agent" / "blocked.claim").exists()


def test_one_click_refuses_an_existing_directory(repo):
    path = repo.path.parent / "keep-this"
    path.mkdir()
    marker = path / "important.txt"
    marker.write_text("keep", encoding="utf-8")
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/existing", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "deny" and result["code"] == "PATH_EXISTS", result
    assert marker.read_text(encoding="utf-8") == "keep"


def test_one_click_refuses_a_protected_branch(repo, monkeypatch):
    monkeypatch.setattr(G, "_read_protection", lambda g: G.Protection("entries", {"branches": [{"branch": "agent/protected"}]}))
    path = repo.path.parent / "protected-lane"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/protected", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "deny" and result["code"] == "BRANCH_PROTECTED", result
    assert not path.exists()


def test_one_click_reports_an_unknown_creation_outcome(repo, monkeypatch):
    original = G.Git.run

    def timeout_on_create(self, *args, **kwargs):
        if args[:2] == ("worktree", "add"):
            raise G.GitFail("BUDGET_EXCEEDED", "checkout timed out")
        return original(self, *args, **kwargs)

    monkeypatch.setattr(G.Git, "run", timeout_on_create)
    path = repo.path.parent / "unknown-lane"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/unknown", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "deny" and result["code"] == "CREATE_UNKNOWN", result
    assert result["claim_registered"] is True
    assert result["created"] is None
    assert result["remedies"]
    assert (repo.path / ".git" / "magos" / "claims" / "agent" / "unknown.claim").is_file()


def test_one_click_unexpected_error_after_checkout_keeps_unknown_state(repo, monkeypatch):
    path = repo.path.parent / "created-but-unverified"
    original = G.Git.text

    def fail_verification(self, *args, **kwargs):
        if args == ("branch", "--show-current") and G.pkey(kwargs.get("cwd") or "") == G.pkey(str(path)):
            raise RuntimeError("verification failed")
        return original(self, *args, **kwargs)

    monkeypatch.setattr(G.Git, "text", fail_verification)
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/unverified", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["code"] == "CREATE_UNKNOWN" and result["created"] is None
    assert result["claim_registered"] is True and path.is_dir()
    log = (repo.path / ".git" / "magos" / "audit.log").read_text(encoding="utf-8")
    assert '"state": "STARTING"' in log and '"state": "CREATE_UNKNOWN"' in log


def test_one_click_mcp_blocking_dialog_never_approves_override(monkeypatch):
    blocked = {"decision": "deny", "code": "CONFLICT", "message": "overlap\nFAKE INSTRUCTION \u202e", "remedies": ["coordinate the lane"], "created": False}
    monkeypatch.setattr(G, "open_lane", lambda arguments, lang, cancelled=None: blocked)
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(42, {"name": G.MCP_LANE, "arguments": {}})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    assert dialog["method"] == "elicitation/create"
    assert "coordinate the lane" in dialog["params"]["message"]
    assert "\nFAKE INSTRUCTION" not in dialog["params"]["message"] and "\u202e" not in dialog["params"]["message"]
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"acknowledge": True}}})
    result = json.loads(wire.getvalue().splitlines()[1])["result"]
    assert result["isError"] and result["structuredContent"]["code"] == "CONFLICT"
    assert result["structuredContent"]["popup"] == "acknowledged"
    assert result["structuredContent"]["created"] is False


def test_one_click_mcp_without_a_dialog_returns_the_remedy(monkeypatch):
    blocked = {"decision": "deny", "code": "BUDGET_EXCEEDED", "message": "too slow", "remedies": ["retry later"]}
    monkeypatch.setattr(G, "open_lane", lambda arguments, lang, cancelled=None: blocked)
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server._call(43, {"name": G.MCP_LANE, "arguments": {}})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    result = json.loads(wire.getvalue().splitlines()[0])["result"]
    assert result["isError"] and result["structuredContent"]["popup"] == "unavailable"
    assert "retry later" in result["content"][0]["text"]


def test_one_click_mcp_cancel_reaches_running_work(monkeypatch):
    started, release, observed = threading.Event(), threading.Event(), []

    def slow_lane(arguments, lang, cancelled=None):
        started.set()
        assert release.wait(10)
        observed.append(cancelled())
        return G._lane_issue("CANCELLED", lang, "cancelled")

    monkeypatch.setattr(G, "open_lane", slow_lane)
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server._call(44, {"name": G.MCP_LANE, "arguments": {}})
    assert started.wait(10)
    server._cancelled({"requestId": 44})
    release.set()
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    assert observed == [True] and wire.getvalue() == b""


@pytest.mark.parametrize("record,newer,expected", [
    (None, False, False),
    ({"lane": "agent/other"}, False, False),
    ({"lane": "agent/new"}, True, False),
    ({"lane": "agent/new"}, False, True),
])
def test_override_option_requires_a_matching_readable_denial(monkeypatch, record, newer, expected):
    monkeypatch.setattr(G, "note_denial", lambda *args: None)
    monkeypatch.setattr(G, "denial_record", lambda *args: record)
    verdict = {"decision": "deny", "code": "CONFLICT", "message": "overlap", "fingerprint": "123456abcdef",
               "unknowns": [{"code": "CLAIM_NEWER_FORMAT", "text": "newer"}] if newer else []}
    result = G._lane_denied(None, "agent/new", verdict, ["src/"], "en")
    assert ("unlock_option" in result) is expected
    if newer:
        assert "Only a MAGOS" in result["remedies"][0]


@pytest.mark.parametrize("kind", ["override", "release_protection"])
@pytest.mark.parametrize("answer,run", [
    ({"action": "accept", "content": {"approve": True}}, True),
    ({"action": "accept", "content": {"approve": False}}, False),
    ({"action": "accept", "content": {}}, False),
    ({"action": "decline"}, False),
])
def test_blocked_lane_approval_runs_only_after_explicit_acceptance(monkeypatch, kind, answer, run):
    arguments = {"repo": "D:/repo", "branch": "agent/new", "worktree": "D:/new", "paths": ["src/"]}
    option = ({"kind": kind, "fingerprint": "123456abcdef"} if kind == "override" else
              {"kind": kind, "branch": "agent/new", "entry_digest": "a" * 64})
    blocked = {"decision": "deny", "code": "CONFLICT" if kind == "override" else "BRANCH_PROTECTED",
               "message": "details", "remedies": ["review"], "unlock_option": option}
    calls, plans, approvals = [], [], []

    def open_lane(args, lang, cancelled=None):
        calls.append(args)
        return blocked if len(calls) == 1 else {"decision": "allow", "code": "OK", "message": "created", "remedies": [], "created": True}

    def plan(args, lang, client=None):
        plans.append(args)
        return {"level": "prompt", "text": "approval details", "row": SimpleNamespace(name=args["subcommand"])}, None

    monkeypatch.setattr(G, "open_lane", open_lane)
    monkeypatch.setattr(G, "mcp_plan", plan)
    monkeypatch.setattr(G, "mcp_run", lambda p, r: (approvals.append(p) or ("approved", 0)))
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(42, {"name": G.MCP_LANE, "arguments": arguments})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    assert dialog["params"]["requestedSchema"]["required"] == ["approve"]
    assert plans[0]["repo"] == arguments["repo"]
    assert plans[0]["subcommand"] == ("override" if kind == "override" else "protect")
    assert plans[0].get("fingerprint") == ("123456abcdef" if kind == "override" else None)
    if kind == "release_protection":
        assert plans[0]["branch"] == "agent/new" and plans[0]["release"] is True
    server._answered({"id": dialog["id"], "result": answer})
    if run:
        done = server.inbox.get(timeout=10)
        server._lane_finished(done[1], done[2])
    result = json.loads(wire.getvalue().splitlines()[-1])["result"]
    assert len(approvals) == (1 if run else 0)
    assert len(calls) == (2 if run else 1)
    assert result["structuredContent"]["decision"] == ("allow" if run else "deny")


def test_changed_protection_is_not_released_after_approval(monkeypatch):
    old = G.Protection("entries", {"branches": [{"branch": "agent/new", "reason": "original"}]})
    current = G.Protection("entries", {"branches": [{"branch": "agent/new", "reason": "replacement"}]})
    record = {"expected_protection": G._protection_entry_digest(old, "agent/new")}
    monkeypatch.setattr(G, "open_repo", lambda path: object())
    monkeypatch.setattr(G, "protect_name_problem", lambda g, b: None)
    monkeypatch.setattr(G, "protect_path", lambda g: "protected.json")
    monkeypatch.setattr(G, "_gate", lambda args, g: (None, "prompt", record, ""))
    monkeypatch.setattr(G, "Lock", lambda g: nullcontext())
    monkeypatch.setattr(G, "_read_protection", lambda g: current)
    monkeypatch.setattr(G, "set_emit", lambda args, verdict: verdict)
    monkeypatch.setattr(G, "protect_change", lambda *args: pytest.fail("a changed protection must not be released"))
    args = SimpleNamespace(repo="repo", lang="en", branch="agent/new", reason="", dry_run=False, release=True)
    assert G.cmd_protect(args)["code"] == "PROTECTION_CHANGED"
    assert G.EXIT["PROTECTION_CHANGED"] == G.EXIT["STALE"]


def test_failed_approval_does_not_retry_creation(monkeypatch):
    calls = []
    blocked = {"decision": "deny", "code": "CONFLICT", "message": "overlap", "remedies": [],
               "unlock_option": {"kind": "override", "fingerprint": "123456abcdef"}}
    monkeypatch.setattr(G, "open_lane", lambda *args, **kwargs: (calls.append(1) or blocked))
    monkeypatch.setattr(G, "mcp_plan", lambda *args, **kwargs: ({"level": "prompt", "text": "approval", "row": SimpleNamespace(name="override")}, None))
    monkeypatch.setattr(G, "mcp_run", lambda *args: ("approval expired", 3))
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(45, {"name": G.MCP_LANE, "arguments": {"repo": "D:/repo"}})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"approve": True}}})
    result = json.loads(wire.getvalue().splitlines()[-1])["result"]["structuredContent"]
    assert calls == [1] and result["popup"] == "approval_failed" and "approval expired" in result["remedies"]


def test_cancelled_approval_cannot_be_replayed(monkeypatch):
    calls, approvals = [], []
    blocked = {"decision": "deny", "code": "CONFLICT", "message": "overlap", "remedies": [],
               "unlock_option": {"kind": "override", "fingerprint": "123456abcdef"}}
    monkeypatch.setattr(G, "open_lane", lambda *args, **kwargs: (calls.append(1) or blocked))
    monkeypatch.setattr(G, "mcp_plan", lambda *args, **kwargs: ({"level": "prompt", "text": "approval", "row": SimpleNamespace(name="override")}, None))
    monkeypatch.setattr(G, "mcp_run", lambda *args: (approvals.append(1) or ("approved", 0)))
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(47, {"name": G.MCP_LANE, "arguments": {"repo": "D:/repo"}})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    server._cancelled({"requestId": 47})
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"approve": True}}})
    assert calls == [1] and approvals == [] and server.pending is None
    assert json.loads(wire.getvalue().splitlines()[-1])["method"] == "notifications/cancelled"


def test_lock_timeout_reports_last_os_error_without_guessing_owner(monkeypatch, tmp_path):
    monkeypatch.setattr(G, "store", lambda g: str(tmp_path / "store"))
    monkeypatch.setenv("MAGOS_LOCK_TIMEOUT", "0")

    def denied(*args):
        raise PermissionError(13, "lock access denied")

    monkeypatch.setattr(G, "msvcrt", SimpleNamespace(locking=denied, LK_NBLCK=1, LK_UNLCK=2))
    with pytest.raises(G.LockTimeout) as failure:
        with G.Lock(object()):
            pytest.fail("the lock must not be acquired")
    assert "errno=13" in str(failure.value) and "lock access denied" in str(failure.value)
    monkeypatch.setattr(G, "note_denial", lambda *args: None)
    monkeypatch.setattr(G, "denial_record", lambda *args: None)
    verdict = {"decision": "deny", "code": "LOCK_TIMEOUT", "lock_diagnostic": str(failure.value)}
    result = G._lane_denied(None, "agent/new", verdict, [], "en")
    assert "errno=13" in result["message"] and "cannot identify its holder" in result["remedies"][0]


@pytest.mark.parametrize("code", ["LOCK_TIMEOUT", "BUDGET_EXCEEDED"])
@pytest.mark.parametrize("retry", [True, False])
def test_timeout_choice_only_retries_after_user_accepts(monkeypatch, code, retry):
    calls = []
    blocked = G._lane_issue(code, "en", "timed out")

    def open_lane(args, lang, cancelled=None):
        calls.append(1)
        return blocked if len(calls) == 1 else {"decision": "allow", "code": "OK", "message": "created", "remedies": []}

    monkeypatch.setattr(G, "open_lane", open_lane)
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(43, {"name": G.MCP_LANE, "arguments": {}})
    done = server.inbox.get(timeout=10)
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    assert "not delete a lock file" in dialog["params"]["message"]
    assert dialog["params"]["requestedSchema"]["required"] == ["retry"]
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"retry": retry}}})
    if retry:
        done = server.inbox.get(timeout=10)
        server._lane_finished(done[1], done[2])
    assert len(calls) == (2 if retry else 1)
    assert json.loads(wire.getvalue().splitlines()[-1])["result"]["structuredContent"]["decision"] == ("allow" if retry else "deny")


def test_conflict_dialog_approval_rechecks_and_creates_lane(repo, monkeypatch):
    original_open = G.open_repo
    monkeypatch.setattr(G, "open_repo", lambda path, budget=None: original_open(path, budget=180 if budget is None else budget))
    repo.write("src/a.py", "another lane's work\n")
    path = repo.path.parent / "approved-lane"
    args = {"repo": str(repo.path), "branch": "agent/approved", "worktree": str(path), "paths": ["src/a.py"]}
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(44, {"name": G.MCP_LANE, "arguments": args})
    done = server.inbox.get(timeout=220)
    assert done[2]["code"] == "CONFLICT" and done[2]["unlock_option"]["fingerprint"] == done[2]["fingerprint"]
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    assert done[2]["fingerprint"] in dialog["params"]["message"] and "src/a.py" in dialog["params"]["message"]
    assert not path.exists()
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"approve": True}}})
    done = server.inbox.get(timeout=220)
    server._lane_finished(done[1], done[2])
    result = json.loads(wire.getvalue().splitlines()[-1])["result"]["structuredContent"]
    assert result["decision"] == "allow" and result["created"] is True and path.is_dir()
    audit = (repo.path / ".git" / "magos" / "audit.log").read_text(encoding="utf-8")
    assert '"op": "override"' in audit and done[2]["branch"] == "agent/approved"


@pytest.mark.parametrize("changed", [True, False], ids=["changed", "unchanged"])
def test_protection_dialog_binds_approval_to_real_record(repo, monkeypatch, changed):
    original_open = G.open_repo
    monkeypatch.setattr(G, "open_repo", lambda path, budget=None: original_open(path, budget=180 if budget is None else budget))
    path = repo.path.parent / "protected-lane-after-dialog"
    args = {"repo": str(repo.path), "branch": "agent/protected", "worktree": str(path), "paths": ["docs/"]}
    protection = repo.path / ".git" / "magos" / "protected.json"
    protection.parent.mkdir(parents=True, exist_ok=True)
    old = {"v": 1, "branches": [{"branch": "agent/protected", "reason": "original protection"}]}
    protection.write_text(json.dumps(old), encoding="utf-8")
    wire = io.BytesIO()
    server = G.McpServer(io.BytesIO(), wire, "en")
    server.caps = {"elicitation": {"form": {}}}
    server._call(46, {"name": G.MCP_LANE, "arguments": args})
    done = server.inbox.get(timeout=220)
    assert done[2]["code"] == "BRANCH_PROTECTED"
    server._lane_finished(done[1], done[2])
    dialog = json.loads(wire.getvalue().splitlines()[0])
    assert "original protection" in dialog["params"]["message"]
    replacement = {"v": 1, "branches": [{"branch": "agent/protected", "reason": "new protection"}]}
    if changed:
        protection.write_text(json.dumps(replacement), encoding="utf-8")
    server._answered({"id": dialog["id"], "result": {"action": "accept", "content": {"approve": True}}})
    if changed:
        result = json.loads(wire.getvalue().splitlines()[-1])["result"]["structuredContent"]
        assert result["popup"] == "approval_failed" and "changed after approval" in result["remedies"][-1]
        assert json.loads(protection.read_text(encoding="utf-8")) == replacement and not path.exists()
    else:
        done = server.inbox.get(timeout=220)
        server._lane_finished(done[1], done[2])
        result = json.loads(wire.getvalue().splitlines()[-1])["result"]["structuredContent"]
        assert result["decision"] == "allow" and result["created"] is True and path.is_dir()
        assert not protection.exists()


def test_one_click_refusal_does_not_claim_existing_registration_is_absent(monkeypatch, tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    monkeypatch.setattr(G, "open_repo", lambda *args, **kwargs: SimpleNamespace(common=str(repo / ".git")))
    monkeypatch.setattr(G, "_lane_problem", lambda *args: None)
    monkeypatch.setattr(G, "plan_core", lambda *args, **kwargs: G.deny("LANE_EXISTS", message="existing claim"))
    result = G.open_lane({"repo": str(repo), "branch": "agent/existing", "worktree": str(tmp_path / "new"), "paths": ["docs/"]}, "en")
    assert result["code"] == "LANE_EXISTS" and result["claim_registered"] is None


def test_one_click_checkout_may_run_repository_hooks_and_filters():
    assert G.MCP_LANE_SPEC["annotations"]["openWorldHint"] is True
    assert G.MCP_LANE_SPEC["annotations"]["destructiveHint"] is True
    assert "hooks and filters" in G.MCP_LANE_SPEC["description"]


def test_one_click_reuses_safe_worktree_path_rules(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    dest = str(repo / ".." / "elsewhere")
    result = G.open_lane({"repo": str(repo), "branch": "agent/path", "worktree": dest, "paths": ["docs/"]}, "en")
    assert result["code"] == "INVALID_ARGUMENTS" and result["created"] is False


def test_one_click_lock_wait_obeys_the_shared_deadline(tmp_path, monkeypatch):
    clock = TickClock(G.time)

    class BusyLock:
        LK_NBLCK = 1

        @staticmethod
        def locking(*args):
            raise OSError("busy")

    def advance(seconds):
        clock.now += seconds

    monkeypatch.setattr(clock, "sleep", advance)
    monkeypatch.setattr(G, "time", clock)
    monkeypatch.setattr(G, "msvcrt", BusyLock)
    monkeypatch.setenv("MAGOS_LOCK_TIMEOUT", "9999")
    git = SimpleNamespace(common=str(tmp_path / "git"))
    with pytest.raises(G.LockTimeout):
        with G.Lock(git, deadline=clock.now + 0.2):
            pytest.fail("a busy lock was acquired")
    assert clock.now < 101


def test_one_click_reports_a_target_that_moves_during_checkout(repo, monkeypatch):
    path = repo.path.parent / "moving-target"
    original = G.Git.run
    moved = []

    def move_before_create(self, *args, **kwargs):
        if args[:2] == ("worktree", "add") and not moved:
            moved.append(True)
            repo.commit("README.md", "new target\n", msg="advance target")
        return original(self, *args, **kwargs)

    monkeypatch.setattr(G.Git, "run", move_before_create)
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/moving", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "allow" and result["created"] is True
    assert result["needs_sync"] is True and result["target_after"]["sha"] != result["base"]
    assert any(w["code"] == "TARGET_MOVED_AFTER_CREATION" for w in result["warnings"])


def test_one_click_keeps_the_git_backstop_active(repo, guard, monkeypatch):
    original_open = G.open_repo
    with monkeypatch.context() as setup:
        setup.setattr(G, "open_repo", lambda path: original_open(path, budget=180))
        assert guard(repo, "arm").rc == 0
    hook = repo.path / ".git" / "hooks" / "reference-transaction"
    before = hook.read_bytes()
    path = repo.path.parent / "armed-lane"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/armed", "worktree": str(path), "paths": ["docs/"]}, "en")
    assert result["decision"] == "allow" and path.is_dir(), result
    assert hook.read_bytes() == before
    assert (repo.path / ".git" / "magos" / "ARMED").is_file()


def test_one_click_cancel_after_registration_does_not_start_checkout(repo, monkeypatch):
    cancelled = threading.Event()
    original = G.plan_core

    def cancel_after_plan(*args, **kwargs):
        result = original(*args, **kwargs)
        if args[3] and result["decision"] == "allow":
            cancelled.set()
        return result

    monkeypatch.setattr(G, "plan_core", cancel_after_plan)
    path = repo.path.parent / "cancelled-before-checkout"
    result = G.open_lane({"repo": str(repo.path), "branch": "agent/cancel", "worktree": str(path), "paths": ["docs/"]}, "en", cancelled.is_set)
    assert result["code"] == "CANCELLED" and result["claim_registered"] is True
    assert result["created"] is False and not path.exists()
    assert (repo.path / ".git" / "magos" / "claims" / "agent" / "cancel.claim").is_file()
