#!/usr/bin/env python3
"""Interactive 45-route Origin chart selector for Google Antigravity (and browser hosts).

Supports two complementary workflows tailored for Antigravity on Windows:
1. Antigravity Side-Pane Artifact mode (``--artifact <output.html>``):
   Generates a self-contained standalone HTML selector with all 45 verified Origin
   gallery thumbnails embedded at runtime from ``assets/gallery/*.png``. Runs
   completely offline inside Antigravity's Standard Sandbox with zero port binding.
2. Loopback HTTP callback mode (default ``python selector.py``):
   Serves ``chart-selector.html`` and ``/gallery/<case_id>.png`` on
   ``http://127.0.0.1:17864`` (fallback ``17865``, ``17866``) and receives the
   user's one-click selection on ``/pick?d=...``. Start outside the sandbox
   (``BypassSandbox: true``) when opening from Antigravity's built-in browser or
   with ``--open`` in the user's system browser.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_ROOT = HERE.parent
PAGE = HERE / "chart-selector.html"
LOCAL_CONFIG_NAME = ".editaplot-local.json"
PORTS = [17864, 17865, 17866]
PIXEL = base64.b64decode(b"R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7")
MAX_BODY = 64 * 1024
PAGE_ROUTES = {"/", "/index.html", "/chart-selector.html"}
SAFE_GALLERY_NAME = re.compile(r"^[a-z0-9][a-z0-9-]*\.png$")


def resolve_gallery_dir(engine_home: str | Path | None = None) -> Path | None:
    """Locate ``assets/gallery`` from engine_home, local config, or repo root."""

    candidates: list[Path] = []
    requested = engine_home or os.environ.get("EDITAPLOT_ENGINE_HOME")
    if requested:
        engine_path = Path(requested).expanduser()
        candidates.extend((engine_path.parent / "assets" / "gallery", engine_path / "assets" / "gallery"))

    local_cfg = SKILL_ROOT / LOCAL_CONFIG_NAME
    if local_cfg.is_file():
        try:
            payload = json.loads(local_cfg.read_text(encoding="utf-8"))
            cfg_engine = payload.get("engine_home")
            if isinstance(cfg_engine, str) and cfg_engine.strip():
                cfg_path = Path(cfg_engine).expanduser()
                candidates.append(cfg_path.parent / "assets" / "gallery")
        except (OSError, json.JSONDecodeError):
            pass

    if len(HERE.parents) >= 3:
        candidates.append(HERE.parents[2] / "assets" / "gallery")

    for candidate in candidates:
        try:
            resolved = candidate.resolve()
            if (resolved / "gallery-manifest.json").is_file():
                return resolved
        except OSError:
            continue
    return None


def build_standalone_html(page_text: str, gallery_dir: Path | None) -> str:
    """Inline verified PNG thumbnails into ``page_text`` for offline / Artifact viewing."""

    inline_map: dict[str, str] = {}
    if gallery_dir is not None and gallery_dir.is_dir():
        manifest_path = gallery_dir / "gallery-manifest.json"
        case_ids: list[str] = []
        if manifest_path.is_file():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                case_ids = [
                    str(item["id"])
                    for item in manifest.get("cases", [])
                    if isinstance(item, dict) and item.get("display_in_gallery") is True and item.get("id")
                ]
            except (OSError, json.JSONDecodeError):
                case_ids = []
        if not case_ids:
            case_ids = [p.stem for p in sorted(gallery_dir.glob("*.png"))]
        for case_id in case_ids:
            png_path = gallery_dir / f"{case_id}.png"
            if png_path.is_file():
                encoded = base64.b64encode(png_path.read_bytes()).decode("ascii")
                inline_map[case_id] = f"data:image/png;base64,{encoded}"

    injection = (
        "<script>window.__AGYPLOT_INLINE_GALLERY__ = "
        + json.dumps(inline_map, ensure_ascii=False)
        + ";</script>\n</head>"
    )
    if "</head>" in page_text:
        return page_text.replace("</head>", injection, 1)
    return injection + page_text


class _Handler(BaseHTTPRequestHandler):
    result: dict[str, str] = {}
    page_bytes: bytes = b""
    gallery_dir: Path | None = None

    def _reply_gif(self, code: int) -> None:
        self.send_response(code)
        self.send_header("Content-Type", "image/gif")
        self.send_header("Content-Length", str(len(PIXEL)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(PIXEL)

    def _serve_bytes(self, body: bytes, content_type: str, *, cache: str = "no-store") -> None:
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in PAGE_ROUTES and _Handler.page_bytes:
            self._serve_bytes(_Handler.page_bytes, "text/html; charset=utf-8")
            return
        if parsed.path.startswith("/gallery/"):
            filename = parsed.path[len("/gallery/") :]
            if (
                _Handler.gallery_dir is not None
                and SAFE_GALLERY_NAME.fullmatch(filename) is not None
            ):
                image_path = _Handler.gallery_dir / filename
                if image_path.is_file():
                    self._serve_bytes(
                        image_path.read_bytes(),
                        "image/png",
                        cache="public, max-age=300",
                    )
                    return
            self._reply_gif(404)
            return
        if parsed.path != "/pick":
            self._reply_gif(404)
            return
        text = urllib.parse.parse_qs(parsed.query).get("d", [""])[0]
        if not text.strip():
            self._reply_gif(400)
            return
        if len(text.encode("utf-8")) > MAX_BODY:
            self._reply_gif(413)
            return
        # Record selection BEFORE sending HTTP 200 so the caller never races server shutdown.
        _Handler.result["prompt"] = text
        self._reply_gif(200)
        threading.Thread(target=self.server.shutdown, daemon=True).start()

    def log_message(self, *args: object) -> None:
        pass


def _open_in_browser(target: str) -> bool:
    try:
        if sys.platform == "win32":
            os.startfile(target)  # noqa: S606
        elif sys.platform == "darwin":
            subprocess.run(["open", target], check=True)  # noqa: S603, S607
        else:
            subprocess.run(["xdg-open", target], check=True)  # noqa: S603, S607
        return True
    except Exception:  # noqa: BLE001
        return False


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="打开 AgyPlot 45 图交互式科研图表选择器")
    parser.add_argument(
        "--print-path",
        action="store_true",
        help="只打印选择器 HTML 模板路径，不启动 HTTP 服务",
    )
    parser.add_argument(
        "--artifact",
        metavar="HTML_PATH",
        help="生成内嵌 45 张实机缩略图的独立 HTML 文件（供 Antigravity 侧栏 Artifact 或离线打开）",
    )
    parser.add_argument(
        "--engine-home",
        help="显式指定 runtime 目录以定位 assets/gallery",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        dest="open_browser",
        help="额外调用系统默认浏览器打开选择器（无内置浏览器面板时使用）",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=600.0,
        help="HTTP 模式下等待用户点选的超时秒数（默认 600 秒）",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="按 JSON 格式输出结果",
    )
    args = parser.parse_args(argv)

    if not PAGE.is_file():
        print(f"找不到选择器页面：{PAGE}", file=sys.stderr)
        return 1

    if args.print_path:
        print(PAGE)
        return 0

    gallery_dir = resolve_gallery_dir(args.engine_home)
    page_text = PAGE.read_text(encoding="utf-8")

    if args.artifact:
        out_path = Path(args.artifact).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        standalone = build_standalone_html(page_text, gallery_dir)
        out_path.write_text(standalone, encoding="utf-8")
        if args.json:
            print(
                json.dumps(
                    {
                        "ok": True,
                        "mode": "artifact",
                        "artifact_path": str(out_path),
                        "gallery_found": gallery_dir is not None,
                    },
                    ensure_ascii=False,
                )
            )
        else:
            print(f"已生成独立图表选择器：{out_path}")
        return 0

    _Handler.page_bytes = page_text.encode("utf-8")
    _Handler.gallery_dir = gallery_dir
    _Handler.result = {}

    server: ThreadingHTTPServer | None = None
    for candidate in PORTS:
        try:
            server = ThreadingHTTPServer(("127.0.0.1", candidate), _Handler)
            break
        except OSError:
            continue

    if server is None:
        fallback_path = Path(tempfile.gettempdir()) / "agyplot-chart-selector.html"
        fallback_path.write_text(build_standalone_html(page_text, gallery_dir), encoding="utf-8")
        print(f"选择器页面：{fallback_path}", flush=True)
        print(f"页面地址（本地文件）：{fallback_path.as_uri()}", flush=True)
        print(
            "提示：本机候选端口（17864–17866）均被占用，已生成离线页面。"
            "请在页面点选后按「复制提示词」粘贴回 Antigravity 对话框。",
            flush=True,
        )
        if args.open_browser:
            _open_in_browser(fallback_path.as_uri())
        return 2

    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"选择器地址：{url}", flush=True)
    print(f"页面文件：{PAGE}", flush=True)
    print(
        "请在 Antigravity 内置浏览器（browser subagent）中打开上述地址；"
        "注意在 Windows 沙箱外（BypassSandbox: true）启动本服务以便浏览器访问。",
        flush=True,
    )
    if args.open_browser and not _open_in_browser(url):
        print("未能自动唤起系统浏览器，请手动在浏览器打开上述地址。", flush=True)
    print(f"正在等待选图（最多 {args.timeout:.0f} 秒）…", flush=True)

    timer = threading.Timer(args.timeout, server.shutdown)
    timer.daemon = True
    timer.start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        timer.cancel()
        server.server_close()

    prompt = _Handler.result.get("prompt")
    if not prompt:
        print(
            "未收到自动回传。用户可能已点击「复制提示词」——请提示用户直接粘贴所选内容。",
            flush=True,
        )
        return 3

    if args.json:
        print(json.dumps({"ok": True, "prompt": prompt}, ensure_ascii=False))
    else:
        print("\n---- 用户已完成选图 ----")
        print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
