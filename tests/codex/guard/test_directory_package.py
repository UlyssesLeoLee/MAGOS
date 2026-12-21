"""The skills-only folder for the plugin directory: the build writes it under dist/, passes its checks, wires no hook
and keeps everything Claude reads under skills/."""
from __future__ import annotations

import importlib.util
import json
import pathlib
import re

import pytest

from conftest import ROOT

BUILD = ROOT / "directory" / "build_directory_package.py"


def load_build():
    spec = importlib.util.spec_from_file_location("build_directory_package", BUILD)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def files_under(root):
    return {path.relative_to(root).as_posix(): path.read_bytes() for path in root.rglob("*") if path.is_file()}


def build_into(tmp_path):
    build = load_build()
    built = tmp_path / "magos"
    built.mkdir()
    build.build(built)
    return build, built


def point_outputs_at(build, monkeypatch, root):
    """Send main()'s output and its staging folders into a temporary directory instead of the repository's dist/."""
    monkeypatch.setattr(build, "OUT_ROOT", root)
    monkeypatch.setattr(build, "OUT", root / "magos")
    monkeypatch.setattr(build, "NEW", root / "magos.new")
    monkeypatch.setattr(build, "OLD", root / "magos.old")


def test_the_build_output_passes_its_checks_and_is_deterministic(tmp_path):
    build, built = build_into(tmp_path)
    assert build.check_output(built) > 0  # raises BuildError when a check fails
    again = tmp_path / "again"
    again.mkdir()
    build.build(again)
    assert files_under(built) == files_under(again)


def test_the_build_writes_under_dist_which_is_not_tracked():
    build = load_build()
    assert build.OUT.is_relative_to(ROOT / "dist")
    assert "dist/" in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()


