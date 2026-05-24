# Research: sources/security/gnupg/po/da.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/da.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/da.po/chunk-e2338a31c954-00001-of-00002_research.md` |
| 2 | 262144-319220 | `Docs/researches/chunks/sources/security/gnupg/po/da.po/chunk-e2338a31c954-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e2338a31c954-00001-of-00002`

### `sources/security/gnupg/po/da.po` (CHUNK 1/2)

**Purpose**
- Danish gettext catalog for GnuPG user-facing text across multiple binaries/components (not just one module): `gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, pinentry-related prompts, trust/TOFU flows, key/card/cert operations.
- Maps English `msgid` strings to Danish `msgstr` used in CLI output, warnings, prompts, and help text.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: gnupg`
  - `PO-Revision-Date: 2017-11-02`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Gettext mechanics present throughout:
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%zu`, `%lld`, etc.
  - pluralized entries via `msgid_plural` + `msgstr[0]/msgstr[1]`
  - many `#, fuzzy` flags (translation uncertain/outdated)
  - untranslated entries (`msgstr ""`)
- Special protocol/UI markers that must be preserved exactly:
  - pinentry label prefixes like `|pinentry-label|...`, tooltips `|pinentry-tt|...`
  - audit prefixes `|audit-log-result|...`
  - runtime placeholders like `@GPG@`, `@GPG_AGENT@`, `@GNUPG@`
  - encoded line breaks `%%0A` and escaped `%` behavior instructions.

**Dependencies**
- GNU gettext PO workflow/tooling.
- Runtime consumers: GnuPG programs and pinentry; formatting correctness depends on C `printf`-style substitution.
- Semantic coupling to security UX flows (passphrase quality, trust decisions, certificate validation, key deletion confirmations).

**Integration role**
- Acts as a shared localization surface for security-critical interaction text.
- Affects command help, diagnostics, policy/compliance warnings, smartcard/PIN dialogs, keyserver/dirmngr behavior messaging, and trust database/tofu prompts.

**Risks**
- `fuzzy` or empty translations in critical prompts can degrade clarity or cause fallback to English.
- Any placeholder mismatch (`%` specifiers, `@TOKENS@`, `|prefix|`) can break rendering or produce incorrect runtime messages.
- Several entries show older terminology/format drift (quote style changes, updated algorithm/options text), indicating potential lag versus upstream strings.
- Security-sensitive prompts (delete/revoke/untrusted key warnings) need high translation precision to avoid user misinterpretation.

**Study notes**
- In chunk 2, verify continuation completeness and whether fuzzy/untranslated entries are resolved.
- Prioritize QA on:
  - `c-format` placeholder parity
  - plural forms correctness
  - pinentry-prefixed strings and `%%0A` handling
  - high-impact confirmation/warning prompts (revocation, deletion, trust, passphrase policy).

### Chunk 2: `chunk-e2338a31c954-00002-of-00002`

### `sources/security/gnupg/po/da.po` (chunk `e2338a31c954-00002-of-00002`)

- **Purpose**
  - Danish gettext catalog entries for GnuPG tooling, especially `dirmngr`, `gpg-connect-agent`, `gpgconf`, card/smartcard flows, and network/certificate paths (CRL/OCSP/LDAP/HTTP).
  - This chunk is largely operational text: CLI usage, diagnostics, runtime signal logs, and component-management messages.

- **Important symbols/configuration**
  - Gettext structure: `msgid` (source), `msgstr` (Danish), with flags like `#, fuzzy`, `#, c-format`.
  - Build/runtime placeholders appear in strings and must be preserved: `@GPG@`, `@GPGCONF@`, `@DIRMNGR@`, `@GNUPG@`, plus `%s/%d/%u` format tokens.
  - Includes many option/help strings that reflect config/command surface, e.g. component listing/changing, reload/launch/kill, Assuan socket/address connect, runtime activation of config changes.
  - Contains obsolete historical entries (`#~ msgid`/`#~ msgstr`) retained for translation history.

- **Dependencies**
  - GNU gettext PO tooling and runtime locale loading.
  - Tight coupling to GnuPG component binaries/protocol terms (`Assuan`, `dirmngr`, `keyboxd`, `gpg-agent`, smartcard/card daemon, OCSP/CRL/LDAP stack).

- **Integration role**
  - User-facing localization layer across multiple GnuPG executables; this file centralizes Danish text for shared and component-specific messages.
  - Affects both normal UX (help/usage) and security-critical operator interpretation (cert status, revocation, OCSP trust/signer checks, Tor/HTTP constraints).

- **Risks observed in this chunk**
  - Several entries are still `fuzzy` or untranslated (`msgstr ""`), risking fallback to English or incorrect Danish.
  - Potential semantic drift in fuzzy mappings (example pattern: source changed to `@DIRMNGR@`, translation still references `gpg-agent` semantics).
  - Format/placeholder mismatch risk in `c-format` entries if translators alter `%` specifiers.
  - Security/ops clarity risk: mistranslation of certificate/OCSP/CRL status or warning text can mislead incident/debug actions.

- **Study notes**
  - Prioritize review of `fuzzy` + empty `msgstr` entries tied to OCSP/CRL/LDAP/network failures and signal-handling logs.
  - Validate placeholder integrity (`@...@`, `%...`) with `msgfmt --check-format`.
  - Separate active vs obsolete strings during analysis; `#~` blocks are historical and should not drive current behavior assumptions.
