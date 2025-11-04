
# Session A — XSS fundamentals (reflected XSS) — Expanded Step-by-step

## Theory (brief)
Reflected XSS occurs when user-supplied input is included in server responses without proper encoding, and the payload is reflected back immediately (e.g., in search results, error messages, or query parameters). Different contexts (HTML, attribute, JS, URL) require different escaping strategies.

---
## Instructor demo — step-by-step (detailed)
1. **Locate a candidate reflected input.** Open the app (Juice Shop `/search` or WebGoat equivalent). Identify inputs that echo user data (search boxes, query params).
2. **Open DevTools (Network tab).** Type a simple search and observe the request and response. Note where the user input appears in the response body or DOM.
3. **Test a trivial payload.** In the input field enter: `<script>alert('xss-reflected')</script>` then submit. If the alert appears, pause and explain: why `alert()` is used (non-destructive, visible, cross-browser).
4. **If blocked, try alternatives.** Use `console.log('xss')` or `document.body.style.border = '5px solid red'` in a payload to create visible effect without using inline script execution if CSP blocks scripts.
5. **Show context differences.** Demonstrate same payload in an attribute context (e.g., alt/title injection) and show how payload needs to be adapted or why it fails.
6. **Capture PoC link.** Show how to construct a single GET URL with the payload in the query string and copy it (one-line report).

---
## Student exercises — step-by-step
1. **Discover:** Use the victim profile to find a reflected input. Note exact page and parameter (e.g., `/search?q=`).
2. **Exploit:** Enter payload `<script>alert('xss-reflected')</script>`. If blocked, try `<img src=x onerror="alert('xss')">` or `console.log()` payload.
3. **Document:** Take screenshot of the alert and copy the full URL including payload. Record the context classification (HTML / attribute / JS / URL).
4. **Report:** Submit one-line report like: `Reflected XSS in /search?q=<payload> — HTML body context` plus screenshot.

---
## Instructor hints & payload cookbook (safe)
- **HTML body context:** `<script>alert(1)</script>`
- **Attribute context:** `"' onmouseover="alert(1)"` (be careful; prefer non-destructive)
- **Image onerror:** `<img src=x onerror="alert(1)">`
- **If scripts filtered:** try `onerror` or `javascript:` in hrefs where allowed
- **When alert() blocked:** use `console.log(document.domain)` or DOM mutation
- **Testing tips:** Use "Copy as cURL" in DevTools to capture requests; use browser address bar for GET-based PoCs.

---
## Assessment checklist
- Found reflected XSS? (Y/N) — screenshot attached.
- Context classification correct? (Y/N) — brief justification.
- One-line vulnerable URL submitted? (Y/N) — URL attached.
