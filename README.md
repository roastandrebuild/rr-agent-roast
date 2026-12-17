# RR Site Roast

> Roast the interface. Respect the people. Rebuild with evidence.

**An evidence-first product quality skill by Roast & Rebuild.** Audit websites, web apps, local static exports and design screenshots. Turn findings into a prioritized, testable rebuild plan. Website: [roastandrebuild.com](https://roastandrebuild.com/).

## What makes this different

- One portable Agent Skills directory, plus a standalone prompt for chat-only assistants.
- Ten weighted pillars and 40 explicit criteria: UX, UI, accessibility, SEO, performance, conversion, agent readiness, maintainability, privacy/defensive assurance and localization/trust.
- 18 deterministic offline HTML checks with page/line evidence, five outcome states and explicit limitations; no network, API keys, or external packages required.
- Separate quality and evidence coverage. Withhold an overall grade when the primary journey or sufficient evidence is missing.
- Machine-readable reports, deterministic rubric calculator, before/after workflow, acceptance tests, and reproducible local examples.
- Read-only by default. No remote security scanning, arbitrary code execution, or automatic publishing. No built-in telemetry; your host agent may have its own data handling.

## Install

Download or clone this repository (after it is published). Copy the **whole** `skills/rr-site-roast` directory, not just its SKILL.md, into your agent's skills directory. Restart/reload the agent if needed.

| Host | Typical project-level destination |
|---|---|
| Codex | `.agents/skills/rr-site-roast/` |
| Claude Code | `.claude/skills/rr-site-roast/` |
| GitHub Copilot | `.github/skills/rr-site-roast/` |
| Cursor | `.cursor/skills/rr-site-roast/` or supported shared directory |
| Gemini CLI (versions supporting skills) | `.gemini/skills/rr-site-roast/` or supported shared directory |
| Other Agent Skills hosts | Their documented skills directory |
| Chat-only assistants | Paste `UNIVERSAL-PROMPT.md` and supply your artifacts |

Paths may vary by host/version. Check your host documentation. Some hosts share `.agents/skills/`. Native discovery and tools are host-dependent, not guaranteed on all AI agents. The standard is documented at https://agentskills.io/specification. Modern GitHub CLI also supports skill installation: once this repo is published, use `gh skill install OWNER/REPO rr-site-roast` with your actual repository name and appropriate agent/scope options (see `gh skill install --help`). No host was integration-tested in this release.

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
