
# Student Handout — XSS & UI Attacks Lab (Intermediate)

## Objective
Explore reflected, stored, and DOM XSS. Demonstrate clickjacking mitigation via header toggles and explain contextual escaping.

## Environment
- Juice Shop: http://localhost:3000
- WebGoat: http://localhost:8080
- Attacker: http://localhost:8081
- Reverse proxy: http://localhost:3100

## Tasks
### A — Reflected + Attribute contexts
1. Find a reflected parameter and show `alert('reflected-intermediate')` PoC.
2. Try crafting a payload for an attribute context (e.g., break out of a quoted attribute). Document differences.

### B — Stored XSS
1. Find a comment/review field, inject `<script>alert('stored-intermediate')</script>` and show persistence across sessions.
2. Capture screenshots and explain persistence risk.

### C — DOM XSS
1. Inspect client JS for `location.hash`, `location.search`, `innerHTML`, `document.write`.
2. Trigger `alert('dom-intermediate')` using URL fragment or query where applicable.

### D — Clickjacking + Headers
1. Use attacker page to host framed target.
2. Run reverse proxy and visit `http://localhost:3100/?xframe=DENY` to show frame blocking.
3. Capture screenshots of both blocked and unblocked framing.

## Deliverables
- PoC screenshots for reflected, stored, and DOM XSS (3)
- Proxy header test screenshots (2)
- Short remediation checklist (contextual escaping, CSP, X-Frame-Options)
