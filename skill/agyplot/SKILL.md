---
name: agyplot
description: >-
  AgyPlot（EditaPlot 的 Google Antigravity 适配版；Codex、Claude Code 等 Agent 同样兼容）。
  将本地科研表格数据（CSV、TXT、XLS、XLSX）通过本机 Origin/OriginPro（Windows 10/11 x64，目标兼容 2021–2026b）绘制成可继续编辑的科研图表（.opju + PNG/PDF/TIF 导出与对象反读核验）。
  支持三种入口：① 仅提供数据或不确定画哪种图时，用 45 图交互式选择器（原生支持 Antigravity 侧栏 HTML Artifact 或内置浏览器）点选图型；② 点名图型直接分析与规划；③ 提供参考图时安全复刻视觉语法与配色。
  完整覆盖 XPS、XRD/GSAS、XAS、PL/TRPL、DSC、NMR、FTIR/IR、UV-Vis/Tauc、EIS/CV/LSV、医学与机器学习评估（ROC/PR/校准/DCA/混淆矩阵/Bland-Altman/SHAP/SHAP双层环图看板）、荧光/EEG研究信号（FLIM相量/多通道轨迹/时频矩阵/事件栅格）、分布、关系、桑基、环形网络、雷达、高密度热力图及已验证三维路线。
  Analyze local scientific CSV, TXT, XLS, or XLSX data; recommend publication-informed charts and Chinese scientific palettes; freeze a reproducible plan; and automate editable figures through a callable local Origin/OriginPro installation on physical Windows 10/11 x64. Do not use on macOS, Linux, WSL, Wine/CrossOver, Parallels, or other VMs; to install or modify Origin; to redistribute reference images; or to claim an unverified Origin route.
---

# AgyPlot（EditaPlot for Google Antigravity）

Turn a scientific question and a read-only table into an auditable, editable Origin figure. Keep
the beginner experience conversational; use the deterministic engine for inspection, planning,
rendering, exporting, and readback.

## 先报账，再干活（Antigravity 环境预检规矩）

第一次在某台机器上执行任务时，**先报账，再干活**。不要沉默执行耗时步骤，也不要让用户猜还剩几步。

第一步先运行无依赖诊断（该命令在缺 runtime 时也能在 Antigravity 标准沙箱内直接跑通）：

```powershell
python "<skill目录>\scripts\bootstrap_editaplot.py" --diagnose
```

从输出的 JSON 中读取这几项关键事实：

| 字段 | 含义与判断规则 |
|---|---|
| `host.compatible` | 是否为 64 位 Windows 10/11。若为 `false`，直接明确告知不支持，立即停止后续安装与绘图 |
| `skill_target.installed` | Skill 是否已安装到 Antigravity 全局技能目录（默认 `~/.gemini/config/skills/agyplot`） |
| `engine_home` | 绘图引擎 `runtime/` 是否就位。若为 `null`，需获取完整仓库并运行 `setup` |
| `selected` | 是否找到兼容的 64 位 CPython 3.11 或 3.12（优先 3.12）。若为 `null`，需先征得用户同意再安装 Python |
| `selected.source` | 若等于 `managed_environment`，说明项目专属虚拟环境与 10 个锁定依赖库均已就绪 |
| `origin_execution_context.status` | 若为 `codex_sandbox`，说明当前命令运行在 Windows AppContainer 沙箱中，后续调用 Origin COM 时需按单条命令申请沙箱外执行 |

读完后用简短的一段话向用户报清**四件事**（① 安装 Skill、② 获取绘图引擎、③ 安装 10 个锁定依赖库、④ 64 位 Python 3.11/3.12），**本机已经现成的项目必须点名说「跳过」**，报完就接着往下做，不要停下来等一句「好」——**四件事里只有「装 Python」属于系统级变更，必须先征得用户明确同意**。若四项全部现成，直接告知用户：「环境都现成，直接开始看你的数据。」

## Antigravity 终端沙箱（Standard Sandbox vs BypassSandbox）执行规范

