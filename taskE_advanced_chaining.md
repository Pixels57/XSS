
# Task E — Advanced chaining (Level 3/4) — Step-by-step (Instructor-approved only)

> **IMPORTANT ETHICS NOTE:** This task requires instructor approval **before** executing any payloads. All payloads must be non-destructive and must not exfiltrate data. Follow the approval checklist before running anything in the lab.

---
## 1) Prepare and submit payload for instructor approval
1. Compose your **benign stored payload** in a plain text file named `payload_level3.txt`. The payload should only perform a visible, non-destructive action — ideally `alert()` or a harmless DOM change. Example payload (modal):
```html
<div id="fake-modal" style="position:fixed;left:20%;top:30%;width:60%;background:#fff;z-index:99999;border:2px solid #333;padding:1rem;">
  <h3>Confirm Upgrade</h3>
  <p>This is a demo. Click confirm to finish.</p>
  <button id="demo-confirm">Confirm</button>
  <button id="demo-close">Close</button>
</div>
<script>
document.getElementById('demo-confirm').addEventListener('click',function(){
  alert('ui-chain');
});
document.getElementById('demo-close').addEventListener('click',function(){ document.getElementById('fake-modal').remove(); });
</script>
```
2. Fill the **Instructor Approval Form** (template below) and send it to your instructor (email or LMS). Wait for explicit approval (written). Do not proceed without approval.
**Instructor Approval Form (paste into email/LMS):**
```
Student: <name> / <group>
Lab: XSS & UI Attacks — Level 3 chaining
Payload file: payload_level3.txt (attached)
Payload description: Inserts a benign modal that triggers alert('ui-chain') on Confirm. No network calls or data exfiltration.
Target URL (lab): http://localhost:3000/<path-to-vulnerable-endpoint>
Intended effect: Show persistent injected UI and alert on confirm. No credential fields or data collection.
Requested time & environment: <date/time> / lab host
Please approve: [ ] Approved  [ ] Reject  (instructor to check and initial)
Instructor notes:
```
3. Instructor checks payload for any remote calls (`fetch`, `XMLHttpRequest`), third-party references, or hidden exfiltration attempts. Instructor returns approval reply and may add modifications (e.g., shorten modal, remove attributes).

---
## 2) Inject the approved stored payload (student steps)
> Use victim browser profile and the lab-provided test account (e.g., alice/alicepass). Instructor may perform the injection for fragile cases.
1. Open the target page for the persistent input (e.g., product review form) in the **victim** profile.
2. Paste the approved payload into the input field (ensure you're pasting raw HTML if the field accepts it, or use any "edit source" control if provided).
3. Submit the form. Note the exact submission URL and the HTTP request in DevTools (Network tab). Save a screenshot of the submission for your report.
4. Verify persistence: open a **fresh session** or different browser profile and load the page where the stored payload should appear. The modal should render. Capture screenshot(s).

---
## 3) Use attacker overlay to interact with injected modal (chain demonstration)
> Attacker profile must be separate from victim. The attacker page frames the target page in an iframe and places an overlay if needed.
1. In the **attacker** browser profile, open the attacker page at: `http://localhost:8081/attacker_site/index.html`.
2. Edit the iframe `src` (if needed) to point to the exact URL where the stored modal appears (use `host.docker.internal` if inside Docker or `http://localhost:3000/` if running locally). Example:
```html
<iframe src="http://host.docker.internal:3000/#/product/1" id="target"></iframe>
```
3. Position the transparent overlay to interact with the modal's "Confirm" button (if the modal is positioned/styled predictably). If the modal is centered, place overlay above the modal confirm area.
4. Click the overlay once. Expected behavior: attacker alert (from overlay) and victim modal `Confirm` handler triggers `alert('ui-chain')`. Capture a short video or animated GIF showing the chained alerts/modal sequence.
   - **How to capture:** Use browser DevTools -> three-dot menu -> More Tools -> "Record Screenshots" or use a screen-capture tool (OBS Studio, ShareX, or built-in OS recorder). For GIFs, use a tool like ShareX (Windows) or an online converter from recorded MP4 to GIF.
5. Save the recording to `evidence/chain_ui_<yourname>.gif` (or MP4). Keep the original payload file (`payload_level3.txt`) and the exact URLs used.

---
## 4) Mitigation verification using reverse proxy headers
1. Demonstrate the unprotected behavior first: show the chain working without header injection. Capture evidence (screenshots/GIF).
2. From your browser, open the reverse proxy proxied URL to the target with header injection to block framing. Examples:
   - `http://localhost:3100/?xframe=DENY`  (injects X-Frame-Options: DENY)
   - `http://localhost:3100/?csp=frame-ancestors%20'none'`  (injects CSP frame-ancestors 'none')
   - If you need to proxy a specific path, include it: `http://localhost:3100/#/product/1` or `http://localhost:3100/product/1` depending on the app routing.
3. Reload the attacker page (iframe). Expected behavior: browser blocks framing or logs CSP/frame-ancestors violation; the iframe content should not load, or overlay clicks should not reach the framed content.
4. Capture screenshots showing injected headers (DevTools Network tab) and the blocked behavior (console errors or blank iframe).
5. Restore original settings (or bring down proxy) once testing is complete.

---
## 5) Documentation & submission checklist (what to include in your report)
- `payload_level3.txt` (the exact payload you used; attach the instructor approval reply).  
- `urls.txt` — attacker page URL, victim page URL, proxied URL(s).  
- `evidence/` — screenshots + GIF/MP4 showing:
  - payload submission screenshot (Network request)
  - persistence screenshot (fresh session)
  - chain recording (GIF/MP4)
  - mitigation evidence (proxy headers + blocked iframe screenshot)
- Short write-up (1 page): explain the chain, impact, and mitigation recommendations (strict CSP, X-Frame-Options, input validation + encoding, review & monitoring).

---
## 6) Rollback & safety tips
- If the injected payload persists and interferes with other students, remove it by editing/deleting the comment/review (instructor can help) or reset lab data (`docker compose down -v` then `docker compose up -d` to restore a clean state).
- If the modal prevents page access, use DevTools Console in the victim session to run `document.getElementById('fake-modal').remove()` to close it (instructor only if needed).
- Keep all payload files and logs for audit and grading.

---
## Quick instructor checklist (before student runs chain)
- [ ] Received `payload_level3.txt` and verified no external network calls.  
- [ ] Confirmed payload does not include `<img src="http://...">` or remote resources.  
- [ ] Confirmed target page URL is safe and intended for student use.  
- [ ] Confirmed recording method and storage location for student evidence.
