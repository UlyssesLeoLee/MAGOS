"""The instructions-only folder for the plugin directory: the build writes it under dist/, passes its checks, and wires no hook."""
from __future__ import annotations

import importlib.util
import json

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
    assert not (built / "references" / "guard-setup.md").exists()
    assert not list(built.rglob("hooks.json"))


def test_a_hook_entry_in_a_shipped_file_fails_the_check(tmp_path):
    build, built = build_into(tmp_path)
    (built / "references" / "extra.md").write_text(
        '```json\n{ "type": "command", "command": "sh run-guard hook" }\n```\n', encoding="utf-8")
    with pytest.raises(build.BuildError, match="hook wiring"):
        build.check_output(built)