Antigravity 在 Windows 上默认在 AppContainer 终端沙箱（`BypassSandbox: false`）中执行命令：沙箱内没有网络访问权限，仅对当前工作区、`~/.gemini/antigravity/brain/`、`~/.gemini/antigravity/scratch/` 可读写（`~/.gemini/config/skills/` 可只读访问），并且无法在桌面交互会话中激活 `Origin.Application` COM 服务。请严格按以下矩阵最小化沙箱外操作：

1. **优先在标准沙箱内运行（`BypassSandbox: false`）**：
   - `--diagnose`、`doctor`、`catalog`、`palettes`、`selector --artifact "<Artifact目录>\chart-selector.html"`；
   - 当数据文件位于当前工作区或 `scratch` 目录内时，`inspect`、`start`、`recommend`、`understand`、`plan`、`reference-inspect`、`reference-review`、`verify` 全部在标准沙箱内运行。
2. **仅对确实需要宿主权限的独立单条命令使用 `BypassSandbox: true`**：
   - **`setup` / `repair-environment`**：首次创建 `.editaplot-venv`（需要联网拉取 PyPI wheel）并写入 `~/.gemini/config/skills/agyplot` 时；
   - **`origin-smoke` 与 `render`**：这两步需要真实激活本机 `Origin.Application` COM 实例并在源数据旁写出 `.opju`/`.png`/`.pdf`/`.tif`。当预检或沙箱尝试返回 `origin_codex_sandbox_context`（或 `doctor` 已提示 `requires_current_user_approval: true`）时，**只把这一条精确的 `origin-smoke` 或 `render` 命令单独拆出**，以相同的 `toolSummary` 提交 `BypassSandbox: true` 由用户审批执行；
   - **读取/验证工作区之外的用户数据目录**（如桌面或文档目录在沙箱内报 `PermissionError` 时）：只对该条读取或 `verify` 命令申请 `BypassSandbox: true`；
   - **`selector.py` 本机 HTTP 服务模式**（监听 `127.0.0.1:17864` 供浏览器访问时；根据 Antigravity 沙箱规则，沙箱内启动的本地端口无法被外部或后续浏览器连接，故 HTTP 模式需用 `BypassSandbox: true`，而推荐的 `--artifact` 侧栏模式无需端口、直接在沙箱内生成即可）。
3. **禁止整串提权与禁止系统级改动**：不要把准备步骤与 `origin-smoke` / `render` 用 `;` 拼成一条大命令一起提权；绝对不要申请管理员权限（Run as Administrator），不要修改注册表、DCOM 或防火墙，也不要要求用户自己复制命令去外部 PowerShell 窗口执行。

### 依赖装得慢就换国内官方镜像（中国大陆网络）

`setup` 安装 10 个锁定依赖库约需下载 45 MB，超时上限为 **900 秒**，超时会报 `dependency_install_timeout`。

- **默认仍然走官方 PyPI。** 只有在安装明显卡住（两三分钟无进展）或已报 `dependency_install_timeout` 时，才切换国内镜像重跑。
- **只许用这两个源**（PyPI 官方镜像）：
  1. 清华 TUNA：`https://pypi.tuna.tsinghua.edu.cn/simple`
  2. 阿里云：`https://mirrors.aliyun.com/pypi/simple/`
- 切换方式是在运行 `setup` 前设置环境变量（不改动 `requirements-runtime.lock` 中的任何钉死版本，且**不要用 `--trusted-host` 关掉证书校验**）：

```powershell
$env:PIP_INDEX_URL = "https://pypi.tuna.tsinghua.edu.cn/simple"
& "<仓库目录>\editaplot.cmd" setup
```

- 切换镜像时用一句话告知用户换成了哪个源以及原因，无需停下等待确认。

### Windows PowerShell 命令硬规矩

宿主终端为 Windows PowerShell，而非 POSIX bash：

- **不要用 POSIX 写法**：禁止使用 `2>/dev/null`、`&&`、`$()` 命令替换、反引号或 `ls -la`。列目录用 `Get-ChildItem`，静默忽略错误用 `-ErrorAction SilentlyContinue`，路径统一用双引号包裹，优先使用前缀可匹配的直调命令以便 Antigravity 自动复用用户授权。
- **不要假设机器一定装了 git，也不要用 GitHub API 逐个列目录抓文件**：若缺完整仓库，先用 `git --version` 探测；没有 `git` 时直接整包下载 ZIP 并解压。

