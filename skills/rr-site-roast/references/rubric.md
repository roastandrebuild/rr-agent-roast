# Quality rubric v1.0

Evaluate each of the 40 criteria below independently. Within each pillar the four criteria have equal weight. The rubric is an original heuristic, not an industry certification. Establish applicability and target before scoring. `pass` = 1, `partial` = 0.5, `fail` = 0, `unknown` = unscored, `not_applicable` = excluded with justification. Only measured or observed evidence can justify pass/partial/fail; inferred findings stay unknown. A partial score requires actual evidence of both adequacy and shortfall. For a multi-page criterion, document sampling and use the worst material observed failure on a primary journey, otherwise summarize the sampled outcome. Do not extrapolate to all pages.

| Pillar | Weight | Four criteria (in order; IDs are prefix plus 01–04) |
|---|---:|---|
| UX (UX) | 14 | Purpose and next action are clear; navigation and information architecture match user goals; primary journey has clear steps and recovery; mobile interaction is usable |
| UI (UI) | 10 | Hierarchy and readability; consistent design system; spacing/layout and responsive composition; brand coherence and meaningful imagery |
| Accessibility (AX) | 12 | Keyboard/focus behavior; accessible names and semantics; contrast and scalable layout; understandable errors and alternatives |
| SEO/discovery (SEO) | 12 | Relevant titles/headings/content; discoverable URLs and documented indexing intent; localized content/metadata where needed; accurate structured data and internal linking |
| Performance (PF) | 12 | LCP; INP; CLS; efficient delivery and loading behavior |
| Conversion (CV) | 10 | Clear offer and CTA; credible proof and pricing/expectations; low-friction contact/purchase path; verified measurement of qualified conversion |
| Agent readiness (AR) | 10 | Semantic readable content; clear navigation and stable links; descriptive interaction controls and state; reliable completion/confirmation and human approval for consequential actions |
| Maintainability (MT) | 8 | Documented architecture; coherent components/config; test and release evidence; maintainable content and ownership |
| Privacy/defensive assurance (DA) | 8 | Documented access and data handling; owner-provided release assurance; clear privacy/consent practices; operational recovery/incident process |
| Localization/trust (LT) | 4 | Language/locale suitability; consistent business identity; contact/support clarity; accurate factual claims and transparent terms |

For criterion `i` in pillar `d`, weight = pillar weight / 4. Let A be applicable criteria (includes unknown), V be verified criteria (pass, partial, fail). Quality = 100 × sum(weight × value for V) / sum(weight for V). Coverage = 100 × sum(weight for V) / sum(weight for A). Use null if denominator is zero; round only at presentation. Per-pillar quality and coverage follow the same formula. Suppress overall quality if coverage <70% or the primary journey has not been observed; show coverage and verified domain scores, with their scope. Example: 75 applicable weight, 60 verified weight, 45 earned weight → quality 75, coverage 80. No score can establish universal compliance. Use equal rubric version and comparable coverage for changes over time. Do not treat the offline HTML script's metrics as this rubric's scores.

Priorities: P0 = observed critical harm or core release blocker, P1 = substantial user/business barrier, P2 = meaningful but nonblocking improvement, P3 = refinement. Effort S/M/L is a relative estimate, not an elapsed-time promise. Unknowns go in evidence requests; do not assign confirmed severity to speculative flaws.
