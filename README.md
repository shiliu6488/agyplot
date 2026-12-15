<div align="center">
  <img src="runtime/src/origin_sciplot/resources/app_icon.png" width="64" alt="AgyPlot 图标">
  <h1>AgyPlot</h1>
  <p><strong>在 Google Antigravity 里，把科研表格画成可继续编辑的 Origin 图</strong></p>
  <p>基于 <a href="https://github.com/hang-jin/editaplot">hang-jin/editaplot</a> 的二次创作 · Apache-2.0</p>
  <p>
    <img alt="Apache-2.0 开源" src="https://img.shields.io/badge/license-Apache--2.0-0f766e?style=flat-square">
    <img alt="Google Antigravity Skill" src="https://img.shields.io/badge/Google%20Antigravity-Skill-1d4ed8?style=flat-square">
    <img alt="Windows 10/11 x64" src="https://img.shields.io/badge/Windows-10%2F11%20x64-315b7d?style=flat-square">
    <img alt="Python 3.11–3.12" src="https://img.shields.io/badge/Python-3.11%E2%80%933.12-315b7d?style=flat-square">
    <img alt="Origin 2021–2026b 兼容目标" src="https://img.shields.io/badge/Origin-2021%E2%80%932026b%20target-2563eb?style=flat-square">
    <a href="https://github.com/shiliu6488/agyplot"><img alt="AgyPlot GitHub Stars" src="https://img.shields.io/github/stars/shiliu6488/agyplot?style=social&label=AgyPlot"></a>
    <a href="https://github.com/hang-jin/editaplot"><img alt="上游 EditaPlot GitHub Stars" src="https://img.shields.io/github/stars/hang-jin/editaplot?style=social"></a>
  </p>
  <p><a href="#三步开始安装与使用">三步开始</a> · <a href="ANTIGRAVITY_GUIDE.md">Antigravity 速查手册</a> · <a href="docs/gallery.md">45 张实机示例图库</a> · <a href="docs/palette-guide.md">科研配色卡</a> · <a href="README.en.md">English</a></p>
</div>

## 这是什么

把实验表格（CSV、TXT、XLS、XLSX）交给 **Google Antigravity**（同时兼容 Codex、Claude Code、豆包工作等 Agent），它会先只读分析每一列用途、向你推荐或让你点选图形、等你确认科学目的与元素清单，再调用本机已安装的 **Origin / OriginPro** 自动完成作图与对象反读核验。

**最终交付的不是一张死图片，而是位于源数据旁的可继续编辑 Origin 工程文件（`result.opju`）**，并同步导出高分辨率 `PNG`、`PDF`、`TIF` 与 `origin_verify_report.json` 核验报告。双击 `result.opju` 即可在 Origin 中随时微调曲线、坐标轴、字体和图例。

使用前请先明确三条边界：

- **仅支持 Windows 10 / 11 x64 实体电脑**：Origin 是 Windows 桌面软件，macOS、Linux、WSL、Wine/CrossOver、Parallels 及其他虚拟机均不支持。
- **本机需自行装好 Origin / OriginPro**：本项目只调用你电脑上已有的 Origin（目标兼容 2021–2026b），日常使用无需提前打开 Origin 窗口，也绝不会替你安装或修改 Origin。
- **严守科研数据真实性边界**：原始数据文件全程只读，不覆写原文件、不编造缺失列、不擅自平滑、不删离群值、不替你拟合分峰或训练模型、不自动添加显著性星号。

---

