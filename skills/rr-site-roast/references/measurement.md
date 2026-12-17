# Measurement guidance

SEO: distinguish search intent, on-page metadata, crawlability, indexing and rankings. The presence of sitemap, canonical or structured data never proves indexing. Use owner-provided Search Console data for actual search queries, coverage and clicks. Check date ranges and countries. Do not treat `site:` results as a complete index. For local businesses verify actual service locations and authentic claims. Do not advise keyword stuffing, doorway pages or fake reviews. Use hreflang only for genuinely equivalent localized pages; do not conflate canonical and language targeting. Validate structured data vocabulary separately from JSON syntax.

Performance: good Core Web Vitals thresholds are LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1 at the 75th percentile of relevant real-user samples. Document device segment, URL/origin scope, report date and field/lab distinction. Lighthouse lab TBT is not INP; do not infer actual field values from it. No field data means unknown. Static width/height hints and script sizes are not measured performance. Use before/after tests under matched conditions. Do not invent PageSpeed scores.

Accessibility: use WCAG 2.2 AA as a reference for evaluation, not a certification claim. Automated findings cover only a subset. Request screenshots, keyboard/focus walkthroughs, accessible names and roles, reflow at narrow viewport, contrast measurements and error feedback evidence as appropriate. An `alt` attribute can still be inappropriate; ARIA presence alone proves nothing. Treat source-only name heuristics as review signals. Avoid relying on color alone. Respect reduced-motion preferences.

Conversion: distinguish a visible CTA from a completed journey and from measured conversion rates. Request anonymized aggregate event data where useful, not customer records. Never submit forms or transact just to audit. Use owner-provided staging recordings for flows. Define a qualified lead, denominator, period and channel before claiming improvements.

References (consult current versions when available):
- https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- https://developers.google.com/search/docs/specialty/international/localized-versions
- https://web.dev/articles/vitals
- https://www.w3.org/TR/WCAG22/
- https://support.google.com/webmasters/answer/9012289
