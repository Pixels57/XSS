
# Level 3 — Advanced (Capstone / pentesting lab)

**Duration:** 3–4+ hours
**Prereqs:** Level 2; web app architecture knowledge; CSP and security headers nuances.
**Objectives:** chain stored XSS to inject UI elements (phishing-like but non-destructive), reason about CSP/XFO bypasses conceptually, instrument detection strategies.

## Tasks
- Stored XSS → UI overlay chain: write a stored payload that inserts a benign modal/overlay; on "Confirm" trigger `alert('ui-chain')`. Must not request credentials.
- Defense verification: change headers via proxy to block framing; show blocked/unblocked behaviors.
- Detection exercise: add a minimal JS snippet that detects unexpected hidden iframes/overlays and logs to console (safe).

## Instructor hints
- Emphasize ethics: no credential collection, instructor approval required.
- Discuss reasons bypasses exist and vendor mitigations.

## Mitigations to discuss
- Strict CSP, X-Frame-Options, input validation + encoding, UI chrome indicators, session hardening.

## Deliverables / Grading
- Chain demo (video/GIF) (15), defense toggles (8), detection snippet + explanation (7)