## 真机 Origin 成图效果预览

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/xps-fit.png"><img src="assets/gallery/xps-fit.png" width="420" alt="真实 Origin XPS 原始谱与已提供分峰，合成教学数据"></a><br>
      <strong>XPS 原始谱与已提供分峰</strong><br>
      <sub>按实际列展示背景、包络和组分，高结合能到低结合能坐标，不补造缺失峰。</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/medical-grouped-box.png"><img src="assets/gallery/medical-grouped-box.png" width="420" alt="真实 Origin 分组箱线图与原始观测点，合成教学数据"></a><br>
      <strong>分组箱线图叠加原始观测点</strong><br>
      <sub>同时呈现组间分位数分布与逐个样本观测点。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/shap-dashboard-blue-red.png"><img src="assets/gallery/shap-dashboard-blue-red.png" width="420" alt="真实 Origin SHAP 特征重要性、分组贡献环图与蜂群分栏，合成教学数据"></a><br>
      <strong>SHAP：重要性、双层分组环图与蜂群</strong><br>
      <sub>使用上游已提供的逐样本 SHAP；绘图层不训练模型。</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="assets/gallery/heatmap-dense-30x30.png"><img src="assets/gallery/heatmap-dense-30x30.png" width="420" alt="真实 Origin 30乘30高密度热力图与独立色标，900个合成教学源值"></a><br>
      <strong>30 × 30 高密度热力图与独立色标</strong><br>
      <sub>保留全部 900 个源值与行列顺序，不插值、不自动层次聚类。</sub>
    </td>
  </tr>
</table>

以上示例均使用合成教学数据由真实 Origin 2024b 生成并人工复核，不代表真实实验测量或临床结论。

➡️ **[浏览全部 45 条绘图路线图库 →](docs/gallery.md)** · **[荧光 / EEG 研究信号说明](docs/research_signals.md)**

---

## 覆盖能力与明确边界

### 已验证的 45 条公开绘图路线

| 研究方向 | 支持的图形路线 | 数据样例与文档 |
|---|---|---|
| 材料、光谱与热分析 | XPS 扫描/分峰（`xps`）、XPS 多样品对比（`xps_compare`）、XRD 与 GSAS/GSAS-II Rietveld 精修（`xrd`）、XAS（`xas`）、FTIR/IR（`ftir`）、NMR（`nmr`）、DSC（`dsc`）、PL/TRPL（`pl`）、UV–Vis 与可选 Tauc 插图（`uv_vis`） | [XPS 模板](runtime/templates/xps/data_template.csv) · [XRD 精修样例](runtime/templates/xrd/example_gsas_publication.csv) |
| 电化学与三维物理轨迹 | EIS Nyquist（`eis`）、CV 循环伏安（`cv`）、LSV 线性扫描（`lsv`）、三维多条件 Nyquist 轨迹（`trajectory3d`）、三维双密度脊线与基线焦点（`density_ridgeline3d`） | [图库](docs/gallery.md) |
| 通用统计、关系与网络 | 分组柱状图（`bar`）、横向长标签条形图（`horizontal_bar`）、堆叠柱图（`stacked_bar`）、百分比组成（`percent_stacked_bar`）、饼图（`pie`）、桑基图（`sankey`）、多阶段环形有向加权网络（`circular_network`）、多组散点（`scatter`）、气泡图（`bubble`）、误差折线（`line_error`）、多系列趋势（`trend`）、雷达图（`radar`） | [带误差柱图](runtime/templates/bar/data_template.csv) |
| 分布、效应与矩阵 | 分组箱线叠加原始点（`grouped_box`）、小提琴图（`violin`）、Raincloud 雨云图（`raincloud`）、原始观测点与中位数（`raw_summary`）、固定分箱直方图（`histogram`）、效应量森林图（`forest`）、分类与高密度热力图（`heatmap`） | [分组箱线](runtime/templates/grouped_box/data_template.csv) · [热力图](runtime/templates/heatmap/data_template.csv) |
| 医学与机器学习评估 | ROC / PR 诊断曲线（`diagnostic_curve`）、校准曲线（`calibration_curve`）、临床决策曲线 DCA（`decision_curve`）、混淆矩阵（`confusion_matrix`）、Bland–Altman 一致性（`bland_altman`）、配对纵向轨迹（`paired_trajectory`）、复合预计算 SHAP（`shap_summary`）、SHAP 双层分组环图看板（`shap_dashboard`） | [SHAP 看板模板](runtime/templates/shap_dashboard/data_template.csv) |
| 荧光、EEG 与研究信号 | FLIM G–S 相量图（`flim_phasor`）、多通道轨迹与共同幅度尺（`signal_stack`）、时间–频率物理矩阵（`time_frequency`）、试次事件栅格（`event_raster`） | [研究信号契约](docs/research_signals.md) |

