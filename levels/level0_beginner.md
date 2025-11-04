
# Level 0 — Intro / Warm-up (Beginner)

**Duration:** 30–45 minutes
**Prereqs:** basic HTML, JavaScript console, browser DevTools.
**Objectives:** identify reflected XSS, craft `alert()` PoC, understand framing and overlays.

## Tasks
1. Find a reflected input (search box or simple query param).
2. Submit payload: `<script>alert('xss-level0')</script>` and capture screenshot of alert.
3. Open attacker page, load the lab site into the iframe, place a transparent overlay and show the overlay click triggers the attacker alert.

## Instructor hints
- Demonstrate context: plain text vs HTML vs attribute.
- Use `console.log(document.domain)` alternative if `alert()` is blocked.

## Mitigations to show
- X-Frame-Options: DENY / SAMEORIGIN
- Basic output escaping (template framework examples)

## Deliverables / Grading (10 points)
- PoC screenshot (6), short explanation (2), followed safety rules (2)
