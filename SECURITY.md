# Security

## Report a problem

Please do not open a public issue for a security problem. Email [info@roastandrebuild.com](mailto:info@roastandrebuild.com) with the subject "Security: RR Site Roast" and include the affected file, the steps to reproduce it and the impact.

Fixes are made for the latest release.

## What the skill does

- The bundled Python scripts read local files. They make no network requests and do not run JavaScript.
- The skill tells the agent to work read-only by default. Your agent's own permissions and data handling still apply.
- The skill is not a penetration testing tool. Do not use it on systems you are not allowed to review.
