
# Student Handout — XSS & UI Attacks Lab (Beginner)

## Objective
Learn reflected XSS and basic clickjacking concepts. Produce a non-destructive PoC using `alert()` and demonstrate framing via the attacker page.

## Environment
- Juice Shop: http://localhost:3000
- WebGoat: http://localhost:8080
- Attacker page: http://localhost:8081
- Reverse proxy (optional): http://localhost:3100

## Tasks
1. Locate a reflected input (search box or query param).
2. Submit payload: `<script>alert('xss-level0')</script>` and capture screenshot of the alert.
3. Open attacker page and load the app into the iframe; position the overlay and demonstrate overlay click shows attacker alert.
4. Submit one-line vulnerable URL as lab challenge (e.g., `http://localhost:3000/search?q=<payload>`).

## Deliverables
- One-line vulnerable URL (text)
- One PoC screenshot showing `alert()`
- Short paragraph (3–5 sentences) explaining the impact of the reflected XSS and one mitigation

## Safety rules
- Use only `alert()` or `console.log()` PoCs
- Never attempt to access real users' data
- Work only on provided lab targets
