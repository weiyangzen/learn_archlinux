# Research: sources/security/gnupg/po/uk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/uk.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/uk.po/chunk-e88ab7d9dc5a-00001-of-00002_research.md` |
| 2 | 262144-397255 | `Docs/researches/chunks/sources/security/gnupg/po/uk.po/chunk-e88ab7d9dc5a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e88ab7d9dc5a-00001-of-00002`

## `sources/security/gnupg/po/uk.po` (chunk `0-262144`, partial)

### Purpose
- Ukrainian gettext catalog for GnuPG/GnuPG-agent ecosystem UI, CLI help, warnings, and error messages.
- Localizes security-sensitive prompts (PIN/passphrase entry, key deletion/revocation, trust decisions, encryption/decryption warnings).

### Important symbols and configuration
- Standard PO header metadata (`Project-Id-Version`, `Language: uk`, `Plural-Forms`, translator info).
- Ukrainian plural logic is explicitly configured (`nplurals=3` expression).
- Many entries are `c-format`; placeholders like `%s`, `%d`, `%u`, `%lu`, `%zu`, `%lld` must remain compatible.
- Special tokenized msgids must preserve protocol conventions:
  - `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - escaped line-break tokens like `%%0A`
  - macro-like placeholders such as `@GPG@`, `@GPG_AGENT@`, `@EMAIL@`.
- Keyboard accelerators are encoded with `_` (and require careful placement).

### Dependencies and coupling
- Depends on GNU gettext PO/MO toolchain and runtime locale loading.
- Coupled to multiple GnuPG components via shared msgids: `gpg`, `gpg-agent`, `pinentry`, smartcard/PIV flows, keyserver/dirmngr flows, trustdb/TOFU messaging.
- Translation correctness depends on exact msgid stability and format-token compatibility from upstream source code.

### Integration role
- Feeds localized operator UX for command help, interactive key management, policy/trust workflows, and cryptographic status output.
- Directly affects user decisions in high-impact operations (revocation, key deletion, trust override, insecure-mode warnings).

### Risks observed in this chunk
- Multiple `#, fuzzy` entries indicate potentially stale/approximate translations.
- Several untranslated entries (`msgstr ""`) are visible.
- Some translated strings appear semantically shifted from source in places (possible meaning drift in warnings/prompts).
- Format-string and control-token corruption risk is high in this file class (could break runtime prompts or misreport details).
- Chunk ends mid-entry (`error retrieving CHV status from ...`), so full message/state cannot be assessed from this partial view.

### Study notes
- Prioritize QA on fuzzy/untranslated and security-critical prompts first (PIN/passphrase/trust/revocation/decryption warnings).
- Run strict format checks (e.g., gettext format validation) to catch `%`/token mismatches.
- Verify preserved protocol markers (`%%0A`, `|...|` prefixes, accelerator underscores) before shipping locale updates.

### Chunk 2: `chunk-e88ab7d9dc5a-00002-of-00002`

## `sources/security/gnupg/po/uk.po` (Chunk `e88ab7d9dc5a-00002-of-00002`)

- **Purpose**
  - Ukrainian gettext catalog entries for GnuPG components, mostly `scdaemon`, `gpgsm`, `dirmngr`, `dirmngr-client`, `gpgconf`, and `gpg-connect-agent`.
  - Provides localized CLI usage text, prompts, validation output, daemon logs, and error/warning messages (smartcard, X.509, CRL/OCSP, network/Tor, cache/database handling).

- **Important symbols/configuration patterns**
  - Standard PO structures: `msgid`/`msgstr`, `msgid_plural` with indexed plural forms, and translator comments.
  - Flags:
    - `#, c-format` for printf-style placeholder safety.
    - `#, fuzzy` for potentially stale/needs-review translations.
    - `#~` obsolete/deprecated strings retained for history.
  - Control/prompt markers embedded in strings (must be preserved): examples include `||`, `|N|`, `|AN|`, `|RN|`, and the alignment separator hint (`\x1f` before `:`).
  - Escaped protocol-ish payload formatting appears in prompts, e.g. `%%0A`.
  - Build-time tokens like `@SCDAEMON@`, `@GPGSM@`, `@DIRMNGR@`, `@GNUPG@`.

- **Dependencies inferred from message domains**
  - Gettext toolchain (`xgettext`/`msgfmt`) and runtime locale loading.
  - Tight coupling to GnuPG subsystems and terms: Assuan IPC, keybox/keyDB/keyboxd, CRL/OCSP flows, LDAP/HTTP/Tor behavior, smartcard/PIN/KDF workflows.
  - Messages reference lower-level libs/concepts (`libksba`, `gcry_md_*`) via error text.

- **Integration role**
  - User-facing trust and crypto-status communication layer for certificate validation, revocation handling, and card operations.
  - Impacts both interactive UX (PIN/cert prompts) and diagnosability (detailed daemon log lines and status strings).

- **Risks / quality concerns in this chunk**
  - Several untranslated `msgstr ""` entries remain.
  - Multiple `fuzzy` entries suggest source-string drift and possible semantic mismatch.
  - High risk if placeholders/control prefixes are altered: `%s/%d/%lu`, `|...|` markers, `%%0A`, and alignment control chars must stay structurally correct.
  - Security-sensitive wording (revocation/validity/trust/Tor warnings) must remain precise to avoid operator misinterpretation.

- **Study notes**
  - Prioritize audit of: untranslated + fuzzy entries, then placeholder parity checks (`msgid` vs `msgstr`).
  - Validate consistency of terms across PKI concepts (`сертифікат`, `видавець`, `CRL`, `OCSP`, `довірений/чинний`).
  - `#~` block at end is historical; useful for migration context but not active runtime output.