### 明确不支持的 17 种图表（点名即告知，不硬试）

Origin 本身支持下列图表，但当前 Skill 未内置对应路线。当你点名要求时，Agent 会直接坦诚说明并给出可行替代，不会浪费几分钟硬跑失败：

| 类别 | 当前无自动化路线的图型 |
|---|---|
| 基础统计 | 面积图、ECDF 经验累积分布图、Q-Q 图 |
| 专业谱图 | 三元相图（Ternary）、**生存曲线（Kaplan-Meier）** |
| 多维与特殊坐标 | 断轴图（可在生成 `.opju` 后双击进 Origin 手动加断轴）、极坐标 / 风向玫瑰图、成对关系图、平行坐标图、矩阵散点图 |
| 三维与表面 | 等高线图、3D 曲面图、3D 条形图、3D 体绘图、3D 切片图、3D 矢量场图、3D 等值面图 |

> **PCA / t-SNE / UMAP 可以画**：只需你先在 Python / R 里算好二维坐标与分组列，即可用 `scatter` 路线绘制出版级分组散点图；本工具不替原始矩阵做降维。

---

## 三步开始：安装与使用

### 1 / 安装到 Google Antigravity

克隆或完整解压本仓库（**必须保留完整仓库及 `runtime/`，不要只复制 `skill/agyplot` 子目录**），在仓库根目录运行：

```powershell
git clone https://github.com/shiliu6488/agyplot.git
Set-Location agyplot
.\editaplot.cmd setup
.\editaplot.cmd doctor
```

不会用 Git 的话，在 GitHub 页面点 **Code → Download ZIP**，完整解压后在根目录运行后两条命令即可。

也可以直接对 Antigravity 说：

```text
请在当前仓库根目录运行 editaplot.cmd setup 和 doctor 安装 AgyPlot：
优先复用本机已有的 64 位 Python 3.11/3.12（需要装 Python 时先征得我同意），把 Skill 安装到 Antigravity 全局技能目录 ~/.gemini/config/skills/agyplot。
若 PyPI 下载过慢可切换清华 TUNA 或阿里云官方镜像。不要安装或修改 Origin，不要修改注册表、DCOM 或申请管理员权限。
完成后用中文告诉我环境是否就绪。
```

<details>
<summary><b>Skill 安装目录探测顺序（多 Agent 兼容）</b></summary>

`setup` 会自动探测并打印实际安装目标，不再像上游默认写死 `~/.codex/skills` 导致 Antigravity 看不到：

1. 环境变量 `ANTIGRAVITY_SKILL_DIR` 或 `EDITAPLOT_SKILL_DIR`（显式指定最优先）
2. `GEMINI_CONFIG_DIR/skills/agyplot` 或 **Antigravity 全局技能目录 `~/.gemini/config/skills/agyplot`**
3. `~/.agents/skills/agyplot`（若存在）
4. 其他已存在的 Agent 目录（Claude Code `~/.claude/skills`、豆包工作 `%LOCALAPPDATA%\Doubao\...\.user_skills`、Codex `$HOME\.codex\skills`）

</details>

<details>
<summary><b>国内网络安装依赖慢或报 dependency_install_timeout</b></summary>

首次创建项目专属 `.editaplot-venv` 需下载 10 个锁定依赖包（约 45 MB，Pillow 13.0.0 等版本由 `requirements-runtime.lock` 严格钉死）。若官方 PyPI 直连缓慢或达到 900 秒超时（`dependency_install_timeout`），Agent 会自动切换至清华 TUNA 或阿里云官方 PyPI 镜像重试（保持证书校验开启），你也可手动指定：

```powershell
$env:PIP_INDEX_URL = "https://pypi.tuna.tsinghua.edu.cn/simple"
.\editaplot.cmd setup
```

</details>

### 2 / 三种交互方式（含 45 图可视化选择器）

