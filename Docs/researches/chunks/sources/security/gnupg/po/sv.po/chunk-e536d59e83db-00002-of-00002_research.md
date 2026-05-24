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
