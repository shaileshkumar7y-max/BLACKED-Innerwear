# Optional BLACKED account, catalogue and enquiry backend
GitHub Pages is static: the public site runs in **local mode**. This server is an independently tested reference implementation, not deployed to a cloud host. It uses a local SQLite database and Python 3.12 standard library. No API keys or production credentials belong in the repo.
 
## Local developer run
From a clone of this repo:
```sh
BLACKED_DEV=1 BLACKED_ORIGIN=http://127.0.0.1:8780 python backend.py
```
Open http://127.0.0.1:8780/. Create a customer account in Account. To provision the first administrator, use a separate terminal with the same DB path:
```sh
python backend.py --admin YOUR_ADMIN_USERNAME
```
The program prompts privately for a password. Do not use test credentials in production. Default DB: ~/.blacked/store.sqlite3; set BLACKED_DB to an absolute private path on persistent storage. The CLI is intentionally the only admin provisioning flow.
 
Run disposable backend tests: `python backend-test.py`. They test auth/session, permission rejection, data isolation, Origin checks, revision conflict, catalogue editing, enquiry totals and deletion. Test accounts exist only in a temporary DB.

## Deploy checklist (not yet performed)
1. Choose a persistent host and hostname, protect access to the DB directory, and configure backups; never put the DB in GitHub.
2. Serve the site and API from one HTTPS origin. Set BLACKED_ORIGIN=https://your-domain; omit BLACKED_DEV. Bind the Python server to loopback and proxy via a reviewed production HTTPS reverse proxy. The server is a reference service: review production deployment, rate limits (including proxy addresses), logging, monitoring, backup recovery, dependency/runtime patching, concurrency/load handling and account recovery before exposure.
3. Configure reverse-proxy request limits, HTTPS redirects, HSTS, trusted origin validation and a dedicated service user. Provision admin via CLI and sign in through the Account page.
4. Verify security, accessibility and service behavior in a staging environment, including real mobile devices. Review privacy/retention terms and consent before accepting actual customer data. No live payment gateway or sellable inventory is configured.
 
## Scope
- Password hashes with random salts (PBKDF2-HMAC-SHA256), hashed random session tokens, HttpOnly/SameSite session cookie (Secure in production mode), same-origin unsafe-method checks, bounded JSON bodies, prepared SQLite queries, role checks and basic in-process rate limits. No cross-origin API.
- Private username account; no email verification, password reset, MFA, or OAuth. Production identity systems may be preferable.
- Manual profile, bag, wishlist and creative brief sync with revisions to prevent overwriting a newer server state. Wellness data, chats, local rewards and customer-draft history are excluded.
- Server admin manages existing sample catalogue titles/prices/stock and enquiry status. Enquiries use server prices/stock; no reservation, purchase/payment or automatic contact. Aggregate counts and enquiry value are not revenue.
- Local game points are not assets or monetary value. No ad network, paid membership, payment processing, or real AI provider is connected.
- Do not use this reference development HTTP server as an internet-facing production server; security review and proper hosting are mandatory.