- **方式 A · 不知道画哪种图，点着选（Antigravity 原生侧栏选择器）**：
  直接对 Antigravity 说「**我有一份数据，还不确定画哪种图，帮我打开 45 图选择器**」。
  - Agent 可在标准沙箱内运行 `.\editaplot.cmd selector --artifact "<Artifact目录>\chart-selector.html"`，直接在 Antigravity 右侧 **Artifacts 面板**生成内嵌 45 张真机示例图的交互式选图器；
  - 也可在沙箱外启动 `python skill/agyplot/selector/selector.py`（监听 `http://127.0.0.1:17864/`），由内置 `browser` 子代理打开一键回传。
  - 点中任意图型，右侧即刻展示**表格所需列、科学边界与兼容配色**，点「发送给 Antigravity」或「复制提示词」即可回到标准核验流程。
- **方式 B · 已经明确目标图型**：
  附上数据路径并对 Antigravity 说：
  ```text
  请用 AgyPlot 只读分析这份表格，画分组箱线图并叠加原始观测点。
  先确认分组、纵轴单位、每列用途以及不会自动进行的计算，等我确认后再调用 Origin 绘图。
  ```
- **方式 C · 参考图样式与精确自定义**：
  支持**模板默认、参考图建议、精确自定义**三种模式，**你的明确选择优先于参考图**。你可以指定系列颜色、线宽、填充透明度、画幅比例以及图例显示/无框/位置；Agent 会逐项记录为采用、保留模板默认或拒绝，只有当前模板已验证且能在 Origin 中反读核实的样式才算采用，绝不复制参考图的数据、文字、物相或水印。

![中文科研配色卡](assets/palettes/palette-selector-public.zh-CN.png)

### 3 / 确认并收下可继续编辑的 Origin 成果

确认一句话科学目的与元素清单后，Antigravity 会依次执行 `plan` → `origin-smoke`（启动隔离专用 Origin 实例完成握手与最小闭环检查）→ `render` → `verify`（对象级反读核对坐标轴、字体、图层与导出像素一致性），并在**原始数据文件旁**生成 `<数据文件名>_EditaPlot_<时间戳>/` 交付文件夹：

| 交付文件 | 用途 |
|---|---|
| **`result.opju`** | **可继续编辑的 Origin 工程文件**，双击即可在 Origin 中自由精修 |
| `result.png` / `result.pdf` / `result.tif` | 高清预览插图、矢量投稿文件与期刊常用 TIF |
| `render-plan.json` & `origin_verify_report.json` | 冻结的可复现绘图计划与 Origin 对象反读核验报告 |

---

## 权限范围、Antigravity 沙箱协同与数据隐私

本项目只申请完成本地科研绘图的最小权限范围：

1. **读取**：完整仓库、你指定的表格数据及可选参考图；
2. **写入**：本仓库（创建 `.editaplot-venv`）、当前用户的 Antigravity Skill 目录（`~/.gemini/config/skills/agyplot`，或兼容的 `$HOME\.codex\skills`）以及原始数据所在父文件夹（新建时间戳交付目录，绝不覆盖源文件）；
3. **本地执行与沙箱协同**：Antigravity 默认在 Windows AppContainer 沙箱（`BypassSandbox: false`）中执行命令。只读诊断、数据列分析、方案冻结与侧栏选择器生成均在标准沙箱内完成；当调用 `origin-smoke` 或 `render` 检测到沙箱环境（返回 `origin_codex_sandbox_context`）时，Antigravity 会**只针对该条精确的 Origin 命令**发起受限本地执行确认（`BypassSandbox: true`），获批后在当前登录的 Windows 用户会话中启动专用 Origin 实例。**全程不需要管理员权限、不需要鼠标控制、不需要全盘写权限，也不需要修改 DCOM、注册表或防火墙**；无需手动复制命令去外部 PowerShell 执行。
4. **隐私与合规说明**：本地 Python 运行时与 Origin 自动化程序**不会主动把你的数据上传到网络**；但你主动提交给 Antigravity（或 Codex 等宿主）的文件仍受当前账号、组织与平台数据保留策略约束。涉及临床或隐私的医学数据与参考图在提交前必须按所在机构规范完成去标识化并检查烧录文字——本工具**不承诺自动发现 PHI**。详见 [PRIVACY.md](PRIVACY.md)。

