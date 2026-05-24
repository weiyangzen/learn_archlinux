## `sources/security/gnupg/po/ka.po` (chunk 1/2)

**Purpose**
- Georgian (`ka`) gettext catalog for GnuPG 2.5.2-beta38 UI/CLI messages.
- Localizes prompts, warnings, help text, and diagnostics across multiple binaries/components.

**Important symbols/configuration**
- Standard PO header fields: `Project-Id-Version`, `PO-Revision-Date`, `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Poedit 3.8`.
- Uses gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` + `msgstr[0..1]`
  - format-marked strings (`#, c-format`) with `%s`, `%d`, `%u`, `%lu`, `%zu`, etc.
  - translator notes and control tokens (must often be preserved verbatim), e.g. `|pinentry-label|`, `|audit-log-result|`, `%%0A`, accelerator underscores (`_`).
- Contains fuzzy and untranslated entries (`msgstr ""`) in this chunk.

**Dependencies and coupling**
- Runtime dependency on GNU gettext message lookup.
- Message domains clearly tied to GnuPG subsystems:
  - `gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `keyboxd`, `gpgsm`, trustdb/TOFU/keyserver paths.
- Strong coupling to command-line option grammar and security prompts (key deletion, trust, revocation, passphrase policy, card PIN/PUK flows).

**Integration role**
- Acts as the Georgian language surface for security-critical user decisions.
- Correct placeholder preservation is essential because source code injects dynamic values and line breaks (`%%0A`) into prompts.
- Supports both interactive TTY and pinentry UI text, including button labels and tooltips.

**Risks observed in this chunk**
- Incomplete localization: several empty `msgstr`, fuzzy markers, and mixed-language outputs.
- High breakage risk if format specifiers/tokens are altered, reordered incompatibly, or dropped.
- Accelerator/key-label semantics can break UI usability if `_` handling is wrong.
- Security UX risk: mistranslated trust/revocation/deletion prompts can cause incorrect user actions.

**Study notes**
- Validate with strict format checks (`msgfmt --check-format`) and review fuzzy/empty entries first.
- Audit all strings with control prefixes (`|...|`) and escaped `%` sequences.
- Compare terminology consistency for key lifecycle actions (sign/revoke/delete/trust) before finalizing chunk 2.
