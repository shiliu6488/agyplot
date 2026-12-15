<div align="center">
  <img src="runtime/src/origin_sciplot/resources/app_icon.png" width="64" alt="AgyPlot icon">
  <h1>AgyPlot</h1>
  <p><strong>Editable, verified Origin scientific figures from your local tables inside Google Antigravity</strong></p>
  <p>An Apache-2.0 derivative work of <a href="https://github.com/hang-jin/editaplot">hang-jin/editaplot</a></p>
  <p>
    <img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-0f766e?style=flat-square">
    <img alt="Google Antigravity Skill" src="https://img.shields.io/badge/Google%20Antigravity-Skill-1d4ed8?style=flat-square">
    <img alt="Windows 10/11 x64" src="https://img.shields.io/badge/Windows-10%2F11%20x64-315b7d?style=flat-square">
    <img alt="Python 3.11–3.12" src="https://img.shields.io/badge/Python-3.11%E2%80%933.12-315b7d?style=flat-square">
    <img alt="Origin 2021–2026b target" src="https://img.shields.io/badge/Origin-2021%E2%80%932026b%20target-2563eb?style=flat-square">
    <a href="https://github.com/shiliu6488/agyplot"><img alt="AgyPlot GitHub Stars" src="https://img.shields.io/github/stars/shiliu6488/agyplot?style=social&label=AgyPlot"></a>
    <a href="https://github.com/hang-jin/editaplot"><img alt="Upstream EditaPlot GitHub Stars" src="https://img.shields.io/github/stars/hang-jin/editaplot?style=social"></a>
  </p>
  <p><a href="README.md">中文说明</a> · <a href="ANTIGRAVITY_GUIDE.md">Antigravity Quick Guide (中文)</a> · <a href="docs/gallery.en.md">45-Figure Gallery</a> · <a href="docs/quickstart.en.md">Quick Start</a></p>
</div>

## What AgyPlot is