---

## 致谢与项目渊源

**AgyPlot 是 [hang-jin](https://github.com/hang-jin) 开源项目 [EditaPlot](https://github.com/hang-jin/editaplot)（基于上游提交 `d93cd31`）面向 Google Antigravity 的二次创作适配版，遵循 Apache License 2.0。** 多宿主安装探测与交互选图体验亦参考了同生态二创项目 [chuspeeism/doubaoplot](https://github.com/chuspeeism/doubaoplot) 的优秀实践。

本项目最核心的科研绘图引擎与学术严谨性设计——**全部 45 条 Origin 绘图路线、只读数据契约、哈希绑定的语义确认门禁、每次成图后的 Origin 对象反读核验机制、54 份验证资产（45 张展示图）与 10 组科研配色**——均由上游作者 **hang-jin** 独立设计与实现，本适配版未改动任何底层绘图与验证逻辑。

我们所做的适配层工作集中在让它在 **Google Antigravity** 中开箱即用：

| Antigravity 适配内容 | 解决的实际痛点 |
|---|---|
| Antigravity 全局技能目录自动探测（`~/.gemini/config/skills/agyplot`） | 解决上游默认固定写入 `~/.codex/skills` 导致 Antigravity 无法识别技能的问题，并在 `--diagnose` 中透明输出目标路径与沙箱状态 |
| Antigravity Windows AppContainer 沙箱分级执行工作流 | 明确划分标准沙箱内只读分析与单命令 `BypassSandbox: true` COM 激活边界，彻底消除 AppContainer 下启动 Origin COM 碰壁或误改系统配置的问题 |
| 覆盖全部 45 条路线的双模交互式图表选择器 | 原生支持在沙箱内一键生成 Antigravity 右侧 Artifacts 独立选图面板（`--artifact`），同时保留 `127.0.0.1:17864` 内置浏览器实时回传与剪贴板双保险 |
| 模板级配色过滤、列角色报错提示与国内官方镜像自救 | 支持 `palettes --template-id` 过滤、报错直接提示合法角色/兼容配色，并在国内 PyPI 超时时安全切换清华 TUNA / 阿里云官方镜像 |

**如果这套工具帮你省下了反复调图的时间，请一定去给上游原项目 [hang-jin/editaplot](https://github.com/hang-jin/editaplot) 点一个 Star！**

<div align="center">
  <a href="https://github.com/hang-jin/editaplot"><img src="https://raw.githubusercontent.com/hang-jin/editaplot/metrics/assets/star-trend/stars.svg" width="760" alt="上游 EditaPlot GitHub Star 总数趋势"></a>
</div>

<p align="center"><sub>上图展示上游 EditaPlot 仓库的匿名聚合 Star 总数趋势，不收集或展示任何个人账号、用户名单或加星时间。</sub></p>

---

## 商标声明与开源许可

- **与 OriginLab 的关系**：本项目仅调用用户本机已安装的 Origin 或 OriginPro，不捆绑、不分发、不安装、不修改任何 OriginLab 软件或模板，与 OriginLab Corporation 无任何隶属、赞助或背书关系；Origin 与 OriginPro 为 OriginLab Corporation 的商标，仅用于说明软件兼容性。
- **开源许可**：以 [Apache License 2.0](LICENSE) 发布；相对上游仓库的逐项修改声明详见 [NOTICE](NOTICE)。
- **文档导航**：[Antigravity 快速上手](ANTIGRAVITY_GUIDE.md) · [安装与排障](docs/installation.md) · [中文快速教程](docs/quickstart.zh-CN.md) · [2021–2026b 兼容说明](docs/origin-2021-2026-compatibility.md) · [支持范围](SUPPORT.md) · [安全策略](SECURITY.md) · [隐私说明](PRIVACY.md)
