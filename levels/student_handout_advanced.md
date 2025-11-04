
# Student Handout — XSS & UI Attacks Lab (Advanced)

## Objective
Create non-destructive chains (stored XSS → UI overlay), reason about CSP/XFO bypasses conceptually, and propose detection/remediation strategies.

## Environment
Same as Intermediate.

## Tasks
### 1 — Chain (Stored XSS → UI)
1. Using a stored XSS point you discovered, inject a payload that inserts a benign modal/overlay in the victim page. The modal must not request credentials — it should trigger `alert('ui-chain')` on "Confirm".
2. Record a short screencast or series of screenshots showing the chain.

### 2 — Defense & Detection
1. Use the reverse proxy to toggle headers (`?xframe=DENY`, `?csp=frame-ancestors%20'none'`) and show how framing/overlay behavior changes.
2. Write a short JS detection snippet (console-only) that flags unexpected hidden overlays/iframes and log a detection message.

### 3 — Reporting
Produce a thorough report including:
- Vulnerability description and PoC
- Chain explanation (how an attacker could escalate, conceptually)
- Mitigation plan (encoding, CSP, frame-ancestors, server-side checks)
- Detection snippet and test results

## Safety & Approval
- Level-3 payloads must be pre-approved by instructor. Provide payloads to instructor before executing.
- No data exfiltration or credential collection permitted.
