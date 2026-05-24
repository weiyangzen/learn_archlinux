## `sources/security/gnupg/po/ca.po` (CHUNK `e58e37ee905d-00002-of-00002`)

### Purpose
This chunk is the tail of the Catalan gettext catalog for GnuPG, dominated by **obsolete translations** (`#~`) and many **fuzzy** historical entries. It preserves prior UI/error/help text translations for cryptographic operations, key management, trust DB, keyserver/network errors, agent/card flows, and legacy `--pgp2` behavior.

### Important symbols / configuration
- `msgid` / `msgstr`: source string to localized string mapping.
- `#~`: obsolete entry (kept for history; generally not active in compiled catalogs).
- `#, fuzzy`: translation marked uncertain/outdated.
- `msgid_plural` + indexed `msgstr[n]`: plural handling.
- Translator comments show formatting pitfalls (argument reordering, `%n$` positional formats, `printf` placeholder handling).
- Many CLI help-option strings (`--sign`, `--encrypt`, key editing commands) and diagnostic templates (`%s`, `%lu`, `%08lX`, etc.).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GnuPG i18n loading.
- Runtime coupling to GnuPG components reflected in strings: `gpg`, `gpg-agent`, `dirmngr`, `scdaemon`, keyserver/HKP, trustdb, TOFU DB.
- Correct C `printf`-style placeholder compatibility is required between code and translations.

### Integration role
- Provides locale-specific operator/user messaging for security-critical workflows.
- Even though most entries here are obsolete/fuzzy, they act as translation memory and migration context during future string updates/merges.

### Risks
- Placeholder/order mismatches can cause malformed output or runtime format issues.
- Fuzzy/obsolete strings may mislead translators if reintroduced without review.
- Security UX risk: inaccurate wording in passphrase/trust/revocation warnings can affect user decisions.
- Legacy/removed feature strings (`--pgp2`, older behaviors) can create maintenance noise.

### Study notes
- For active behavior analysis, prioritize **non-`#~`** entries in earlier parts of `ca.po` and current `.pot`.
- When reviewing updates, verify:
  - placeholder parity (`%s/%d/%lu/%08lX`, positional args),
  - plural correctness,
  - consistency of key terms (trust, revocation, secret/public key, signature validity).
- This chunk is best treated as historical context, not authoritative current UI text.
