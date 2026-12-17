# Agent readiness: interaction quality, not a security assessment

An agent-ready website is legible, predictable and usable with the same human-facing interface. There is no universal agent-readiness certification. Evaluate the following from supplied DOM, screenshots, documentation or authorized local mockups.

- Content: meaningful headings, text alternatives, human-readable descriptions, locale/currency/units, visible status and factual policies. Important information should not require interpreting a decorative canvas alone.
- Navigation: stable links, logical hierarchy, labels matching destinations, working back navigation and explicit pagination. Avoid requiring hover-only gestures for essential actions.
- Interaction: native accessible controls where practical, clear labels, explicit required fields, understandable validation, keyboard support, distinguish selected/disabled/loading states. ARIA alone is not proof of interoperability.
- Completion: predictable steps, review screens, clear confirmation, ability to recover or cancel. Purchases, bookings, submissions and changes require human authorization. Do not execute them during a review.
- Optional documented integration: if the business already provides an API or machine-readable catalogue, review only supplied documentation for clarity, permission boundaries, versioning, error descriptions and examples using fictional data. Do not discover or probe endpoints or automate real transactions. Absence of an API, MCP or llms.txt is not inherently a defect.

For each criterion, state whether it was observed in static HTML, a rendered page, a provided recording or documentation. Request mockup-based acceptance tests for gaps. Keep the report useful to human visitors too; do not add invisible keyword text, deceptive markup or instructions designed to manipulate other agents.
