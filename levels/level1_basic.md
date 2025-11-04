
# Level 1 — Basic (Undergrad)

**Duration:** 1.5–2 hours
**Prereqs:** Level 0; basic server responses (headers); simple JavaScript DOM familiarity.
**Objectives:** exploit a stored XSS safely, differentiate contexts, create basic clickjacking PoC.

## Tasks
- Stored XSS: Find a comment/review/feedback input, inject `<script>alert('xss-stored-level1')</script>` and demonstrate persistence across sessions.
- Attribute context: try payloads for attributes (e.g., `"><script>alert('attr')</script>`) and explain differences.
- Clickjacking: host attacker page overlaying a button but only show benign proof (attacker alert); use reverse proxy to toggle headers and show blocking.

## Safe PoC policy
Always use `alert()` only — no data exfiltration.

## Instructor hints
- Show HTML-encoding impact; attribute escaping requires proper quoting.
- Use reverse proxy to remove or inject headers for demos.

## Mitigations to demonstrate
- Contextual escaping (server-side templates)
- CSP basics: `script-src 'self'`; `frame-ancestors 'none'`

## Deliverables / Grading
- Two PoC screenshots (stored + attribute) (12), short write-ups (6), mitigation test with proxy (2)
