<h1 align="center">RR Site Roast</h1>
<p align="center"><strong>Roast the interface. Respect the people. Rebuild with evidence.</strong></p>
<p align="center">One portable AI skill for evidence-based website and digital product audits.</p>
<p align="center">
  <a href="https://roastandrebuild.com/"><img alt="Roast &amp; Rebuild website" src="https://img.shields.io/badge/Roast%20%26%20Rebuild-FF6A00?style=for-the-badge"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/License-MIT-353535?style=for-the-badge"></a>
  <a href="https://github.com/roastandrebuild/rr-agent-roast/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/roastandrebuild/rr-agent-roast?style=for-the-badge&amp;logo=github&amp;color=FF6A00"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills format" src="https://img.shields.io/badge/Agent%20Skills-Portable-353535?style=for-the-badge"></a>
</p>
<p align="center">
  <a href="#install">Install</a> · <a href="#use">Usage</a> · <a href="skills/rr-site-roast/SKILL.md">Skill instructions</a> · <a href="UNIVERSAL-PROMPT.md">Universal prompt</a>
</p>

---

## Choose your AI agent

**Agent Skills installation** — for compatible versions of the following coding agents:

<div align="center">
<table>
<tr>
  <td align="center" width="130"><picture><source media="(prefers-color-scheme: dark)" srcset="https://unpkg.com/@lobehub/icons-static-png@1.97.0/dark/openai.png"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/openai.png" width="44" height="44" alt="OpenAI Codex logo"></picture><br><strong>OpenAI Codex</strong></td>
  <td align="center" width="130"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/claude-color.png" width="44" height="44" alt="Claude Code logo"><br><strong>Claude Code</strong></td>
  <td align="center" width="130"><picture><source media="(prefers-color-scheme: dark)" srcset="https://unpkg.com/@lobehub/icons-static-png@1.97.0/dark/cursor.png"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/cursor.png" width="44" height="44" alt="Cursor logo"></picture><br><strong>Cursor</strong></td>
  <td align="center" width="130"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/gemini-color.png" width="44" height="44" alt="Gemini CLI logo"><br><strong>Gemini CLI</strong></td>
  <td align="center" width="130"><picture><source media="(prefers-color-scheme: dark)" srcset="https://unpkg.com/@lobehub/icons-static-png@1.97.0/dark/githubcopilot.png"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/githubcopilot.png" width="44" height="44" alt="GitHub Copilot logo"></picture><br><strong>GitHub Copilot</strong></td>
</tr>
</table>
</div>

**Universal prompt** — for chat assistants, including the following:

<div align="center">
<table>
<tr>
  <td align="center" width="130"><picture><source media="(prefers-color-scheme: dark)" srcset="https://unpkg.com/@lobehub/icons-static-png@1.97.0/dark/openai.png"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/openai.png" width="44" height="44" alt="ChatGPT logo"></picture><br><strong>ChatGPT</strong></td>
  <td align="center" width="130"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/deepseek-color.png" width="44" height="44" alt="DeepSeek logo"><br><strong>DeepSeek</strong></td>
  <td align="center" width="130"><picture><source media="(prefers-color-scheme: dark)" srcset="https://unpkg.com/@lobehub/icons-static-png@1.97.0/dark/grok.png"><img src="https://unpkg.com/@lobehub/icons-static-png@1.97.0/light/grok.png" width="44" height="44" alt="Grok logo"></picture><br><strong>Grok</strong></td>
</tr>
</table>
</div>

Native skill discovery depends on the host and version; use the [universal prompt](UNIVERSAL-PROMPT.md) when native skills are unavailable. These are intended usage options, not a claim of certified compatibility or affiliation. No host has been integration-tested in this release.