## 三种入口先分流（不要盲猜图型）

拿到用户消息后，先判断属于哪一种情况：

| 用户输入情况 | 走哪条路线 | 执行动作 |
|---|---|---|
| **给了参考图**（要求仿照版式或配色） | **参考图模式** | 按下方第 10 步运行 `reference-inspect` 与 `reference-review`，只提取安全视觉语法，严禁复制参考图的数据、文字或水印 |
| **明确点名了图型**（如「分组箱线图」「XPS 分峰」「ROC」） | **直接模式** | 先核对 `references/not-covered.md` 中的 17 种未覆盖图型（如生存曲线 Kaplan-Meier、三元相图、断轴图、3D 曲面等）；若在未覆盖清单内，直接坦诚说明并给出可行替代，绝不硬试 |
| **只有数据未指明图型**，或说「不知道画什么图」 | **45 图交互选择器模式** | 优先使用下方交互选择器，让用户看着 45 张真机 Origin 示例图点选，比纯文字猜图准确得多 |

### 45 图交互选择器模式（Antigravity 双通道适配）

当用户不确定画哪种图时，提供两种原生体验（优先推荐方式 A，零端口占用、沙箱内秒出）：

- **方式 A（推荐 · Antigravity 侧栏 Artifact 模式）**：
  1. 在标准沙箱内运行：
     ```powershell
     & "<仓库或Skill目录>\editaplot.cmd" selector --artifact "<当前会话Artifact目录>\chart-selector.html" --json
     ```
  2. 将生成的 `chart-selector.html` 作为用户可见侧栏 Artifact 交付（或引导用户在右侧 Artifacts 面板点击打开），用户在面板内即可按学科浏览全部 45 张实机 Origin 示例图、查看每张图需要的列名与科学边界，一键点击「复制提示词」粘贴回对话。
- **方式 B（内置浏览器实时回传模式）**：
  1. 以 `BypassSandbox: true` 在后台启动 `python "<skill目录>\selector\selector.py"`，脚本会监听 `http://127.0.0.1:17864/`（占用时顺延 `17865` / `17866`），默认**不乱弹外部系统浏览器窗口**；
  2. 调用 Antigravity 内置 `browser` 子代理打开该 `http://127.0.0.1:<端口>/` 地址，用户在页面点击「发送给 Antigravity」即可直接把结构化需求回传到终端标准输出（同时自动写入剪贴板双保险）。

拿到用户选定的路线后，**回到标准流程第 6 步（`start` → `understand` → 用户确认 → `plan` → `origin-smoke` → `render` → `verify`）**，选择器只负责澄清意图，绝不跳过列角色核对与确认门禁。

## 成品展示与交付约束

- **禁止尝试将 Origin 窗口切到前台截图**：不要调用 `ShowWindow`、`SetForegroundWindow`、鼠标自动化或反复寻找后台 Origin 窗口。
- 向用户展示成品图时，读取或展示导出的 `result.png`（若要在 Antigravity Markdown Artifact 中内嵌展示该图片，必须先将 `result.png` 复制到当前会话的 `<Artifact Directory Path>` 下再引用绝对路径）；需要继续手动精修时，提示用户直接双击源数据旁交付文件夹中的 **`result.opju`**。

## Request only scoped Windows permissions

- Read the complete repository, selected table, and optional local reference image.
- Write only to the repository, the current user's Antigravity Skill directory (`~/.gemini/config/skills/agyplot`, or compatible `.agents/skills` / `.codex/skills` host directory), and the selected
  source file's parent folder for source-adjacent deliverables.
- Run the local launcher, PowerShell/Python subprocesses, and an EditaPlot-owned Origin instance in
  the same active interactive Windows user session.
- A normal host or Codex command may first run under an isolated account or Windows AppContainer sandbox. If the Origin worker returns
  `origin_codex_sandbox_context`, submit a formal, narrowly scoped local-execution request (`BypassSandbox: true` in Antigravity) for that
  exact `origin-smoke` or `render` command. Rerun it only if that exact request is approved, either
  by the user when prompted or by the configured auto-reviewer. Approval is not guaranteed,
  and this handoff is not a sandbox bypass. Never ask the user to copy the command into a separate
  PowerShell window or broaden the request to administrator or system-configuration access.
