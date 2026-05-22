# Research: sources/arch-packaging/aurweb/aurweb/users/update.py

## Purpose
Implements account update mutators for user profile/admin edits, each wrapped with `@db.retry_deadlock` and usually applying changes inside `with db.begin()` transactions.

## Important Symbols / Config
- `simple(...)`: bulk updates account fields (`Username`, `Email`, profile metadata, notify toggles, suspension/inactivity values).
- `language(L, ...)`: updates `user.LangPreference` and response context.
- `timezone(TZ, ...)`: updates `user.Timezone` and response context.
- `ssh_pubkey(PK, ...)`: parses submitted SSH keys, deletes stale keys, inserts missing keys by fingerprint.
- `account_type(T, ...)`: updates `user.AccountTypeID` if changed.
- `password(P, request, user, context, ...)`: rotates password, clears consumed form values in context, optionally re-logins current requester.
- `suspend(S, request, user, context, ...)`: invalidates active sessions when suspending.

## Dependencies
- Internal: `aurweb.db`, `aurweb.models`, `aurweb.time`, `aurweb.util`, `aurweb.util.strtobool`.
- Model helpers: `SSHPubKey`, `get_fingerprint`.
- Framework: `fastapi.Request`.

## Integration Role
- Acts as the write-side of account management flows.
- Consumes pre-validated form-like kwargs (complements `users/validate.py`).
- Persists profile/security/account-state changes to the DB and coordinates session handling.

## Risks
- `timezone()` writes `context["language"] = TZ`; key name appears inconsistent (likely intended timezone key), which can cause downstream context confusion.
- Mutable default argument `context: dict[str, Any] = {}` in multiple functions can lead to shared-state bugs if reused across calls.
- `simple()` applies many fields in one operation; weak caller-side validation could permit unsafe combinations.
- `ssh_pubkey()` assumes `parse_ssh_keys` and fingerprint generation stay consistent; format drift could remove/recreate keys unexpectedly.

## Study Notes
- Data writes are transaction-scoped and deadlock-retried, showing DB-concurrency awareness.
- Security-sensitive updates are split: validation/authorization in validator layer, persistence/session invalidation here.
- `password()` explicitly strips `P`/`C` from context, indicating template-response hygiene against password echoing.
