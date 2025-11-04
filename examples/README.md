
Examples GIFs — XSS & UI Lab
===========================

This folder contains conceptual GIFs that visualize the key tasks in the lab. These are non-destructive conceptual animations meant for teaching; they do not contain live code or reproduce network requests.

Files and recommended usage in class:
1. reflected_xss.gif
   - What it shows: A reflected payload being submitted and the resulting script execution (alert).
   - When to show: During Session A (XSS fundamentals) to demonstrate what a reflected XSS looks like in practice before students try the PoC.
   - Talking points: Contexts (HTML vs attribute vs JS), why alert() is used as safe PoC.

2. stored_xss.gif
   - What it shows: An attacker injects a payload into a comment/review; later the victim views the page and a persistent injected modal appears.
   - When to show: Session B (Stored XSS) when explaining persistence and multi-user impact.
   - Talking points: Persistence, higher impact, remediation importance (output escaping).

3. dom_xss.gif
   - What it shows: The client-side code reads data from the URL fragment and inserts it unsafely, causing script execution.
   - When to show: Session B (DOM XSS) when demoing how client-side sinks work and how fragments can trigger XSS.
   - Talking points: Dangerous DOM sinks (innerHTML, document.write), differences from reflected XSS.

4. clickjacking_overlay.gif
   - What it shows: An attacker page frames a victim page and overlays a transparent attacker element over a sensitive button; clicking the overlay demonstrates clickjacking conceptually.
   - When to show: Session C (UI attacks) when introducing clickjacking and overlays.
   - Talking points: X-Frame-Options, frame-ancestors, ethics (use dummy accounts).

5. chain_stored_overlay.gif
   - What it shows: A chain where a stored XSS injects a modal, and the attacker overlay interacts to trigger a chained UI action (alert).
   - When to show: Session C advanced demo (chaining) to illustrate combined impact of stored XSS + UI redress.
   - Talking points: Chaining risks, need for defense-in-depth, pre-approval of payloads for labs.

6. proxy_blocking.gif
   - What it shows: Reverse proxy injects X-Frame-Options/CSP headers and the browser blocks framing; overlay cannot interact with framed content.
   - When to show: During mitigation verification (after demonstrating attacks) to show header-based defenses in action.
   - Talking points: How X-Frame-Options and CSP frame-ancestors work, limitations and browser behavior differences.

Usage note:
- These GIFs are conceptual teaching aids. They are not live proofs and do not perform any network activity. Use them to introduce, recap, or demonstrate when live demos are impractical or to provide a safe preview before students run hands-on tasks.