**AgyPlot** adapts [`hang-jin/editaplot`](https://github.com/hang-jin/editaplot) for **Google Antigravity** (while remaining compatible with Codex, Claude Code, and other `SKILL.md`-capable agents). Give Antigravity a local scientific table (CSV, TXT, XLS, or XLSX): it inspects every column read-only, helps you pick or confirm the right chart across **45 verified Origin routes**, freezes a reproducible plan, and drives your local **Origin / OriginPro** installation to generate a real, editable **`.opju` project** alongside `PNG`, `PDF`, `TIF`, and object-level readback verification reports.

Three boundaries come first:

- **Physical Windows 10/11 x64 hosts only**: macOS, Linux, WSL, Wine/CrossOver, Parallels, and other virtual machines are unsupported.
- **User-managed local Origin / OriginPro (2021–2026b compatibility target)**: AgyPlot never bundles, installs, or modifies Origin, and you do not need to open an Origin window beforehand.
- **Immutable source data & strict scientific honesty**: Your source table is never overwritten; helper columns live only in memory or the editable `.opju` workbook. It never silently smooths curves, drops outliers, invents error bars, fits peaks, trains models, or adds significance stars.

---

## Real Origin gallery preview

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/xps-fit.png"><img src="assets/gallery/xps-fit.png" width="420" alt="Real Origin XPS raw spectrum and supplied peak decomposition from synthetic teaching data"></a><br>
      <strong>XPS spectrum & supplied peak decomposition</strong><br>
      <sub>Plots supplied background, envelope, and components on a reversed binding-energy axis without inventing peaks.</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/medical-grouped-box.png"><img src="assets/gallery/medical-grouped-box.png" width="420" alt="Real Origin grouped boxplot with raw observations from synthetic teaching data"></a><br>
      <strong>Grouped boxplot with raw observations</strong><br>
      <sub>Shows both group quartiles and every individual observation.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/shap-dashboard-blue-red.png"><img src="assets/gallery/shap-dashboard-blue-red.png" width="420" alt="Real Origin SHAP importance, grouped doughnut, and beeswarm dashboard from synthetic teaching data"></a><br>
      <strong>SHAP importance, nested ring & beeswarm</strong><br>
      <sub>Visualizes externally precomputed per-sample SHAP values without training models in the plotting layer.</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/heatmap-dense-30x30.png"><img src="assets/gallery/heatmap-dense-30x30.png" width="420" alt="Real Origin 30 by 30 dense heatmap with detached colorbar from synthetic teaching data"></a><br>
      <strong>30 × 30 dense heatmap matrix</strong><br>
      <sub>Preserves all 900 source values and row/column ordering without interpolation or automatic clustering.</sub>
    </td>
  </tr>
</table>

➡️ **[Browse all 45 verified Origin routes →](docs/gallery.en.md)** · **[Fluorescence & EEG research signals](docs/research_signals.md)**

---

## Getting started in Google Antigravity

### 1 / Install from a complete repository

Download or clone the **complete repository** (including `runtime/`; never copy only `skill/agyplot`), then run from the repository root:

```powershell
git clone https://github.com/shiliu6488/agyplot.git
Set-Location agyplot
.\editaplot.cmd setup
.\editaplot.cmd doctor
```

Without Git, use **Code → Download ZIP** on GitHub, extract everything, and run the last two commands from the repository root.

Or paste this directly into Google Antigravity:

```text
Please install AgyPlot from this complete repository by running editaplot.cmd setup and doctor.
Reuse an existing 64-bit CPython 3.11 or 3.12 (ask me first if Python needs to be installed), and install the Skill into Antigravity's global skills directory (~/.gemini/config/skills/agyplot).
Do not install or modify Origin, and do not request administrator rights or change registry/DCOM settings. Let me know when the environment is ready.
```

`setup` automatically detects Antigravity's global customization directory (`~/.gemini/config/skills/agyplot`, honoring `ANTIGRAVITY_SKILL_DIR`, `EDITAPLOT_SKILL_DIR`, `GEMINI_CONFIG_DIR`, `~/.agents/skills`, and `$HOME\.codex\skills` fallbacks) and creates an isolated `.editaplot-venv` with pinned dependencies.

### 2 / Pick a chart visually or describe your goal

- **Interactive 45-chart selector (dual-mode for Antigravity)**:
  - **Side-Pane Artifact mode (sandbox-friendly, zero port binding)**: Run `.\editaplot.cmd selector --artifact "<ArtifactDir>\chart-selector.html"` inside Standard Sandbox Mode to open an interactive 45-figure visual catalog directly in Antigravity's Artifacts side pane.
  - **Loopback HTTP mode**: Run `python skill/agyplot/selector/selector.py` outside the sandbox (`BypassSandbox: true`) to serve `http://127.0.0.1:17864/` for Antigravity's built-in browser with one-click prompt delivery and clipboard backup.
- **Reference figure & exact custom styling**:
  Choose between the verified template default, an allow-listed approximation from a reference figure, or exact custom values (series colors, physical line width, fill transparency, page size, and legend visibility/frame/position). Your explicit style choice always takes precedence over a conflicting reference suggestion, and each requested token is reported honestly as `applied`, `template default retained`, or `rejected`—never copying data, text, fits, or watermarks from the reference image.
- **Clear boundary on the 17 uncovered chart types**:
  Kaplan-Meier survival curves, ternary phase diagrams, broken-axis plots, polar/wind-rose charts, pair/parallel/scatter-matrix plots, area/ECDF/Q-Q plots, and 3D contour/surface/bar/volume/slice/vector/isosurface charts are explicitly listed in `skill/agyplot/references/not-covered.md` so the agent tells you upfront instead of failing mid-run. (Precomputed 2D PCA/t-SNE/UMAP coordinates are supported via `scatter`.)

### 3 / Scoped permissions, sandbox handoff, and privacy

- **Scoped access only**: Read the complete repository, your selected data file, and optional reference image; write only to the repository, the current user's Antigravity Skill directory (`~/.gemini/config/skills/agyplot`, or compatible `.codex/skills` host folder), and the source data folder for `<source_stem>_EditaPlot_<timestamp>/` deliverables.
- **Antigravity Windows AppContainer sandbox handoff**: Read-only diagnostics, table analysis, planning, and `--artifact` selector generation run inside Standard Sandbox Mode. Because Windows AppContainer tokens block desktop COM activation (`origin_codex_sandbox_context`), Antigravity requests `BypassSandbox: true` approval **only for the exact `origin-smoke` or `render` command** (and `setup` or folders outside the active workspace). Approval is not guaranteed and is never a sandbox bypass. Normal use never requires administrator rights, mouse control, whole-drive write access, manual copying into a separate PowerShell window, or DCOM, registry, or firewall modifications.
- **Privacy**: Local runtime scripts and Origin automation do not initiate any network upload of your tables or figures. Files explicitly shared with Antigravity (or Codex / another host agent) remain governed by your host account and organization retention policies. Deidentify medical data and inspect images for burned-in text beforehand; AgyPlot does not perform automatic PHI detection. See [PRIVACY.md](PRIVACY.md).

---

## Upstream attribution & acknowledgements

**AgyPlot is an Apache-2.0 derivative work of [hang-jin/editaplot](https://github.com/hang-jin/editaplot) (built on upstream commit `d93cd31`).** Multi-host skill target discovery and interactive selector ergonomics were also inspired by the Apache-2.0 derivative [chuspeeism/doubaoplot](https://github.com/chuspeeism/doubaoplot).

All 45 verified Origin plotting routes, data contracts, hash-bound semantic confirmation gates, object-level Origin readback checks, verified gallery exports, and 10 scientific palettes were created by **hang-jin** and the upstream EditaPlot contributors and remain intact. AgyPlot adds the outer Google Antigravity integration layer (`~/.gemini/config/skills/agyplot` discovery, Windows AppContainer `BypassSandbox` workflow rules, dual-mode 45-route interactive selector, template-filtered palette lookup, and mainland-China official PyPI mirror retry guidance).

**If AgyPlot saves you time in the lab, please go star [hang-jin/editaplot](https://github.com/hang-jin/editaplot)!**

<div align="center">
  <a href="https://github.com/hang-jin/editaplot"><img src="https://raw.githubusercontent.com/hang-jin/editaplot/metrics/assets/star-trend/stars.svg" width="760" alt="Upstream EditaPlot GitHub Star trend"></a>
</div>

<p align="center"><sub>Aggregate anonymous GitHub Star count trend from upstream EditaPlot; no stargazer usernames, IDs, or individual timestamps are collected or displayed.</sub></p>

---

## Trademarks & License

- **OriginLab notice**: This project interacts only with a user-installed local copy of Origin or OriginPro. It is independent and is not affiliated with, endorsed by, or sponsored by OriginLab Corporation. Origin and OriginPro are trademarks of OriginLab Corporation, referenced solely to describe compatibility.
- **License**: Distributed under the [Apache License 2.0](LICENSE). Itemized derivative modifications are recorded in [NOTICE](NOTICE).
