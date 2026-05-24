# Research: sources/security/gnupg/po/nl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/nl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/nl.po/chunk-ab2a3d16fda3-00001-of-00002_research.md` |
| 2 | 262144-277981 | `Docs/researches/chunks/sources/security/gnupg/po/nl.po/chunk-ab2a3d16fda3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ab2a3d16fda3-00001-of-00002`

## CHUNK Notes — `sources/security/gnupg/po/nl.po` (chunk `ab2a3d16fda3-00001-of-00002`)

### Purpose
This chunk is the Dutch (`nl`) gettext catalog for GnuPG-family tools. It localizes user-facing CLI output, prompts, warnings, and errors across multiple binaries (`gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, helpers).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version`, `PO-Revision-Date`, `Language: nl`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `charset=UTF-8`, generated/edited via Poedit.
- Gettext structures used heavily:
  - `msgid` / `msgstr`, `msgid_plural` with `msgstr[0]/[1]`
  - Flags: `#, c-format`, `#, fuzzy`
- Special token conventions that must remain structurally exact:
  - Placeholders: `%s`, `%d`, `%u`, `%lu`, `%zu`, `%F`, `%c`
  - Escapes in protocol/UI strings: `%%0A`, `%0A`, `%%25`
  - Context-like prefixes used by pinentry/audit: `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`
  - Build-time substitution tokens: `@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@GNUPG@`
  - Accelerator markers with underscores (`_OK`, `_Cancel`).

### Dependencies
- GNU gettext runtime and PO/MO compilation pipeline.
- GnuPG subsystems expecting exact format signatures:
  - pinentry integration,
  - agent/card/smartcard flows,
  - trustdb/TOFU logic,
  - keyserver/dirmngr/CRL/OCSP messaging.
- UI behavior depends on preserved control sequences and placeholders, not just literal text.

### Integration role
This file is a cross-cutting localization asset: one PO file supplies Dutch strings for many modules and security-sensitive interaction points (passphrase prompts, trust decisions, revocation, key deletion, certificate validation).

### Risks
- `fuzzy` entries may be stale or semantically wrong.
- Format-specifier drift can cause runtime format errors or misleading output.
- Security prompt mistranslation can alter user decisions (delete/revoke/trust/sign).
- Accelerator/shortcut collisions or broken `|...|` prefixed labels can degrade pinentry UX.
- Inconsistent handling of `%0A`/`%%0A` and newline semantics can break multi-line prompts.
- Some entries appear untranslated or awkward, increasing inconsistency risk.

### Study notes
- Prioritize review of:
  - `#, fuzzy` entries,
  - all `c-format` strings (placeholder parity),
  - destructive-action prompts (`delete`, `revoke`, `factory reset`),
  - trust/verification language (`trusted`, `bad signature`, `forgery`),
  - pinentry label/tooltip strings with control prefixes.
- Run gettext validation (`msgfmt --check-format`) and UI spot checks in Dutch locale for pinentry and key-management flows.

### Chunk 2: `chunk-ab2a3d16fda3-00002-of-00002`

## `sources/security/gnupg/po/nl.po` (CHUNK `ab2a3d16fda3-00002-of-00002`)

- **Purpose**: Dutch (`nl`) gettext catalog content for GnuPG user-facing text, mainly error/status/help strings for certificate validation, network lookups, Assuan IPC tooling, config management, and smartcard operations.
- **Chunk scope note**: This is a partial tail chunk (bytes `262144-277981`) and begins mid-fragment (`n"`), so file header/context (metadata, plural forms, etc.) is not visible here.

- **Important symbols/configuration**
  - `msgid`/`msgstr` pairs, many with `#, c-format`, meaning placeholder fidelity (`%s`, `%u`, `%d`) is required.
  - Security/network validation strings: LDAP URL checks, OCSP request/response handling, CRL checks, certificate chain/revocation status.
  - IPC/service terms indicate component wiring: `assuan_inquire`, `dirmngr`, `keyboxd`, socket/ADDR connection options.
  - CLI/help text for tools like `@GPG@-connect-agent`, `@GPGCONF@`, `gpg-check-pattern`; includes option descriptions and usage/syntax blocks.
  - Smartcard/YubiKey strings include destructive-flow warnings (UIF/factory reset), key replacement prompts, KDF/PIN setup.
  - `#~ msgid` entries are obsolete/fuzzy-retired strings preserved by gettext tooling.

- **Dependencies implied by strings**
  - GNU gettext runtime and PO compilation pipeline.
  - Upstream C modules emitting these exact `msgid`s (OCSP/CRL, LDAP, Assuan, card daemon flows).
  - Crypto/cert stack references in text (`gcry_md_open`, `ksba_cert_hash`) imply libgcrypt/KSBA-related call sites in source.

- **Integration role**
  - Provides localized diagnostics and operational guidance for security-critical workflows; operators rely on these strings during cert validation, daemon connectivity issues, and key/card management.
  - Acts as a contract with source code: `msgid` identity and format specifiers must match compiled call sites.

- **Risks**
  - Placeholder mismatch in `c-format` entries can cause runtime format errors or malformed output.
  - Translation wording drift in security states (`revoked`, `good`, “too old/non-current/future status”) can mislead operator decisions.
  - Obsolete `#~` entries may hide stale terminology if later reintroduced without review.
  - Multi-line help/usage translations can desync from actual option behavior after upstream CLI changes.

- **Study notes**
  - For code-to-text traceability, search source tree by exact `msgid` (e.g., OCSP/Assuan messages) to map each string to module/function ownership.
  - Prioritize review of high-impact phrases: revocation outcomes, trust/issuer failures, and interactive card-reset warnings.
  - Validate Dutch strings with `msgfmt --check-format` in CI to catch format-specifier regressions early.
