<p align="center">
  <a href="https://agents.roastandrebuild.com/skills/rr-site-roast/"><img src=".github/assets/banner.png" width="100%" alt="RR Site Roast: website audits by your AI agent, with evidence for every finding. Bars show the weight of its ten review areas."></a>
</p>

<h1 align="center">RR Site Roast</h1>
<p align="center"><strong>Roast the interface. Respect the people. Rebuild with evidence.</strong></p>
<p align="center">
  <a href="https://github.com/roastandrebuild/rr-agent-roast/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/roastandrebuild/rr-agent-roast?color=FF6A00"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-353535"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills format" src="https://img.shields.io/badge/format-Agent%20Skills-353535"></a>
</p>
<p align="center">
  <a href="#install">Install</a> · <a href="#use">Use</a> · <a href="#try-it-without-an-ai">Try it without an AI</a> · <a href="#what-it-checks">What it checks</a> · <a href="https://agents.roastandrebuild.com/skills/rr-site-roast/">Website</a>
</p>

---

RR Site Roast is an open-source skill that teaches an AI agent to audit websites, web apps, static exports and design screenshots. Each finding says how it is known, and the results become a prioritized, testable rebuild plan.

- **It can refuse to give a grade.** Quality and evidence are scored separately. Below 70% evidence, or if the main journey was not observed, there is no overall grade.
- **It reads, and changes nothing by default.** No remote security scanning, no automatic publishing, no telemetry of its own. Your AI agent may handle data in its own way.
- **Its scripts run offline.** 18 HTML checks and a score calculator, using only Python's standard library. No API keys.

## Install

1. Get the skill: [download the latest release](https://github.com/roastandrebuild/rr-agent-roast/releases/latest) or clone the repository.
2. Copy the **whole** `rr-site-roast` folder, not only `SKILL.md`, into your agent's skills folder.
3. Restart or reload your agent.

For Claude Code, on macOS, Linux or Git Bash, from your project folder:

```sh
git clone https://github.com/roastandrebuild/rr-agent-roast.git
mkdir -p .claude/skills
cp -R rr-agent-roast/skills/rr-site-roast .claude/skills/
```

In Windows PowerShell:

```powershell
git clone https://github.com/roastandrebuild/rr-agent-roast.git
New-Item -ItemType Directory -Force .claude/skills
Copy-Item -Recurse rr-agent-roast/skills/rr-site-roast .claude/skills/
```

For another agent, change the folder:

| Host | Typical project-level destination |
|---|---|
| Codex | `.agents/skills/rr-site-roast/` |
| Claude Code | `.claude/skills/rr-site-roast/` |
| GitHub Copilot | `.github/skills/rr-site-roast/` |
| Cursor | `.cursor/skills/rr-site-roast/` or supported shared directory |
| Gemini CLI (versions supporting skills) | `.gemini/skills/rr-site-roast/` or supported shared directory |
| Other Agent Skills hosts | Their documented skills directory |
| Chat-only assistants | Paste `UNIVERSAL-PROMPT.md` and supply your artifacts |

Folders can differ between versions, so check your agent's documentation.

> [!NOTE]
> The skill follows the open [Agent Skills format](https://agentskills.io/specification). No host has been integration-tested in this release. If you try one, [tell us how it went](https://github.com/roastandrebuild/rr-agent-roast/issues/new/choose).

<details>
<summary><strong>Supported options by platform</strong></summary>
<br>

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

These are intended usage options, not a claim of certified compatibility or affiliation.

<sub>Brand icons from [Lobe Icons](https://github.com/lobehub/lobe-icons); badges by [Shields.io](https://shields.io/). Third-party marks belong to their owners and only identify the platforms.</sub>

</details>

## Use

Ask in plain language:

```text
Use rr-site-roast to review my website's mobile UX and SEO from these screenshots.
Use rr-site-roast to assess this local static export, and give me the top 5 fixes.
Use rr-site-roast to compare these two release reports with the same rubric.
Use rr-site-roast to plan a rebuild without changing my brand identity.
```

The more you supply, the more it can assess: screenshots, performance measurements and recordings of the main journey all count as evidence.

## Try it without an AI

You need Python 3.9 or later. From the repository folder, audit the fictional demo site:

```sh
python skills/rr-site-roast/scripts/audit_html.py examples/demo-site --summary
```

It checks two pages and returns JSON. One of the findings:

```json
{
  "file": "index.html",
  "id": "A11Y-02",
  "domain": "accessibility",
  "check": "Image alt attributes",
  "status": "fail",
  "lines": [4],
  "recommendation": "Provide contextual alt text or empty alt for decorative images."
}
```

Then score a sample report. This one has too little evidence, so the grade is withheld:

```sh
python skills/rr-site-roast/scripts/score_report.py examples/sample-report.json
```

<details>
<summary><strong>Script options and limits</strong></summary>
<br>

- The HTML checker accepts one file or a static export folder. `--max-pages` sets the sample size (1 to 200, default 50).
- It skips symlinks and common dependency folders, reads files up to 1 MB, and does not run JavaScript.
- `review` means a person or agent should look at the context. It is not a proven defect.
- The pass rate is not an overall audit grade.
- Exit code 2 means no pages were checked or the arguments were invalid.
- The score calculator uses judgments already recorded in a report. It cannot check the evidence behind them.

</details>

## What it checks

Ten areas, four checks each. The [full rubric](skills/rr-site-roast/references/rubric.md) defines all 40.

| Area | Weight |
|---|---:|
| User experience | 14 |
| Accessibility | 12 |
| Search and discovery | 12 |
| Performance | 12 |
| Interface | 10 |
| Conversion | 10 |
| Agent readiness | 10 |
| Maintainability | 8 |
| Privacy and assurance | 8 |
| Localization and trust | 4 |

It is not a penetration testing tool, and an audit cannot certify WCAG conformance, security, search rankings or live performance.

## What's in the repository

```text
skills/rr-site-roast/
  SKILL.md           Instructions the agent follows
  scripts/           Offline HTML checks and rubric scoring
  references/        Rubric, measurement, agent readiness, assurance, rebuild
  assets/            Report template and JSON schema
UNIVERSAL-PROMPT.md  Version for chat assistants without skill support
examples/            Fictional demo site and sample reports
tests/               Regression tests
```

## Contributing

Bug reports, better checks and host test results are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in the [changelog](CHANGELOG.md), and security problems go through [SECURITY.md](SECURITY.md).

<details>
<summary><strong>How it differs from roast-skill</strong></summary>
<br>

The public [janderswag/roast-skill](https://github.com/janderswag/roast-skill) is a repository audit oriented toward Claude Code, with six modules, verifier integrations and live browser checks. RR Site Roast is independently written and emphasizes cross-agent portability, product/UI/UX evaluation, evidence coverage, localization and agent usability. It is intentionally not a replacement for that project's security scanners or live instrumentation. No comparative benchmark has been performed; no affiliation is claimed.

</details>

## License

[MIT](LICENSE). Made by [Roast & Rebuild](https://roastandrebuild.com/), an independent digital engineering and AI studio in Morocco. More skills are planned at [RR Agent Lab](https://agents.roastandrebuild.com/).
