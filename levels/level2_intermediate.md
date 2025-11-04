
# Level 2 — Intermediate (Advanced undergraduate / masters)

**Duration:** 2–3 hours
**Prereqs:** Level 1; DevTools debugging; reading/minimally modifying frontend JS.
**Objectives:** find DOM XSS, craft context-aware payloads, demonstrate HTTPOnly/SameSite behavior, prove header-based mitigation using the reverse proxy.

## Tasks
- DOM XSS: Inspect site JS (location.hash/location.search/innerHTML/document.write). Trigger `alert('xss-dom-level2')` via fragment or query.
- Cookie protection check: show that `HTTPOnly` cookies cannot be read by JS (conceptual demonstration only).
- Use reverse proxy: reproduce clickjacking PoC while proxy injects `X-Frame-Options: DENY` or `Content-Security-Policy: frame-ancestors 'none'` and capture evidence of blocked framing.

## Instructor hints
- DOM XSS often needs careful placement (decodeURIComponent patterns).
- Contrast `innerText`/`textContent` (safe) vs `innerHTML` (dangerous).

## Mitigations to demonstrate
- Use sanitized DOM APIs, `textContent`, or template escape functions.
- CSP with `report-only` first to monitor.

## Deliverables / Grading
- DOM PoC URL that triggers alert (10), proxy header test + screenshots (6), write-up on HTTPOnly behavior (4)
