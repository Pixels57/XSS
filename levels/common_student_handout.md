# Student Handout — XSS & UI Attacks Lab (Combined)

## Lab goals
- Learn and safely demonstrate reflected, stored, and DOM XSS.
- Build a non-destructive clickjacking (UI redress) PoC using an attacker iframe + overlay.
- Chain stored XSS with UI overlays conceptually (safe, alert-only).
- Verify defenses using the included reverse proxy (X-Frame-Options, CSP frame-ancestors).

## Lab environment
- Juice Shop (vulnerable app): http://localhost:3000
- WebGoat: http://localhost:8080
- Attacker page: http://localhost:8081
- Reverse proxy (header toggles): http://localhost:3100

> Use only the lab environment and accounts provided. Do NOT test or point at external websites.

## Pre-lab setup (Instructor will confirm)
1. Start lab: `docker compose build && docker compose up -d`
2. Instructor provides lab accounts (e.g., alice/alicepass) and confirms which pages are safe targets for the exercises.

## Safety rules (must follow)
- Use only non-destructive PoCs: `alert()` or `console.log()` only.
- Do NOT exfiltrate cookies or tokens. No `fetch()`/XHR to attacker hosts that contain sensitive data.
- Advanced payloads (Level 3/4) require instructor pre-approval (submit payload text before running).

## Tasks (step-by-step)

### Task A — Reflected XSS (Session A)
1. Find a reflected input (search box or query param) in Juice Shop or WebGoat.
2. Try payload: `<script>alert('xss-reflected')</script>` (or `console.log(document.domain)` if blocked).
3. Capture a screenshot of the alert and save the exact vulnerable URL.
4. Submit: screenshot + one-line vulnerable URL + short context classification (HTML/attribute/JS/URL).

### Task B — Stored XSS (Session B)
1. Find a persistent input (product review / comment / profile field).
2. Inject a safe stored payload: `<script>alert('xss-stored')</script>` or the approved benign modal snippet (instructor may require).
3. Log out or open the page in a new session to show persistence.
4. Capture screenshots showing persistence and submit payload + screenshot + impact note.

### Task C — DOM XSS (Session B)
1. Inspect client JS for sinks (`innerHTML`, `document.write`, `insertAdjacentHTML`, `eval`) and sources (`location.hash`, `location.search`).
2. Craft a fragment/hash PoC that triggers `alert('xss-dom')` and test it in the victim context.
3. Submit: PoC URL, explanation of the sink, and screenshots.

### Task D — Clickjacking / UI Attack (Session C)
1. Open Attacker page: `http://localhost:8081` in attacker browser profile.
2. Set the iframe src to a framable lab page provided by instructor (e.g., profile or product page).
3. Adjust overlay position to cover a visible sensitive button. Click overlay to show non-destructive attacker alert.
4. Use reverse proxy to inject headers and demonstrate blocking:
   - `http://localhost:3100/?xframe=DENY`
   - `http://localhost:3100/?csp=frame-ancestors%20'none'`
5. Capture screenshots: attack working (unprotected) and attack blocked (headers injected).

### Task E — Advanced chaining (Level 3/4, instructor-approved)
1. Submit stored payload text to instructor for approval before running.
2. If approved, inject benign modal payload (alert on confirm) as stored XSS.
3. Use attacker overlay to interact with injected modal and capture video/GIF proof of chain (`ui-chain` alert).
4. Show mitigation evidence using proxy headers.

## Deliverables (what to submit)
- `report.md` or PDF containing:
  - PoC screenshots for each task performed (reflected, stored, DOM, clickjacking).
  - Exact payloads used and exact URLs (one-line per PoC).
  - Mitigation suggestions (encoding, CSP, X-Frame-Options, HTTPOnly, SameSite).
  - For advanced chain: instructor approval note, payload text, and GIF/video evidence.
- `level.txt` — indicate which level you completed (0..4).
- `ethics.txt` — short statement confirming you only tested the lab targets and did not exfiltrate data.

## Hints
- If alert() is blocked by CSP or filters, use `console.log()` or a visible DOM change (e.g., `document.body.style.border = '5px solid red'`)
- Use two browser profiles to isolate victim and attacker contexts.
- Use the reverse proxy (`3100`) to simulate header changes without modifying app code.