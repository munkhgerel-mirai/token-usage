import subprocess
from argparse import Namespace
from pathlib import Path

import pytest
import tools.ai_dlc_template_sync as sync

from tools.ai_dlc_template_sync import (
    Ownership,
    build_policy_report,
    classify_path,
    validate_copier_update_preflight,
    missing_gitignore_entries,
    render_gitignore_report,
    run_copier_update,
    write_gitignore_report,
)


def test_project_owned_files_are_blocked():
    assert classify_path("README.md") == Ownership.PROJECT
    assert classify_path(".gitignore") == Ownership.PROJECT
    assert classify_path("PROJECT_STATUS.md") == Ownership.PROJECT
    assert classify_path("session-logs/20260520_1200_codex.md") == Ownership.PROJECT
    assert classify_path("src/app.py") == Ownership.PROJECT
    assert classify_path("tests/test_app.py") == Ownership.PROJECT
    assert classify_path("docs/01-inception/99-plans/inception_plan.md") == Ownership.PROJECT


def test_template_owned_files_are_allowed():
    assert classify_path("docs/00-methodology/template_ownership.md") == Ownership.TEMPLATE
    assert classify_path("docs/01-inception/03-nfrs/nfrs_TEMPLATE.md") == Ownership.TEMPLATE
    assert classify_path("TEMPLATE_CHECKLIST.md") == Ownership.TEMPLATE
    assert classify_path("ai-dlc-paper.md") == Ownership.TEMPLATE
    assert classify_path("copier.yml") == Ownership.TEMPLATE
    assert classify_path(".ai-dlc-template.yml") == Ownership.TEMPLATE
    assert classify_path("{{_copier_conf.answers_file}}.jinja") == Ownership.TEMPLATE
    assert classify_path("session-logs/README.md") == Ownership.TEMPLATE
    assert classify_path("tools/ai_dlc_template_sync.py") == Ownership.TEMPLATE


def test_agents_is_manual_merge():
    assert classify_path("AGENTS.md") == Ownership.MANUAL


def test_policy_report_flags_project_owned_and_manual_merge_changes():
    report = build_policy_report(
        [
            "README.md",
            ".gitignore",
            "AGENTS.md",
            "session-logs/README.md",
            "session-logs/20260520_1200_codex.md",
            "docs/00-methodology/template_ownership.md",
        ]
    )

    rendered = report.render()

    assert [item.path for item in report.project_owned] == [
        ".gitignore",
        "README.md",
        "session-logs/20260520_1200_codex.md",
    ]
    assert [item.path for item in report.manual_merge] == ["AGENTS.md"]
    assert "ERROR: project-owned files changed" in rendered
    assert "manual-merge files changed" in rendered
    assert "session-logs/README.md" not in [item.path for item in report.project_owned]


def test_missing_gitignore_entries_returns_only_absent_recommendations():
    missing = missing_gitignore_entries(
        "\n".join(
            [
                "# existing",
                ".omx/state/",
                ".omx/logs/",
                "__pycache__/",
                ".env",
            ]
        )
    )

    assert ".omx/state/" not in missing
    assert ".omx/logs/" not in missing
    assert "__pycache__/" not in missing
    assert ".env" not in missing
    assert ".omx/tmp/" in missing
    assert ".pytest_cache/" in missing


def test_gitignore_report_preserves_missing_file(tmp_path: Path):
    report = render_gitignore_report(tmp_path)

    assert "No root .gitignore exists." in report
    assert "approved setup action" in report
    assert ".omx/state/" in report


def test_write_gitignore_report_lists_recommendations_without_editing_gitignore(tmp_path: Path):
    gitignore = tmp_path / ".gitignore"
    gitignore.write_text(".omx/state/\n", encoding="utf-8")

    output = write_gitignore_report(tmp_path, Path("reports/gitignore.md"))

    assert output.exists()
    assert gitignore.read_text(encoding="utf-8") == ".omx/state/\n"
    report_text = output.read_text(encoding="utf-8")
    assert "Recommended additions" in report_text
    assert ".omx/tmp/" in report_text


def test_copier_update_preflight_rejects_missing_answers_file(tmp_path: Path):
    with pytest.raises(RuntimeError) as exc:
        validate_copier_update_preflight(tmp_path)

    message = str(exc.value)
    assert "not a Copier-managed Template-Adopted Project" in message
    assert ".copier-answers.yml" in message
    assert "copier copy --vcs-ref v0.2.1" in message


def test_copier_update_preflight_rejects_answers_without_src_path(tmp_path: Path):
    (tmp_path / ".copier-answers.yml").write_text("_commit: abc123\n", encoding="utf-8")

    with pytest.raises(RuntimeError) as exc:
        validate_copier_update_preflight(tmp_path)

    message = str(exc.value)
    assert "does not contain a valid _src_path" in message
    assert "Repair the Copier answers metadata" in message


def test_copier_update_invokes_copier_when_answers_are_valid(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    (tmp_path / ".copier-answers.yml").write_text(
        "_src_path: https://github.com/miraitechnologies/ai_dlc_template.git\n",
        encoding="utf-8",
    )
    calls = []

    def fake_run_command(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        calls.append((command, cwd))
        return subprocess.CompletedProcess(command, 0, stdout="updated\n", stderr="")

    monkeypatch.setattr(sync, "run_command", fake_run_command)

    args = Namespace(skip_copier=False, copier_bin="copier", vcs_ref="v0.2.1")

    assert run_copier_update(args, tmp_path) == 0
    assert calls == [
        (
            [
                "copier",
                "update",
                "--defaults",
                "--vcs-ref",
                "v0.2.1",
                "--data",
                "template_version=v0.2.1",
                "--data",
                "template_commit=v0.2.1",
            ],
            tmp_path,
        )
    ]


def test_copier_answers_template_uses_dynamic_output_filename():
    project_root = Path(__file__).resolve().parents[1]

    assert (project_root / "{{_copier_conf.answers_file}}.jinja").exists()
    assert not (project_root / ".copier_conf.answers_file.jinja").exists()


def test_copier_update_reports_missing_copier_executable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    (tmp_path / ".copier-answers.yml").write_text(
        "_src_path: https://github.com/miraitechnologies/ai_dlc_template.git\n",
        encoding="utf-8",
    )

    def fake_run_command(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        raise FileNotFoundError(command[0])

    monkeypatch.setattr(sync, "run_command", fake_run_command)

    args = Namespace(skip_copier=False, copier_bin="missing-copier", vcs_ref="v0.2.1")

    with pytest.raises(RuntimeError) as exc:
        run_copier_update(args, tmp_path)

    assert "Copier executable not found" in str(exc.value)
    assert "--copier-bin" in str(exc.value)
