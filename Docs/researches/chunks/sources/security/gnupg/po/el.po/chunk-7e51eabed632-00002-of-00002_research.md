## `sources/security/gnupg/po/el.po` (chunk `00002/00002`)

### Purpose
This chunk is the Greek gettext catalog for GnuPG user-facing text, mainly covering:
- `dirmngr` CRL/OCSP validation, cache handling, Tor/HTTP/LDAP behavior, and network diagnostics.
- CLI usage/help text for tools like `dirmngr-client`, `@GPG@-connect-agent`, `@GPGCONF@`, and card-management commands.
- A large tail of obsolete translations (`#~`) retained for history.

### Important symbols/configuration
- `msgid` / `msgstr` pairs define English source strings and Greek translations.
- Flags such as `#, fuzzy` mark uncertain/outdated translations needing review.
- `#, c-format` indicates printf-style placeholders (`%s`, `%d`, `%u`, `%.15s`) that must stay format-compatible.
- Obsolete entries prefixed with `#~` are no longer active in runtime catalogs.
- Placeholder tokens like `@DIRMNGR@`, `@GNUPG@`, `@GPGCONF@` are build-time substituted names.

### Dependencies
- GNU gettext/`po` toolchain semantics (`msgid`, plural handling, fuzzy markers, obsolete retention).
- Runtime components implied by strings: `dirmngr`, Assuan IPC, libksba/libgcrypt paths, LDAP/HTTP/OCSP/CRL fetch and verification flows.

### Integration role
- Supplies localized operational/security messages for certificate validation and network policy decisions.
- Affects UX clarity for failures/warnings in revocation checking, responder trust, cache tampering, and daemon connectivity.
- Helps operators diagnose config/network issues via localized logs and command help text.

### Risks
- Many fuzzy/empty translations can yield incorrect or English fallback output in critical security diagnostics.
- Any placeholder mismatch in `c-format` lines can cause runtime format issues or broken messages.
- Security-impacting warnings (revocation/OCSP/CRL/Tor restrictions) may be mistranslated or semantically softened.
- Obsolete `#~` volume adds maintenance noise and can hide what is actually active.

### Study notes
- Prioritize reviewing fuzzy/blank `msgstr` entries tied to CRL/OCSP validity and tamper warnings.
- Validate placeholder parity between `msgid` and `msgstr` for all `c-format` lines.
- Separate active vs obsolete entries when auditing translation coverage to avoid false confidence.
- Cross-check these strings against `dirmngr` and related tool option docs to ensure terminology consistency in Greek.
