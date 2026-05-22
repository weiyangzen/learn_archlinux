# Research: sources/arch-packaging/aurweb/aurweb/models/user.py

- Purpose: Core user/account model with authentication, authorization helpers, notification/voting checks, and account-type predicates.
- Important symbols/config: `User` on `schema.Users`; relationship `AccountType`; auth state fields (`authenticated`, `nonce`); password hashing via `bcrypt` with configurable `salt_rounds`; legacy salted-MD5 fallback migration in `valid_password`; session lifecycle in `login`/`logout`; role checks (`is_package_maintainer`, `is_developer`, `is_elevated`); permission gate `can_edit_user`; package helpers (`voted_for`, `notified`, `packages`); `generate_resetkey()`.
- Dependencies: `bcrypt`, `fastapi.Request`, `sqlalchemy.or_`, `IntegrityError`, `aurweb.config/schema/db/time/util/logging`, `AccountType`, `is_banned`, `Session`, auth credential modules.
- Integration role: Central identity and access control integration point across login flows, package interactions, governance actions, and profile security.
- Risks: Large multi-responsibility model increases coupling; default arg `approved=[]` in `has_credential` is mutable; legacy hash support and repeated SID generation loops need careful security/observability handling.
- Study notes: Login transaction updates login metadata and rotates/creates session IDs with retry on integrity collisions.