- Use network access only for repository download/update and locked dependency retrieval. Treat a
  user-scope winget Python installation as a separate system change that still requires explicit
  consent.
- Do not request administrator rights, mouse control, whole-drive write access, cloud upload of
  private inputs, or DCOM, registry, firewall, user-group, or Origin-installation changes. When
  Controlled Folder Access, an organization policy, cloud sync, or a read-only location blocks
  writes, request access only to the affected folder or ask for an explicit alternate output folder.

## Start with the beginner path

1. Reject unsupported platforms before installing anything. Support the secure CLI/dependency layer only
   on physical Windows 10/11 x64 with 64-bit CPython 3.11 or 3.12; recommend 3.12 for new installs.
   The locked Pillow version is 13.0.0; CPython 3.10 is no longer supported by this secure runtime.
   Target Origin/OriginPro 2021 and
   later through external `originpro`; Origin 2020b and earlier are unsupported by this route.
   Retain the complete CPython 3.10 + Origin 2024b / 10.15 record as historical evidence only.
   The current CPython 3.12.14 + Pillow 13.0.0 + Origin 2024b / 10.15.132 live regression covers
   six representative cases with smoke, complete artifacts, independent saved-project reopening,
   data/axis/physical-geometry readback, and re-exported PNG pixel identity checks. It does not
   verify every route or Origin version; Python 3.11 has no live-verification claim. Require the
   current workflow's smoke and artifact gates, and keep other 2021+ hosts capability-gated.
   State plainly that macOS (Intel/Apple Silicon), Linux, WSL,
   Wine/CrossOver, Parallels, and other VMs are unsupported in V1. `doctor` cannot reliably detect
   every VM, so ask the user to confirm a physical Windows host when that fact is unknown.
2. Locate `editaplot.cmd` in the installed Skill directory (`~/.gemini/config/skills/agyplot/editaplot.cmd`); when working from a cloned repository,
   use the repository-root `editaplot.cmd`. If only the Skill subdirectory was copied without `editaplot.cmd`, invoke
   `python "<skill目录>\scripts\bootstrap_editaplot.py" <subcommand>` with the exact same arguments. Use an absolute launcher path in commands. Do not make
   beginners select a Python executable or invoke `scripts/editaplot.py` directly.
3. Require the complete repository for first installation. Run repository-root
   `editaplot.cmd setup`; never instruct users to copy only `skill/agyplot`, because that omits
   the runtime. Read `references/runtime.md` for setup, discovery, and command details.
4. Reuse an existing compatible Python. For an older managed environment, rerun repository-root
   `setup` to select a compatible interpreter and rebuild only the project environment; retain the
   old environment under `.editaplot-venv.retained-*`, never change global Python, and never select
   retained backups as automatic runtime candidates. Missing compatible Python or failed dependency
   preparation must stop the upgrade, not run an older vulnerable Pillow as a fallback. If no
   compatible Python exists, explain in Chinese that installing Python
   is a system-level change. Run `winget show` first and explain the exact publisher, source, and
   agreements. Only explicit user confirmation permits a later non-interactive installation of
   `Python.Python.3.12` with user scope and x64 architecture. If winget is unavailable, provide the
   official python.org Windows installation instructions and wait for the user; never use an
   untrusted mirror or silently install Python.
5. Run `editaplot.cmd doctor` for each new workflow. Allow `doctor --repair` only for the reported
   project-local Python dependency repair. Keep all Python packages in `.editaplot-venv`. Treat
   Origin as a locally installed user-managed application; never install or modify it during repair.
6. Run `editaplot.cmd start <data-file>` for a new table. Add `--intent "<user intent>"` when the
   user states a goal. Treat its inspection and recommendation payload as internal working state.
   Use the original local source path exposed by the attachment. If the host provides only a
   temporary copied attachment and the original folder cannot be recovered, ask once for the intended
   local source/output folder before rendering; never guess an unrelated workspace destination.
