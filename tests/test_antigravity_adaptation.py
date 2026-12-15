from __future__ import annotations

import importlib.util
import io
import json
import re
import sys
import threading
import urllib.parse
from pathlib import Path

import pytest

PRODUCT_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = PRODUCT_ROOT / "skill" / "agyplot"
SCRIPTS = SKILL_ROOT / "scripts"
RUNTIME = PRODUCT_ROOT / "runtime"
SELECTOR_SCRIPT = SKILL_ROOT / "selector" / "selector.py"
SELECTOR_HTML = SKILL_ROOT / "selector" / "chart-selector.html"

sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(RUNTIME / "src"))

import bootstrap_editaplot as bootstrap  # noqa: E402
import editaplot as editaplot_cli  # noqa: E402
import editaplot_core as core  # noqa: E402
from origin_sciplot.scientific_workflow import (  # noqa: E402
    ScientificWorkflowError,
    apply_scientific_palette_override,
    compatible_template_palettes,
    prepare_scientific,
)


def _load_selector_module():
    spec = importlib.util.spec_from_file_location("agyplot_selector", SELECTOR_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _clear_skill_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for key in (
        "ANTIGRAVITY_SKILL_DIR",
        "EDITAPLOT_SKILL_DIR",
        "GEMINI_CONFIG_DIR",
        "LOCALAPPDATA",
        "CLAUDE_HOME",
        "DOUBAO_HOME",
        "DOUBAO_WORK_HOME",
        "CODEX_HOME",
    ):
        monkeypatch.delenv(key, raising=False)


def test_resolve_skill_target_prefers_antigravity_and_env_overrides(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _clear_skill_env(monkeypatch)
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    monkeypatch.setattr(bootstrap.Path, "home", classmethod(lambda cls: fake_home))

    # 1. Explicit ANTIGRAVITY_SKILL_DIR takes top priority over EDITAPLOT_SKILL_DIR and GEMINI_CONFIG_DIR
    custom_agy = tmp_path / "custom-agy"
    monkeypatch.setenv("ANTIGRAVITY_SKILL_DIR", str(custom_agy))
    monkeypatch.setenv("EDITAPLOT_SKILL_DIR", str(tmp_path / "custom-editaplot"))
    monkeypatch.setenv("GEMINI_CONFIG_DIR", str(tmp_path / "custom-gemini"))
    target, source = bootstrap.resolve_skill_target()
    assert target == custom_agy
    assert source == "ANTIGRAVITY_SKILL_DIR"

    # 2. EDITAPLOT_SKILL_DIR takes precedence when ANTIGRAVITY_SKILL_DIR is unset
    monkeypatch.delenv("ANTIGRAVITY_SKILL_DIR")
    target, source = bootstrap.resolve_skill_target()
    assert target == tmp_path / "custom-editaplot"
    assert source == "EDITAPLOT_SKILL_DIR"

    # 3. GEMINI_CONFIG_DIR maps to <GEMINI_CONFIG_DIR>/skills/agyplot
    monkeypatch.delenv("EDITAPLOT_SKILL_DIR")
    target, source = bootstrap.resolve_skill_target()
    assert target == tmp_path / "custom-gemini" / "skills" / "agyplot"
    assert source == "GEMINI_CONFIG_DIR"

    # 4. Fresh Antigravity host with ~/.gemini/antigravity (no ~/.gemini/config/skills yet)
    monkeypatch.delenv("GEMINI_CONFIG_DIR")
    (fake_home / ".gemini" / "antigravity").mkdir(parents=True)
    target, source = bootstrap.resolve_skill_target()
    assert target == fake_home / ".gemini" / "config" / "skills" / "agyplot"
    assert source.startswith("detected_antigravity:")

    # 5. Existing ~/.gemini/config/skills takes detected path
    (fake_home / ".gemini" / "config" / "skills").mkdir(parents=True)
    target, source = bootstrap.resolve_skill_target()
    assert target == fake_home / ".gemini" / "config" / "skills" / "agyplot"
    assert source.startswith("detected:")


def test_resolve_skill_target_falls_back_to_agents_and_codex(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _clear_skill_env(monkeypatch)
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    monkeypatch.setattr(bootstrap.Path, "home", classmethod(lambda cls: fake_home))

    # Fallback to ~/.agents/skills when .gemini does not exist
    (fake_home / ".agents" / "skills").mkdir(parents=True)
    target, source = bootstrap.resolve_skill_target()
    assert target == fake_home / ".agents" / "skills" / "agyplot"
    assert source.startswith("detected:")

    # Fallback to CODEX_HOME when no candidate root exists
    (fake_home / ".agents" / "skills").rmdir()
    codex_dir = tmp_path / "codex-root"
    monkeypatch.setenv("CODEX_HOME", str(codex_dir))
    target, source = bootstrap.resolve_skill_target()
    assert target == codex_dir / "skills" / "agyplot"
    assert source == "CODEX_HOME"


@pytest.mark.parametrize("skill_name", ["agyplot", "editaplot", "doubaoplot"])
def test_recognized_skill_names_cover_agyplot_editaplot_and_doubaoplot(
    tmp_path: Path,
    skill_name: str,
) -> None:
    target = tmp_path / skill_name
    scripts = target / "scripts"
    scripts.mkdir(parents=True)
    (target / "SKILL.md").write_text(f"---\nname: {skill_name}\n---\n", encoding="utf-8")
    (scripts / "editaplot.py").write_text("# cli\n", encoding="utf-8")
    (scripts / "bootstrap_editaplot.py").write_text("# bootstrap\n", encoding="utf-8")

    assert bootstrap._is_recognized_editaplot_skill(target) is True


def test_unrecognized_skill_name_is_rejected(tmp_path: Path) -> None:
    target = tmp_path / "other-skill"
    scripts = target / "scripts"
    scripts.mkdir(parents=True)
    (target / "SKILL.md").write_text("---\nname: unrelated\n---\n", encoding="utf-8")
    (scripts / "editaplot.py").write_text("# cli\n", encoding="utf-8")
    (scripts / "bootstrap_editaplot.py").write_text("# bootstrap\n", encoding="utf-8")

    assert bootstrap._is_recognized_editaplot_skill(target) is False


def test_staged_skill_identity_error_has_dedicated_error_code(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    target = tmp_path / "agyplot"
    monkeypatch.setattr(
        bootstrap,
        "install_skill",
        lambda _argv: (_ for _ in ()).throw(
            bootstrap.StagedSkillIdentityError("staged Skill failed its identity check")
        ),
    )

    returncode = bootstrap.main(["setup", "--target", str(target)])
    captured = capsys.readouterr()
    payload = json.loads(captured.err)

    assert returncode == 5
    assert captured.out == ""
    assert "Traceback" not in captured.err
    assert payload["error"]["code"] == "staged_skill_identity_check_failed"
    assert payload["error"]["target"] == str(target)


def test_setup_cleans_up_lock_file_after_release(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    target = tmp_path / "agyplot"
    monkeypatch.setattr(bootstrap.platform, "system", lambda: "Windows")
    monkeypatch.setattr(bootstrap, "_resolve_engine", lambda _argv: (RUNTIME, {}))
    monkeypatch.setattr(
        bootstrap,
        "discover_python",
        lambda _root: {
            "selected": {"source": "test", "executable": "base-python.exe"},
            "attempts": [],
        },
    )
    monkeypatch.setattr(
        bootstrap,
        "managed_environment_status",
        lambda _root: {
            "valid": True,
            "python_executable": "managed-python.exe",
            "dependency_lock_sha256": bootstrap._skill_dependency_lock_sha(SKILL_ROOT),
        },
    )
    monkeypatch.setattr(
        bootstrap,
        "_run_json_command",
        lambda command, **_kwargs: (
            (0, {"ok": True})
            if "repair-environment" in command
            else (0, {"ok": True, "ready_for_analysis": True, "ready_for_render": False})
        ),
    )

    returncode = bootstrap.install_skill(["--target", str(target)])
    payload = json.loads(capsys.readouterr().out)

    assert returncode == 0
    assert payload["status"] == "installed_and_environment_ready"
    assert not (target.parent / f".{target.name}.editaplot-setup.lock").exists()


def test_diagnose_reports_skill_target_and_execution_context(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    expected_target = tmp_path / "gemini-skills" / "agyplot"
    monkeypatch.setenv("ANTIGRAVITY_SKILL_DIR", str(expected_target))
    monkeypatch.setattr(bootstrap, "_resolve_engine", lambda _argv: (RUNTIME, {}))
    monkeypatch.setattr(
        bootstrap,
        "discover_python",
        lambda _engine: {
            "selected": {"source": "test", "executable": sys.executable},
            "host": {"compatible": True},
            "attempts": [],
            "discovery_order": list(bootstrap.DISCOVERY_ORDER),
            "required": "Windows with 64-bit CPython 3.11 or 3.12 (3.12 preferred)",
        },
    )

    returncode = bootstrap.main(["--diagnose"])
    payload = json.loads(capsys.readouterr().out)

    assert returncode == 0
    assert payload["skill_target"] == {
        "target": str(expected_target),
        "resolution_source": "ANTIGRAVITY_SKILL_DIR",
        "installed": False,
    }
    assert "status" in payload["origin_execution_context"]
    assert "requires_current_user_approval" in payload["origin_execution_context"]


def test_palettes_cli_filters_by_template_id(capsys: pytest.CaptureFixture[str]) -> None:
    bar_code = editaplot_cli.main(["palettes", "--template-id", "bar", "--engine-home", str(RUNTIME)])
    bar_payload = json.loads(capsys.readouterr().out)
    assert bar_code == 0
    assert bar_payload["palette_count"] > 0
    assert all("qualitative" in item["allowed_modes"] for item in bar_payload["palettes"])

    # Semantic routes such as heatmap keep their verified colour contract (no user override palettes)
    heatmap_code = editaplot_cli.main(["palettes", "--template-id", "heatmap", "--engine-home", str(RUNTIME)])
    heatmap_payload = json.loads(capsys.readouterr().out)
    assert heatmap_code == 0
    assert heatmap_payload["palette_count"] == 0

    # Unknown template ID fails cleanly
    bad_code = editaplot_cli.main(
        ["palettes", "--template-id", "not_a_template", "--engine-home", str(RUNTIME)]
    )
    bad_payload = json.loads(capsys.readouterr().err)
    assert bad_code != 0
    assert bad_payload["ok"] is False


def test_palette_mode_incompatible_lists_compatible_palettes() -> None:
    preparation = prepare_scientific(
        PRODUCT_ROOT / "examples" / "gallery" / "bar_grouped_error.csv",
        "bar",
    )
    all_ids = {item.palette_id for item in compatible_template_palettes("bar")}
    assert all_ids

    with pytest.raises(ScientificWorkflowError) as raised:
        apply_scientific_palette_override(preparation, palette_id="forest_amber")

    assert raised.value.code == "palette_mode_incompatible"
    assert "Compatible palette_id values for bar:" in str(raised.value)
    assert any(pid in str(raised.value) for pid in all_ids)


def test_mapping_invalid_error_lists_expected_roles(tmp_path: Path) -> None:
    bad_mapping = tmp_path / "bad_mapping.json"
    bad_mapping.write_text('{"wrong_key": {}}', encoding="utf-8")

    with pytest.raises(core.EditaPlotError) as raised:
        core.understand_data(
            PRODUCT_ROOT / "examples" / "gallery" / "bar_grouped_error.csv",
            template_id="bar",
            mapping=json.loads(bad_mapping.read_text(encoding="utf-8")),
            engine_home=RUNTIME,
        )

    assert raised.value.code == "mapping_invalid"
    assert "Expected roles:" in str(raised.value)


def test_selector_html_is_clean_and_aligns_with_all_45_gallery_cases() -> None:
    html = SELECTOR_HTML.read_text(encoding="utf-8")
    assert SELECTOR_HTML.stat().st_size < 200_000
    assert "data:image/" not in html

    manifest = json.loads(
        (PRODUCT_ROOT / "assets" / "gallery" / "gallery-manifest.json").read_text(encoding="utf-8")
    )
    visible_ids = {
        str(item["id"])
        for item in manifest["cases"]
        if isinstance(item, dict) and item.get("display_in_gallery") is True
    }
    assert len(visible_ids) == 45
    for case_id in sorted(visible_ids):
        assert f'id: "{case_id}"' in html, f"Missing gallery case {case_id} in chart-selector.html"


def test_selector_artifact_mode_embeds_all_45_thumbnails(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    selector = _load_selector_module()
    out_html = tmp_path / "chart-selector.html"

    returncode = selector.main(
        ["--artifact", str(out_html), "--engine-home", str(RUNTIME), "--json"]
    )
    payload = json.loads(capsys.readouterr().out)

    assert returncode == 0
    assert payload["ok"] is True
    assert payload["mode"] == "artifact"
    assert payload["gallery_found"] is True
    assert out_html.is_file()

    content = out_html.read_text(encoding="utf-8")
    match = re.search(
        r"window\.__AGYPLOT_INLINE_GALLERY__\s*=\s*(\{.*?\});</script>",
        content,
        flags=re.DOTALL,
    )
    assert match is not None
    inline_map = json.loads(match.group(1))
    assert len(inline_map) == 45
    assert all(val.startswith("data:image/png;base64,") for val in inline_map.values())


def test_selector_http_handler_serves_gallery_blocks_traversal_and_records_pick_before_reply() -> None:
    selector = _load_selector_module()
    gallery_dir = selector.resolve_gallery_dir(RUNTIME)
    assert gallery_dir is not None
    selector._Handler.page_bytes = SELECTOR_HTML.read_bytes()
    selector._Handler.gallery_dir = gallery_dir
    selector._Handler.result = {}

    shutdown_called = threading.Event()
    events: list[str] = []

    class _FakeServer:
        def shutdown(self) -> None:
            events.append("shutdown")
            shutdown_called.set()

    def _invoke(path: str) -> tuple[int, dict[str, str], bytes]:
        handler = object.__new__(selector._Handler)
        handler.path = path
        handler.server = _FakeServer()
        handler.wfile = io.BytesIO()
        status_holder: list[int] = []
        headers: dict[str, str] = {}

        def _send_response(code: int, _message: str | None = None) -> None:
            if path.startswith("/pick?") and code == 200:
                events.append("reply_200_with_prompt=" + str(selector._Handler.result.get("prompt")))
            status_holder.append(code)

        def _send_header(key: str, value: str) -> None:
            headers[key] = value

        handler.send_response = _send_response  # type: ignore[assignment]
        handler.send_header = _send_header  # type: ignore[assignment]
        handler.end_headers = lambda: None  # type: ignore[assignment]
        handler.do_GET()
        return status_holder[0], headers, handler.wfile.getvalue()

    # 1. Root HTML page
    status, headers, body = _invoke("/")
    assert status == 200
    assert "text/html" in headers.get("Content-Type", "")
    assert b"AgyPlot" in body

    # 2. Valid gallery thumbnail
    status, headers, body = _invoke("/gallery/xps-fit.png")
    assert status == 200
    assert headers.get("Content-Type") == "image/png"
    assert body[:8] == b"\x89PNG\r\n\x1a\n"

    # 3. Path traversal blocked with 404
    status, _headers, _body = _invoke("/gallery/..%2FSKILL.md")
    assert status == 404

    # 4. Empty pick rejected with 400
    status, _headers, _body = _invoke("/pick?d=")
    assert status == 400

    # 5. Valid pick records selection BEFORE sending HTTP 200 and triggers server shutdown
    chosen = "我想画「XPS 原始谱与分峰」(template_id: xps)"
    query = urllib.parse.urlencode({"d": chosen})
    status, headers, body = _invoke(f"/pick?{query}")
    assert status == 200
    assert headers.get("Content-Type") == "image/gif"
    assert body == selector.PIXEL
    assert shutdown_called.wait(timeout=2.0)
    assert selector._Handler.result == {"prompt": chosen}
    assert events[0] == f"reply_200_with_prompt={chosen}"


def test_skill_md_powershell_blocks_and_antigravity_sandbox_contract() -> None:
    skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    ps_blocks = re.findall(r"```powershell\n(.*?)```", skill_text, flags=re.DOTALL)
    assert ps_blocks
    for block in ps_blocks:
        assert "2>/dev/null" not in block
        assert "ls -la" not in block
        assert "&&" not in block

    for required in (
        "BypassSandbox: true",
        "origin_codex_sandbox_context",
        "--artifact",
        "not-covered.md",
        "pypi.tuna.tsinghua.edu.cn/simple",
    ):
        assert required in skill_text

    guide_text = (PRODUCT_ROOT / "ANTIGRAVITY_GUIDE.md").read_text(encoding="utf-8")
    assert "BypassSandbox" in guide_text
    assert "~/.gemini/config/skills/agyplot" in guide_text


def test_retired_install_sibling_disables_skill_md_to_prevent_antigravity_shadowing(
    tmp_path: Path,
) -> None:
    target = tmp_path / "skills" / "agyplot"
    target.mkdir(parents=True)
    backup = bootstrap._next_install_sibling(target, "backup")
    backup.mkdir()
    (backup / "SKILL.md").write_text("---\nname: agyplot\n---\nold\n", encoding="utf-8")
    nested = backup / ".editaplot-venv.retained-snapshot" / "keep.bin"
    nested.parent.mkdir()
    nested.write_bytes(b"preserve-me")

    bootstrap._remove_install_sibling(target, backup, "backup")

    assert not backup.exists()
    retained_dirs = bootstrap._install_siblings(target, "retained")
    assert len(retained_dirs) == 1
    retained = retained_dirs[0]
    assert not (retained / "SKILL.md").exists()
    assert (retained / "SKILL.md.retained").read_text(encoding="utf-8") == "---\nname: agyplot\n---\nold\n"
    assert (retained / ".editaplot-venv.retained-snapshot" / "keep.bin").read_bytes() == b"preserve-me"
