# Research: sources/security/gnupg/po/sv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/sv.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/sv.po/chunk-e536d59e83db-00001-of-00002_research.md` |
| 2 | 262144-315430 | `Docs/researches/chunks/sources/security/gnupg/po/sv.po/chunk-e536d59e83db-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e536d59e83db-00001-of-00002`

## `sources/security/gnupg/po/sv.po` (chunk 1/2)

### Purpose
Swedish gettext catalog for GnuPG user-facing strings across multiple components (not just one binary), including CLI messages, pinentry prompts, smartcard flows, key management, trust/TOFU, OCSP/CRL, and daemon diagnostics.

### Important symbols and configuration
- PO header defines locale behavior and tooling:
  - `Language: sv`, `charset=utf-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `PO-Revision-Date: 2026-01-10`
  - `X-Generator: Poedit 3.8`
- Format-sensitive entries:
  - `#, c-format` with `%s/%d/%u/%lu/%zu/...`
  - `msgid_plural` + `msgstr[0]/msgstr[1]`
- Special protocol/UI markers that must be preserved:
  - `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - escaped newlines and pinentry line breaks (`%%0A`)
  - alignment/control markers (`\x1f`-related strings)
  - template tokens (`@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@EMAIL@`)
- Keyboard accelerator semantics are encoded with `_` in pinentry labels.

### Dependencies and coupling
- Coupled to GNU gettext/libintl behavior and PO tooling (`msgfmt`, Poedit).
- Strings are consumed by many GnuPG programs: `gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, `gpg-connect-agent`, `kbxutil`, etc.
- Pinentry-specific strings depend on pinentry parser conventions (prefix tags, accelerator handling, `%%0A` rendering).

### Integration role
This file is a localization boundary between core crypto/daemon code and Swedish UX. It directly affects operator decisions in high-risk paths (deletion/revocation prompts, trust decisions, passphrase handling, cert validation warnings).

### Risks observed in this chunk
- One clearly untranslated entry:  
  - `msgid "update even unchanged keys"` has empty `msgstr ""`.
- At least one `#, fuzzy` entry indicates uncertain/stale translation mapping (needs review before release quality).
- High breakage risk if placeholders or escape patterns are altered (`c-format`, `%%0A`, `@...@`, `|...|` prefixes, `_` accelerators).
- Large number of security-critical prompts increases impact of wording ambiguity/inconsistency.

### Study notes for continuation/review
- Run strict PO validation (`msgfmt --check --check-format`) on full file.
- Audit all `fuzzy` and empty translations before shipping.
- Verify accelerator usability/collisions in pinentry button labels.
- In chunk 2, continue checking for truncated/incomplete entries and format-token parity.

### Chunk 2: `chunk-e536d59e83db-00002-of-00002`

## CHUNK: `sources/security/gnupg/po/sv.po` (chunk-e536d59e83db-00002-of-00002)

### Purpose
This chunk is the latter part of the Swedish gettext catalog for GnuPG. It localizes CLI/help/error text for multiple tools (`gpgconf`, `gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, card/YubiKey flows), plus many historical/obsolete entries.

### Important symbols and configuration
- Gettext primitives:
  - `msgid` (source English key), `msgstr` (Swedish translation).
  - `#, c-format` marks printf-style placeholders that must match (`%s`, `%d`, `%u`, `%lu`).
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` for plural handling.
- Metadata markers:
  - `#~` = obsolete/deprecated entries kept for reference.
  - `#, fuzzy` = uncertain/stale translation candidates.
- Tokenized/help formatting conventions:
  - Option placeholders like `|COMPONENT|`, `|FILE|`, `|NAME|`.
  - Build-time substitution macros like `@GPGCONF@`, `@GNUPG@`.
  - Embedded newlines and prompts (`\n`, trailing spaces in `"(y/N) "`).

### Dependencies
- Depends on GNU gettext/msgfmt pipeline and GnuPG i18n loading.
- Coupled to exact upstream `msgid` strings in source; msgid changes invalidate mappings.
- Runtime dependency on locale selection (`sv`) for Swedish UI output.

### Integration role
- Provides Swedish UX text for:
  - Configuration management (`gpgconf` component listing/checking/reload/launch/kill).
  - Smartcard/TPM/network/passphrase/card-auth flows.
  - Diagnostics and operational warnings/errors.
- Obsolete `#~` block preserves prior translations for retired or changed code paths.

### Risks
- Placeholder mismatch risk in `c-format` strings can break runtime formatting.
- `fuzzy` and obsolete density suggests translation drift vs current upstream wording.
- Security-sensitive prompts/warnings (passphrase, key trust, card reset, PKA/TOFU/keyserver) can be misinterpreted if wording is inaccurate.
- Inconsistent quoting/terminology across old/new strings may reduce operator clarity.

### Study notes
- This chunk is mostly data, not logic; review quality via:
  - `msgfmt --check-format` for format-string safety.
  - Focused audit of active (non-`#~`) security and card-management prompts.
  - Diff against newer upstream `sv.po` to prune stale `fuzzy` entries and verify modern terms.
- String clusters can be used to map feature coverage quickly: `gpgconf` commands, card/YubiKey ops, agent/dirmngr connectivity, legacy PGP2/keyserver paths.
