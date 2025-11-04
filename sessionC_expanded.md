
# Session C — UI attacks (clickjacking / UI redress) + chaining — Expanded Step-by-step

## UI Attacks — Theory quick
Clickjacking and UI redress trick users into interacting with hidden or misrepresented UI elements (frames/overlays). Core defenses: X-Frame-Options and CSP `frame-ancestors`.

## Instructor demo — clickjacking overlay
1. **Prepare attacker page.** Open `attacker_site/index.html` and set iframe `src` to target page (e.g., profile or product page).
2. **Add overlay.** Position a transparent element over the sensitive control in the framed page (align with CSS top/left coordinates).
3. **Demonstrate non-destructive click.** Click overlay; show attacker alert and (conceptually) the framed page receiving the click. Use dummy account actions only.
4. **Defense demo:** Use `http://localhost:3100/?xframe=DENY` and reload attacker page to show browser blocks framing; inspect Network tab for header and Console for CSP violation.

## Instructor demo — chaining stored XSS → overlay
1. **Inject benign stored payload** that adds a modal or UI element (in previous Session B), ensure it triggers `alert('ui-chain')` on confirm.
2. **Frame the page and overlay.** Create attacker overlay positioned to interact with the injected modal's confirm control.
3. **Show chained behavior.** Overlay click should lead to modal confirm and alert; capture video/GIF for evidence.

## Student exercises — step-by-step
1. **Clickjacking PoC:** Host attacker page; set iframe to known framable page. Position overlay; capture screenshots or short screencast of the overlay click.
2. **Chain exercise:** With instructor-approved stored payload, inject modal and demonstrate overlay interaction producing `alert('ui-chain')`. Record GIF/MP4 proving the chain.
3. **Defense verification:** Use reverse proxy to inject headers; show blocked framing and capture Network/Console evidence.

## Assessment checklist
- Clickjacking demo evidence (screenshots/video) — Y/N
- Chain demo with instructor approval — Y/N
- Mitigation verification with reverse proxy — Y/N
