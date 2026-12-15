# AgyPlot Workspace Guidelines

This repository contains **AgyPlot**, an Apache-2.0 derivative of [`hang-jin/editaplot`](https://github.com/hang-jin/editaplot) adapted for **Google Antigravity** on physical Windows 10/11 x64 hosts with local Origin / OriginPro (2021–2026b compatibility target).

- When helping a user install, diagnose, or plot scientific data with Origin from this workspace, read and follow `skill/agyplot/SKILL.md`.
- Always invoke the repository-root launcher `.\editaplot.cmd` (or `python skill/agyplot/scripts/bootstrap_editaplot.py`) rather than calling `editaplot.py` with an unverified global Python.
- Respect Antigravity's terminal sandbox boundaries: run read-only diagnostics, table understanding, planning, and `selector --artifact` inside Standard Sandbox Mode first; request `BypassSandbox: true` only for individual commands that require PyPI/global-skill writes (`setup`) or interactive Windows desktop COM activation (`origin-smoke`, `render`) or user folders outside the active workspace.
- Never modify the user's source data table, never fabricate measurements/fits/statistics, and never request administrator privileges or DCOM/registry changes.