7. After selecting a candidate template, run `editaplot.cmd understand <data-file>
   --template-id <id>` with the same confirmed mapping that will be used for planning. Group its
   result into a short checklist: data type; columns to draw; columns used only for support or
   validation; columns retained but not drawn; proposed figure elements; and calculations that
   will **not** be performed. Every source column must appear exactly once. If any item is
   `uncertain`, ask for a corrected mapping and run `understand` again; do not confirm or plan it.
8. Tell a beginner only: what was recognized, the best one to three chart choices, why they fit,
   and the smallest scientific decision still required. Do not dump an
   `inspect → recommend → understand → plan` pipeline or raw JSON unless they ask for technical
   detail.
9. Ask the user to confirm both a one-sentence scientific purpose and the concise element checklist.
   Freeze the exact `proposal_hash`, approved derived-item IDs, and resolved ambiguity choices in
   `--semantic-confirmation-json`. Never reuse a confirmation after the source, mapping, purpose, or
   proposal hash changes. If an older frozen plan reports `analysis_changed`, rerun `understand`,
   obtain fresh confirmation, and regenerate the plan; never hand-edit its JSON to bypass the gate.
   When confidence is low, candidate margins are small, roles or units are
   ambiguous, or a display transformation is proposed, ask only the additional focused questions
   needed.
10. If the user supplies a reference figure, first run `reference-inspect`. The agent may then describe
   only its panel/mark/encoding/layout/style grammar in the strict ReferenceFigureSpec JSON and run
   `reference-review`; the runtime performs no OCR or model inference. Show the adopted and rejected
   features, bind every essential mark to confirmed renderable user data, and obtain a separate
   hash-bound confirmation. Never copy reference values, labels, fits, phase assignments, author
   text, logos, watermarks, or the bitmap into the Origin project. Prefer verified
   `template_adaptation`; keep `controlled_composition` blocked until that exact composition has
   passed the full Origin evidence gate. A reference cannot add missing evidence or change the
   confirmed scientific element list.
   Treat style inferred from the reference as a suggestion, not as the user's instruction. Ask
   the user to choose one of three modes: keep the verified template default; use a confirmed,
   allow-listed approximation suggested by the reference; or provide exact custom values. For the
   exact mode, ask separately for colors, physical line width, fill transparency, page size, and
   legend visibility, frame, or position. An explicit user choice has precedence over a conflicting
   reference token. Freeze each reference suggestion as `applied`,
   `retained_template_default`, or `rejected`; never claim a request was applied unless the selected
   template has the same verified preview/Origin route and the required Origin object readback.
11. When color is user-selectable, run `editaplot.cmd palettes --template-id <id>`, show
   `assets/palettes/palette-selector-public.zh-CN.png`, and recommend no more than two compatible
   `palette_id` values. Read `references/palettes.md` before freezing one.
12. Internally freeze the confirmed choice with `editaplot.cmd plan`; never hand-edit a plan or write
   a decision back to the source file. For an exact XPS request, write the confirmed values to a
   separate JSON object and pass its path with `--visual-style-json`. The supported exact fields are
   `series_colors`, `line_width_pt`, `fill_transparency_percent`, `page_size_cm`, `legend_visible`,
   `legend_position`, and `legend_frame`. Invalid explicit fields or values must fail fast and be
   corrected with the user; never silently discard them or fall back to a reference/default style.
   The render command copies this approved plan into the final output folder as `render-plan.json`.
13. Treat Origin readiness as technical state only. Doctor performs read-only discovery of
    `Origin.Application`, `Origin.ApplicationSI`, installed candidates, Python, `originpro`, and
    `OriginExt`; it never launches Origin and `ready_for_render` never means a live connection
    succeeded. If the default launch registration is present, proceed to the real pre-render smoke
    without asking the user to open Origin or confirm it again. Keep beginner output to one to three
    plain-language sentences; leave CLSIDs, registry views, candidates, and stages in JSON.
    Read the redacted `origin_execution_context` separately from `ready_for_render`. A
    `codex_sandbox` status requires the exact-command approval handoff (`BypassSandbox: true` in Antigravity) above before COM is called;
    only an approved request may be rerun. Auto-review evaluates that individual request and does
    not pre-grant Origin access. An `unknown` Windows execution context is fail-closed and is not an
    approval request: stop before COM and report that the current Windows identity could not be
    verified.