<sub>Brand icons from [Lobe Icons](https://github.com/lobehub/lobe-icons); badges by [Shields.io](https://shields.io/). Third-party marks belong to their respective owners and identify the platforms only.</sub>

---

**An evidence-first product quality skill by Roast & Rebuild.** Audit websites, web apps, local static exports and design screenshots. Turn findings into a prioritized, testable rebuild plan. Website: [roastandrebuild.com](https://roastandrebuild.com/).

## What makes this different

- One portable Agent Skills directory, plus a standalone prompt for chat-only assistants.
- Ten weighted pillars and 40 explicit criteria: UX, UI, accessibility, SEO, performance, conversion, agent readiness, maintainability, privacy/defensive assurance and localization/trust.
- 18 deterministic offline HTML checks with page/line evidence, five outcome states and explicit limitations; no network, API keys, or external packages required.
- Separate quality and evidence coverage. Withhold an overall grade when the primary journey or sufficient evidence is missing.
- Machine-readable reports, deterministic rubric calculator, before/after workflow, acceptance tests, and reproducible local examples.
- Read-only by default. No remote security scanning, arbitrary code execution, or automatic publishing. No built-in telemetry; your host agent may have its own data handling.

## Install

Download or clone this public repository. Copy the **whole** `skills/rr-site-roast` directory, not just its SKILL.md, into your agent's skills directory. Restart/reload the agent if needed.

| Host | Typical project-level destination |
|---|---|
| Codex | `.agents/skills/rr-site-roast/` |
| Claude Code | `.claude/skills/rr-site-roast/` |
| GitHub Copilot | `.github/skills/rr-site-roast/` |
| Cursor | `.cursor/skills/rr-site-roast/` or supported shared directory |
| Gemini CLI (versions supporting skills) | `.gemini/skills/rr-site-roast/` or supported shared directory |
| Other Agent Skills hosts | Their documented skills directory |
| Chat-only assistants | Paste `UNIVERSAL-PROMPT.md` and supply your artifacts |

Paths may vary by host/version. Check your host documentation. Some hosts share `.agents/skills/`. Native discovery and tools are host-dependent, not guaranteed on all AI agents. The standard is documented at https://agentskills.io/specification. GitHub CLI versions that support skill installation can use `gh skill install roastandrebuild/rr-agent-roast rr-site-roast` with appropriate agent/scope options (see `gh skill install --help`). No host was integration-tested in this release.

Clone the repository:

```sh
git clone https://github.com/roastandrebuild/rr-agent-roast.git
```

For a local project, for example (POSIX shell):

```sh
mkdir -p .agents/skills
cp -R /path/to/rr-agent-roast/skills/rr-site-roast .agents/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills
Copy-Item -Recurse C:/path/to/rr-agent-roast/skills/rr-site-roast .agents/skills/
```

## Use

Ask your agent in natural language (or use its skill invocation interface):

```text
Use rr-site-roast to review my website's mobile UX and SEO from these screenshots.
Use rr-site-roast to assess this local static export, and give me the top 5 fixes.
Use rr-site-roast to compare these two release reports with the same rubric.
Use rr-site-roast to plan a rebuild without changing my brand identity.
```

The skill chooses the appropriate evidence scope. Public website observations are limited to ordinary user-facing pages. Owner-provided assurance documents are reviewed defensively; this is not a penetration testing tool. For full runtime and business evaluation, provide screenshots, existing measurements and journey recordings. A static HTML audit cannot certify WCAG conformance, SEO results, security or live performance.

## Run without an AI

Python 3.9+; standard library only. From this repository:

```sh
python skills/rr-site-roast/scripts/audit_html.py examples/demo-site --summary
python skills/rr-site-roast/scripts/score_report.py examples/sample-report.json
python -m unittest discover -s tests -v
```

The HTML helper accepts a file or static export directory and outputs JSON to stdout; `--max-pages` controls sampling (1–200, default 50). It skips symlinks and common dependency folders, caps file reads at 1 MB, and doesn't execute JavaScript. `review` means a human/agent should check context; it is not a proven defect. Pass rate is not an overall audit grade. Exit 2 means no pages were checked or invalid arguments. The score calculator takes judgments already recorded against the rubric; it cannot validate the supporting evidence.

## Structure

```text
skills/rr-site-roast/
  SKILL.md
  scripts/          Offline HTML audit and rubric scoring
  references/       Rubric, measurement, agent readiness, assurance, rebuild
  assets/           Report template and JSON schema
UNIVERSAL-PROMPT.md  Chat-only version
examples/           Fictional HTML fixture and generated reports
tests/              Regression tests
.github/workflows/  Python CI
```

## Comparison and attribution

The public [janderswag/roast-skill](https://github.com/janderswag/roast-skill) is a repository audit oriented toward Claude Code, with six modules, verifier integrations and live browser checks. RR Site Roast is independently written and emphasizes cross-agent portability, product/UI/UX evaluation, evidence coverage, localization and agent usability. It is intentionally not a replacement for that project's security scanners or live instrumentation. No comparative benchmark has been performed; no affiliation is claimed.

## License

MIT (proposed for this release; verify ownership and licensing before publishing). Contributions should include reproducible evidence, tests and honest limitations. Do not submit private customer material.
