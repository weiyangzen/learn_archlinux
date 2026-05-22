# Research: sources/arch-packaging/aurweb/aurweb/models/ban.py

- Purpose: Stores banned client IPs and provides ban lookup helper.
- Important symbols/config: `Ban` model on `schema.Bans` (PK `IPAddress`); `is_banned(request)` resolves client IP via `get_client_ip` and executes SQL `exists()` check.
- Dependencies: `fastapi.Request`, `aurweb.db`, `aurweb.schema`, `Base`, `aurweb.util.get_client_ip`.
- Integration role: Access-control primitive used by login flow (`User._login_approved`) and potentially request filtering.
- Risks: Correctness depends on trusted client-IP extraction chain (headers/proxy setup).
- Study notes: Read-path is centralized in `is_banned`, simplifying call sites.