def test_the_built_folder_declares_no_hook_no_server_and_no_guard_guide(tmp_path):
    _, built = build_into(tmp_path)
    manifest = json.loads((built / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert "hooks" not in manifest and "mcpServers" not in manifest
    assert not list(built.rglob("guard-setup.md"))
    assert not list(built.rglob("hooks.json"))


def test_everything_claude_reads_is_a_skill_and_no_command_folder_ships(tmp_path):
    build, built = build_into(tmp_path)
    shipped = set(files_under(built))
    assert {rel for rel in shipped if not rel.startswith("skills/")} == build.TOP_LEVEL_FILES
    skills = sorted(path.parent.name for path in built.glob("skills/*/SKILL.md"))
    assert skills == sorted(["git-orchestrator"] + [f"git-{key}" for key in build.COMMANDS])
    for name in skills:
        text = (built / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nname: {name}\n")
        assert "../" not in text
    for key in ("integrate", "cleanup", "converge", "sweep"):
        assert "\ndisable-model-invocation: true\n" in (built / "skills" / f"git-{key}" / "SKILL.md").read_text(encoding="utf-8")
    recon = (built / "skills" / "git-recon" / "SKILL.md").read_text(encoding="utf-8")
    assert "Usage: `/magos:git-recon" in recon and "magos:git-orchestrator" in recon
    assert (built / "skills/git-orchestrator/references" / "commands.md").exists()


def test_a_hook_entry_in_a_shipped_file_fails_the_check(tmp_path):
    build, built = build_into(tmp_path)
    (built / "skills/git-orchestrator/references" / "extra.md").write_text(
        '```json\n{ "type": "command", "command": "sh run-guard hook" }\n```\n', encoding="utf-8")
    with pytest.raises(build.BuildError, match="hook wiring"):
        build.check_output(built)


@pytest.mark.parametrize("name, content, message", [
    ("notes.txt", "plain", "file type not accepted: notes.txt"),
    ("notes.md", "plain", "outside skills/: notes.md"),
    ("skills/git-orchestrator/references/stale.md", "see GitPlan here", "stale reference 'GitPlan'"),
    ("skills/git-orchestrator/references/dangling.md", "read references/nothere.md", "missing reference file: references/nothere.md"),
    ("skills/git-recon/up.md", "read ../../SKILL.md", "path that leaves its skill"),
])
def test_check_output_names_the_file_it_rejects(tmp_path, name, content, message):
    build, built = build_into(tmp_path)
    (built / name).write_text(content, encoding="utf-8")
    with pytest.raises(build.BuildError, match=re.escape(message)):
        build.check_output(built)


@pytest.mark.parametrize("limit, value, message", [
    ("MAX_FILES", 3, "files, over 3"),
    ("MAX_FILE_BYTES", 10, "over 10"),
    ("MAX_IMAGE_BYTES", 10, "image is"),
    ("MAX_TEXT_BYTES", 10, "text is"),
])
def test_check_output_enforces_each_size_and_count_limit(tmp_path, monkeypatch, limit, value, message):
    build, built = build_into(tmp_path)
    monkeypatch.setattr(build, limit, value)
    with pytest.raises(build.BuildError, match=re.escape(message)):
        build.check_output(built)


def test_the_anchor_helpers_fail_loudly_when_an_anchor_is_missing_or_ambiguous():
    build = load_build()
    with pytest.raises(build.BuildError, match="expected 1 occurrence"):
        build.edit("a a", "a", "b", where="x")
    with pytest.raises(build.BuildError, match="expected 1 line"):
        build.line_index(["x"], "y", "where")


def test_the_design_rationale_must_keep_its_host_prefix_paragraph(monkeypatch):
    build = load_build()
    original = build.read_source

    def without_the_paragraph(rel):
        text = original(rel)
        if rel == "references/design-rationale.md":
            text = "\n\n".join(p for p in text.split("\n\n") if not p.startswith("Some hosts show only a prefix."))
        return text

    monkeypatch.setattr(build, "read_source", without_the_paragraph)
    with pytest.raises(build.BuildError, match="host-prefix paragraph"):
        build.build_design_rationale()


def test_main_builds_and_then_replaces_the_previous_folder(tmp_path, monkeypatch, capsys):
    build = load_build()
    root = tmp_path / "dist" / "directory"
    point_outputs_at(build, monkeypatch, root)
    (root / "magos.new").mkdir(parents=True)  # a leftover from an interrupted build
    (root / "magos.new" / "stale.txt").write_text("left over", encoding="utf-8")
    build.main()
    assert (root / "magos" / "skills" / "git-orchestrator" / "SKILL.md").exists()
    assert not (root / "magos" / "stale.txt").exists()
    assert not (root / "magos.new").exists() and not (root / "magos.old").exists()
    (root / "magos" / "old-only.txt").write_text("from the previous build", encoding="utf-8")
    build.main()
    assert not (root / "magos" / "old-only.txt").exists()
    assert "built" in capsys.readouterr().out


def test_main_syncs_in_place_when_the_swap_is_refused(tmp_path, monkeypatch):
    build = load_build()
    root = tmp_path / "dist" / "directory"
    point_outputs_at(build, monkeypatch, root)
    (root / "magos" / "empty").mkdir(parents=True)
    (root / "magos" / "stale.txt").write_text("from the previous build", encoding="utf-8")
    original_rename = pathlib.Path.rename

    def refuse_the_folder(self, target):
        if self == root / "magos":  # a locked folder, as on Windows while a shell sits inside it
            raise PermissionError("locked")
        return original_rename(self, target)

    monkeypatch.setattr(pathlib.Path, "rename", refuse_the_folder)
    build.main()
    assert (root / "magos" / "skills" / "git-orchestrator" / "SKILL.md").exists()
    assert not (root / "magos" / "stale.txt").exists()
    assert not (root / "magos" / "empty").exists()
    assert not (root / "magos.new").exists()


def test_main_removes_the_new_folder_when_the_check_fails(tmp_path, monkeypatch):
    build = load_build()
    root = tmp_path / "dist" / "directory"
    point_outputs_at(build, monkeypatch, root)

    def failing_check(_):
        raise build.BuildError("nope")

    monkeypatch.setattr(build, "check_output", failing_check)
    with pytest.raises(build.BuildError, match="nope"):
        build.main()
    assert not (root / "magos.new").exists()
    assert not (root / "magos").exists()


def test_a_command_file_the_build_cannot_read_stops_the_build(monkeypatch):
    build = load_build()
    original = build.read_source
    for broken, message in [("no frontmatter", "no frontmatter"),
                            ("---\nmodel: x\n---\nbody", "unexpected frontmatter line"),
                            ("---\nargument-hint: x\n---\nbody", "no description")]:
        monkeypatch.setattr(build, "read_source", lambda rel, text=broken: text if rel.startswith("commands/") else original(rel))
        with pytest.raises(build.BuildError, match=message):
            build.build_command_skill("recon", "GitRecon")
