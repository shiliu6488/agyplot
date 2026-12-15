# Antigravity 快速上手说明（AgyPlot）

> **一句话总结**：把 CSV / TXT / XLS / XLSX 实验表格拖给 Google Antigravity，它自动理解每列含义、让你点选或确认图型，然后驱动本机 Origin / OriginPro 生成**双击就能接着改的 `result.opju` 工程文件**，同时导出高分辨率 `PNG`、`PDF`、`TIF` 并完成对象反读核验。

---

## 一、运行前提（开始前确认这三件事）

1. **Windows 10 / 11 x64 实体电脑**（Origin 是 Windows 桌面软件；macOS、Linux、WSL 及虚拟机不支持）。
2. **本机已装好 Origin 或 OriginPro**（兼容目标 2021–2026b；日常画图**不需要**提前打开 Origin 窗口，程序会自动启动隔离实例）。
3. **64 位 Python 3.11 或 3.12**（推荐 3.12；依赖库全部装在本项目的 `.editaplot-venv` 里，绝不污染你的全局 Python）。

---

## 二、安装（只需一次）

直接把下面这段话发给 Antigravity：

```text
请帮我安装当前仓库里的 AgyPlot（EditaPlot Antigravity 适配版）：
保留完整仓库（含 runtime），运行根目录 editaplot.cmd setup 和 doctor，把 Skill 安装到 Antigravity 的全局技能目录（~/.gemini/config/skills/agyplot）。
优先复用本机已有的 64 位 Python 3.11/3.12；若需要安装 Python 先征得我同意；若 PyPI 下载过慢可切换清华 TUNA 或阿里云官方镜像。
不要安装或修改 Origin，不要改注册表、DCOM 或申请管理员权限。完成后用中文告诉我环境是否就绪。
```

或者自己在仓库根目录打开 PowerShell 跑两条命令：

```powershell
.\editaplot.cmd setup
.\editaplot.cmd doctor
```

- `setup` 会自动把技能安装到 Antigravity 全局配置目录 `~/.gemini/config/skills/agyplot`，并写入指向本仓库 `runtime/` 的本地配置。
- 安装完成后，在新的 Antigravity 对话轮次即可自动识别并加载 `agyplot` 技能（无需配置工作区也能全局生效）。

---

## 三、三种最常用画图姿势

### 姿势 1：只有数据，不知道画哪种图（45 图可视化点选）

直接在 Antigravity 对话框里说：

```text
我有一份实验数据，但还没想好画什么图，请打开 AgyPlot 的 45 图选择器让我点选。
```

Antigravity 会在右侧 **Artifacts 侧栏**直接生成内嵌 45 张真机 Origin 示例图的交互式选择器（或通过内置浏览器打开本地页面）。点中任意一张图，右侧立即显示：
- **你的表格需要哪几列**
- **哪些计算它不会替你乱做**（不编数据、不擅自平滑、不替你拟合）
- **兼容的中文科研配色**

点「复制提示词」（或「发送给 Antigravity」）发回对话并附上表格即可。

### 姿势 2：已经明确想画哪种图

把数据文件路径发给 Antigravity，然后说：

```text
请用 AgyPlot 帮我把这份数据画成分组箱线图并叠加原始观测点。
不要修改原文件；先用中文告诉我每列用途、推荐配色、最终图形元素和不会自动进行的计算，等我确认后再调用本机 Origin 绘图并核验 OPJU、PNG、PDF、TIF。
```

### 姿势 3：手头有一张顺眼的论文参考图，想用自己的数据复刻风格

把**参考图**和**你的数据表格**一起提供给 Antigravity：

```text
请用 AgyPlot 参考这张图的版式、配色与线宽风格，只用我自己的表格数据在 Origin 中作图。
不要复制参考图的数据、文字、拟合结果、Logo 或水印。请先列出「采用、保留模板默认、拒绝、仍需确认」的样式清单，我的明确选择优先于参考图，等我确认后再绘图。
```

---

## 四、关于 Antigravity 沙箱权限弹窗（为什么点一下批准就行）

Antigravity 默认在安全的 Windows AppContainer 沙箱内跑终端命令：
- **只读分析、推荐图型、生成侧栏 45 图选择器**都在沙箱内静默完成；
- 当真正需要启动本机 **Origin COM 实例**（`origin-smoke` 和 `render`）或在工作区外的源数据旁创建输出文件夹时，Antigravity 会只针对**那一条精确命令**弹出沙箱外执行确认（`BypassSandbox`）。批准即可，**全程不需要管理员权限，不需要修改注册表或 DCOM，也不需要你自己开外部 PowerShell 复制粘贴命令**。

---

## 五、交付产物在哪儿？

画完后，在你的**原始数据文件旁边**会自动新建一个带时间戳的交付文件夹 `<数据文件名>_EditaPlot_<时间戳>/`（原始数据文件分毫不改）：

- **`result.opju`**：**核心可编辑 Origin 工程文件**，双击打开即可在 Origin 里任意微调字体、图例、轴范围和曲线样式
- **`result.png` / `result.pdf` / `result.tif`**：汇报、Word 插图与期刊投稿常用位图/矢量图
- **`origin_verify_report.json` & `render-plan.json`**：Origin 对象反读核验报告与可复现绘图方案
