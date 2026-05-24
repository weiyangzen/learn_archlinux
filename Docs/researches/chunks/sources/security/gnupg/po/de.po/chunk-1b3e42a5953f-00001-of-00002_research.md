### `sources/security/gnupg/po/de.po` (CHUNK `chunk-1b3e42a5953f-00001-of-00002`)

**Purpose**
- German gettext catalog for GnuPG (`Language: de`), providing localized UI/CLI/log/prompt strings across multiple binaries.
- Header shows active maintenance (`Project-Id-Version: gnupg-2.5.15`, `PO-Revision-Date: 2026-04-24`).

**Important symbols / configuration**
- Standard PO primitives: `msgid`, `msgstr`, `msgid_plural`, indexed plural forms (`msgstr[0]`, `msgstr[1]`).
- Plural rule is explicit: `Plural-Forms: nplurals=2; plural=n != 1;`.
- Format-sensitive entries marked `#, c-format` with `%` placeholders (`%s`, `%d`, `%u`, `%lu`, etc.).
- Pinentry-specific control conventions appear heavily:
  - Prefix namespaces like `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`.
  - Accelerator conventions using `_` (and escaped `__` behavior noted in translator comments).
  - Embedded line-break encoding via `%%0A` in prompt strings.
- Includes translated command help/usage/options for many tools (`gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, `gpgv`, etc.).

**Dependencies**
- GNU gettext toolchain/runtime for `.po` consumption.
- Tight coupling to GnuPG source msgids: option names, protocol tokens, and format strings must remain exact.
- Pinentry rendering/parsing expectations for labeled prefixes, hotkeys, and linebreak escape semantics.

**Integration role**
- Central localization layer for user-facing behavior: security prompts, warnings, trust decisions, card/PIN workflows, diagnostics, and command help.
- Affects usability and safety of high-stakes operations (key deletion, trust/revocation, passphrase policy, certificate validation).

**Risks**
- Placeholder mismatch or altered specifiers in `c-format` strings can cause runtime formatting faults or misleading output.
- Security-critical prompt mistranslation can change user decisions (e.g., revoke/delete/accept trust).
- Prefix tokens (`|...|`) and accelerator markers are fragile; accidental edits can break UI behavior in pinentry.
- Inconsistencies in terminology (Passphrase/PIN/Passwort, trust/revocation wording) may confuse operators.
- This chunk ends mid-entry, so completeness/consistency checks require the second chunk.

**Study notes**
- Validate with gettext QA (`msgfmt --check-format`) and placeholder parity checks against source templates.
- Prioritize review of destructive-action prompts and certificate/trust warnings.
- When continuing with chunk 2, confirm no broken multiline entries around the truncation boundary and audit untranslated/fuzzy sections if present.
