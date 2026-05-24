# Research: sources/security/gnupg/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/el.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/el.po/chunk-7e51eabed632-00001-of-00002_research.md` |
| 2 | 262144-379324 | `Docs/researches/chunks/sources/security/gnupg/po/el.po/chunk-7e51eabed632-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e51eabed632-00001-of-00002`

### `sources/security/gnupg/po/el.po` (chunk `00001/00002`)

- **Purpose**
  - Greek (`Language: el`) gettext PO catalog for GnuPG-family tools (core `gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, pinentry-facing prompts, trust/TOFU/certificate/key management messages).
  - Provides localized CLI output, interactive prompts, warnings, help/usage text, and policy/security UI strings.

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version`, `PO-Revision-Date: 2017-09-14`, translator/team fields, UTF-8 encoding.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many entries marked `#, fuzzy` (needs review).
  - Numerous untranslated entries (`msgstr ""`).
  - Format-sensitive entries: `c-format` with `%s/%d/%u/%lu/%zu/...`; also escaped pinentry line breaks like `%%0A`.
  - Pinentry-special keys/prefixes that must be preserved exactly (e.g., `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`) and accelerator underscores (`_`).

- **Dependencies**
  - GNU gettext toolchain and runtime message lookup.
  - Strings are consumed by multiple binaries/components; correctness depends on exact key match and placeholder compatibility.
  - Pinentry behavior depends on special formatting conventions documented in translator comments.

- **Integration role**
  - Central localization layer for user-visible security flows: passphrase/PIN handling, key import/export, trust decisions, revocation, smartcard/PIV workflows, TLS/X.509 validation, and diagnostics.
  - Affects usability and operator decisions in sensitive operations (allow/deny, revoke, trust, delete, reset PIN, etc.).

- **Risks observed in this chunk**
  - **Staleness risk**: header indicates old revision date (2017) for an actively evolved message set.
  - **Coverage risk**: many empty `msgstr` entries likely fall back to English, creating mixed-language UX.
  - **Semantic risk**: `fuzzy` strings may be inaccurate for current msgids.
  - **Runtime-format risk**: any mismatch in `%` placeholders, `%%0A`, or special prefixes can break display or produce wrong prompts.
  - **Security UX risk**: mistranslations in trust/revocation/confirmation prompts can lead to unsafe user choices.
  - **Chunk boundary note**: this chunk ends mid-entry (`"failed to create a new cache object: %s\n"`), so final record validation needs chunk 2.

- **Study notes / next checks**
  - Run gettext validation (`msgfmt --check --check-format`) on full file.
  - Prioritize review of `fuzzy` and empty entries tied to security decisions and pinentry prompts.
  - Verify placeholder parity (`msgid` vs `msgstr`) and plural forms.
  - Preserve mandated literal segments/prefixes from translator comments exactly.

### Chunk 2: `chunk-7e51eabed632-00002-of-00002`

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
