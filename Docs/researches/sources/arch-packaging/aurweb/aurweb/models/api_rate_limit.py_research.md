# Research: sources/arch-packaging/aurweb/aurweb/models/api_rate_limit.py

- Purpose: Represents per-IP API rate-limit state.
- Important symbols/config: `ApiRateLimit` maps `schema.ApiRateLimit` with PK `IP`; constructor enforces non-null `Requests` and `WindowStart`.
- Dependencies: `sqlalchemy.exc.IntegrityError`, `aurweb.schema`, `Base`.
- Integration role: Persistence layer for throttling counters/windows used by API middleware or request guards.
- Risks: IP-only key can be sensitive to proxies/NAT semantics; constructor checks do not enforce value ranges.
- Study notes: Minimal model intentionally delegates policy logic (limits, reset behavior) elsewhere.