14. Run `editaplot.cmd origin-smoke --output-dir <unique-smoke-directory>` with
    `launch_isolated`: start and own a dedicated Origin instance, perform the live smoke and version
    handshake, then apply the template capability decision. This command is mandatory after planning
    and before formal rendering. `attach_existing` is an explicit advanced mode only; never reset,
    overwrite, or close a user-owned project, and detach instead of exiting. Report failures by
    technical stage and next step without speculation.
    Never use mouse automation or provide application patches or bypass instructions. The runtime
    must attempt to clean a partial EditaPlot-owned activation and may try one fresh isolated
    instance for a retryable startup code only if cleanup succeeds. Cleanup failure returns
    `origin_activation_cleanup_failed` and stops. It must then wait with `sec -poc 30` and confirm
    `run.isOCready()` before reading the version or creating a project. Never loop, switch to
    `ApplicationSI`, edit DCOM/registry permissions, or tell a beginner to run the whole workflow as
    administrator. After the automatic attempt is exhausted, request approval for at most one retry
    in the same active Windows-user context and use a fresh empty sibling smoke directory so the
    first report remains intact. `origin_com_class_not_registered` and
    `origin_com_activation_access_denied` stop without automatic retry. Do not force-terminate a
    Python worker merely because it has run for a long time: it may own a hidden Origin instance.
    Preserve diagnostics and report the last progress stage before proposing any user-controlled
    cancellation.
    Keep the sandbox approval handoff distinct from an activation retry: the former happens before
    COM, while the latter is available only after the bounded activation/cleanup policy has run.
    When primary activation and cleanup both fail, expose only
    `primary_activation_code`, `primary_activation_stage`, `cleanup_error_code`, and
    `cleanup_error_stage`. Never include a Windows account name, local path, raw HRESULT, or raw COM
    text in that structured diagnostic payload, and never retry because both pairs are present.
    Current EditaPlot workers serialize only their active `origin-smoke` / `render` Origin section
    within one signed-in Windows session; data inspection, recommendation, and planning may remain
    concurrent. Respect `origin_job_queue` progress, which is emitted immediately when waiting and
    then about every 30 seconds. Ordering is not guaranteed to be strict FIFO. The 30-minute limit
    applies only to the waiting job: it stops that waiter without killing or interrupting the active
    holder. Do not submit a duplicate while a queue message is visible. Manual scripts, older
    EditaPlot releases, and unrelated programs are outside this coordination boundary.
15. Only after that smoke passes, render an allowed template route with
    `editaplot.cmd render <plan>`. Keep an EditaPlot-owned Origin instance open after success unless
    the user requests otherwise. By default, let the runtime create a direct sibling of the source
    file named `<source_stem>_EditaPlot_YYYYMMDD_HHMMSS`; keep all formal artifacts in that folder.
    Do not redirect ordinary runs to the repository, Skill directory, current working directory, or
    a shared global output folder. Use `--output-dir` only when the user explicitly requests another
    location.
16. Run `editaplot.cmd verify <output-directory>` against that source-adjacent folder and perform
    human visual QA. If smoke or render fails, a Python preview or standalone PNG/PDF/SVG is only
    a preview and must not be presented as completed Origin work. Formal success requires the
    editable OPJU, PNG, PDF, TIF, object readback, and human visual QA together.

Before any render, read `references/origin-safety.md`, `references/figure-contract.md`, and
`references/verification.md`. For a new table or chart decision, read
`references/data-contracts.md`, `references/chart-selection.md`,
`references/not-covered.md`, and `references/semantic-understanding.md`. When a reference image is supplied, also read
`references/reference-figures.md`.

## Keep scientific decisions with the user

- Treat the original data file as immutable. Never overwrite it, fill missing source columns, or
  invent measurements. Permit helper columns only in memory or the editable Origin project.
- Classify every source column before planning as primary render, secondary render, support-only,
  retain-not-render, or uncertain. Support-only and retained columns cannot become visible through
  a reference image. An unknown numeric column is a question, not another automatic curve.
