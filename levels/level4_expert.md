
# Level 4 — Expert / Challenge (CTF style)

**Duration:** 4+ hours
**Prereqs:** All prior levels, advanced JS mastery, SPA framework knowledge, threat modeling.
**Objectives:** multi-stage payloads for SPAs, stealthy non-destructive payloads (obfuscated harmless alerts), automated payload generation and detection pipeline.

## Tasks
- Craft payloads that survive client-side sanitizers (non-destructive, instructor-approved). Example: use HTML entities that decode to `<img onerror='alert(1)'>` in lab environment.
- Chain DOM + UI + CSP angles: produce a report describing how XSS could impact OAuth flows or 3rd-party widgets (conceptual only).
- Defensive challenge: write a small test harness to scan for sinks (`innerHTML`, `document.write`, `eval`) and produce a remediation list.

## Instructor hints
- Strong supervision and pre-approval required.
- Focus on detection and remediation; avoid exfiltration.

## Mitigations to demand
- CSP deployment, code review, server-side sanitizers (OWASP Java HTML Sanitizer), CI checks.

## Deliverables / Grading
- Final chain proof (demo + report) (20), scanning tool + remediation list (10), code review notes (10)
