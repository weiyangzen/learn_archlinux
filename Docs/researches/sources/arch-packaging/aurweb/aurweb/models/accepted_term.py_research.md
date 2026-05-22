# Research: sources/arch-packaging/aurweb/aurweb/models/accepted_term.py

- Purpose: Defines `AcceptedTerm`, linking users to terms they accepted.
- Important symbols/config: `AcceptedTerm` maps `schema.AcceptedTerms`; explicit mapper primary key is `TermsID`; relationships `User` and `Term`; constructor raises `IntegrityError` if `UsersID`/`TermsID` missing.
- Dependencies: `sqlalchemy.orm.relationship/backref`, `aurweb.schema`, `Base`, `Term`, `User`.
- Integration role: Supports compliance/audit flow for term acceptance (e.g., tracking who accepted which term revision).
- Risks: Primary key mapping on `TermsID` alone looks unusual for a join-like table and may not prevent duplicate `(user, term)` pairs unless DB schema enforces it.
- Study notes: Defensive constructor checks mirror DB non-null expectations at object creation time.