- Distinguish scientific analysis from display transformation. Never silently normalize, smooth,
  fit, remove outliers, calculate error bars, identify phases, or infer material peaks.
- For GSAS/GSAS-II Rietveld data, distinguish Observed, Calculated, optional Background, supplied
  Difference, explicit Phase positions, and non-rendering control/diagnostic columns. Preserve an
  upstream Publication `Diff` exactly; never apply a second display offset.
- For XPS, keep cosmetic preferences separate from the scientific contract. A user may explicitly
  request exact series colors, physical line widths, fill transparency, a safe page/aspect ratio,
  and legend show/hide, borderless, or position choices. Apply only fields supported and read back
  by the selected verified XPS renderer; otherwise retain the default or reject the field visibly.
  Neither a user style request nor a reference image may change source values or column roles, the
  high-to-low binding-energy axis contract, component identity, residual disposition, or the
  verified single-region `set_fill_area(..., type=9)` / `-pfm 3` fill implementation.
- For FLIM, use `flim_phasor` for upstream G/S coordinates with optional groups. Keep every point,
  including points outside the reference semicircle. Confirm the mathematical semicircle helper;
  preserve equal physical G/S scales. Do not infer lifetimes, fit decays, unmix or cluster.
- For supplied event times, use `event_raster` with explicit Time/unit, Trial and Condition. Confirm
  source-order trial ordinals; blank Time entries declare inventory, not events at zero. Preserve
  every event and empty lane, and retain zero-event conditions in the borderless outside legend.
  Never detect events, calculate PSTH/rates or reorder trials by response. Read the event-table
  section of `references/data-contracts.md`; only condition-compatible palettes may replace the default.
- For SHAP, accept only externally precomputed per-sample contributions. Never train a model or
  invoke SHAP. Mean |SHAP| and optional group percentages may only summarize those supplied rows
  with the allow-listed formulas recorded in the semantic proposal and explicitly approved; never
  invent contributions or silently reorder features.
- When the user requests separate importance bars, a beeswarm and a two-level contribution ring,
  select `shap_dashboard`. Require explicit Feature Group, confirm feature/group percentages using
  one total Mean |SHAP| denominator, and offer blue–white–wine, purple–green–yellow, or red–yellow–blue.
  Freeze the selection as mapping plot_mode `dashboard_blue_red`, `dashboard_viridis`, or
  `dashboard_red_blue`; do not substitute a general categorical palette for this continuous scale.
- Confirm unknown units, error semantics, percentage denominators, meaningful order, dual axes,
  and any other choice that can change the claim.
- Recommend from the scientific question and data structure, not aesthetics alone. Refuse a
  misleading chart even when technically renderable.
- Keep template route status (`verified`, `experimental`, or `unsupported`) separate from current
  host compatibility (`verified`, `compatible_unverified`, or `blocked`). Never relabel a
  `compatible_unverified` Origin version as verified; continue only when its smoke succeeds and the
  selected template's required capabilities are available.
- Reject decorative 3D. Require a scientifically meaningful third axis; keep a new 3D route
  experimental until Z-axis, camera, OpenGL type, source mapping, four exports, editable OPJU,
  readback, and visual QA pass.
- 对于我们已验证的 `density_ridgeline3d`，只接受 2–6 个真实带单位条件的 mixed-wide
  六角色表：上游提供同语义同单位的实线/虚线预计算密度，并为每组提供恰好一个 `Focal X`。
  焦点固定为 Z=0 基线 locator；不要计算 KDE、峰值、阈值、交点或焦点。当前主机还必须先通过
  实时 smoke 与 `OPEN_GL_3D` 能力检查，不能只凭模板已验证就跳过主机门禁。
- Do not send selected files to any additional network service or include them in public artifacts.
  A file explicitly provided through Antigravity or Codex remains subject to the user's host account,
  organization, and retention policies; do not claim the Skill can override those policies.
- Before inspecting medical data or reference images, require the user to confirm that the material
  follows their institution's rules, is deidentified, and has been checked for burned-in text.
- Treat `panel-plan` as a deidentification-aware layout and evidence gate, not an OCR, PHI detector,
  medical image editor, or merged editable Origin project. Preserve every verified subproject.

## Apply the publication-informed contract

For supplied time–frequency tables, choose `time_frequency` only when time, frequency and value
columns explicitly state their units and form a complete uniform grid. Preserve both coordinate
directions and every cell; use the numeric physical-axis route, not categorical `heatmap`.
The route shows sequential value magnitude with a detached scale; it performs no FFT/STFT/wavelet,
filtering, interpolation, baseline or dB conversion. A raw EEG voltage table needs upstream
processing, not an invented frequency column. Read `references/data-contracts.md` for the input
and unit contract; confirm any extra columns instead of silently drawing them.

For multichannel EEG or fluorescence traces already supplied as a table, choose `signal_stack`.
Require explicit Time/Channel/Amplitude roles and units, keep every observation and the channel
order, and confirm the additive display offsets and common unit ruler. Channel/ROI identities
remain text, including leading zeros. Do not filter, align, center, normalize, infer events or
decode acquisition files. Direct names and the ruler live outside the true time-axis data range.

- Make every chart defend one explicit conclusion or evidence role.
- Use a white background, Arial, restrained color families, clear hierarchy, and no rainbow palette,
  decorative 3D, or unjustified grid.
- Derive physical Origin dimensions from chart type, data density, series count, and label length.
  Keep fixed size only for a profile that explicitly requires it, such as legacy fixed C 1s.
- Convert documented point, line-width, and page-size units correctly. Never copy small journal-page
  font values directly into Origin API fields; read back the resulting axis and text objects.
- Keep each condition's color consistent across related panels. Freeze palette IDs and exact HEX
  values, allowed modes, safe category count, and accessibility constraints into the plan.
- Let an explicit user style request outrank a style token inferred from a reference image. Color,
  line-width, transparency, page/aspect, and legend requests are still capability-gated and must be
  classified as applied, retained default, or rejected before rendering.
- Do not let a reference image or unverified cosmetic preference silently redefine semantic color
  mappings for XPS components, signed effects, heatmaps, diagnostic lines, confusion matrices, or
  similar evidence. An explicit replacement is allowed only through that route's independently
  verified override with exact series mapping and readback.
- Give every medical panel one distinct evidence role. Freeze a shared condition-to-color map before
  composing quantitative panels; require explicit semantic confirmation for a shared legend.
- Prefer editable labels and Origin objects. A Python preview or embedded bitmap is not an Origin
  deliverable.
- Call the result “publication-informed,” never “Nature compliant” or journal-approved.

## Report the result in plain language

Return the recognized data shape and roles, selected chart and alternatives, confidence and confirmed
transformations, source-adjacent output folder, copied plan, OPJU/PNG/PDF/TIF paths,
validation/readback paths, and any remaining human check. For a beginner, translate internal
identifiers into natural language, summarize environment state in one to three sentences, and put
technical paths after the concise outcome.

## Load detailed references only as needed

- `references/runtime.md`: launcher, setup, Python discovery, CLI commands, and artifacts.
- `references/chart-selection.md`: chart families, ranking rules, and support levels.
- `references/not-covered.md`: 17 chart types not covered by current Origin routes; check before attempting an unfamiliar named chart.
- `selector/selector.py`: 45-chart visual selector (`--artifact <path>` for Antigravity Side-Pane HTML Artifact, or loopback HTTP server for built-in browser).
- `references/data-contracts.md`: accepted layouts, column semantics, and repair guidance.
- `references/semantic-understanding.md`: per-column use, element checklist, derived-data lineage,
  and the hash-bound confirmation gate.
- `references/reference-figures.md`: safe reference grammar, bindings, adaptation limits, and
  separate confirmation.
- `references/figure-contract.md`: evidence logic, visual hierarchy, typography, and color rules.
- `references/origin-safety.md`: local Automation and verified-API guardrails.
- `references/verification.md`: mandatory artifacts, readback, and visual QA.
- `references/showcase.md`: neutral demonstration data and gallery policy.
- `references/palettes.md`: Chinese palette selector, compatibility, and accessibility limits.
