# Research: sources/security/gnupg/po/zh_TW.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/zh_TW.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/zh_TW.po/chunk-37998b4f6435-00001-of-00002_research.md` |
| 2 | 262144-272055 | `Docs/researches/chunks/sources/security/gnupg/po/zh_TW.po/chunk-37998b4f6435-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-37998b4f6435-00001-of-00002`

### `sources/security/gnupg/po/zh_TW.po` (chunk 1/2)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for GnuPG user-facing text across multiple binaries/components (`gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, tools).
- Localizes CLI help, diagnostics, prompts, pinentry UI strings, crypto warnings, trust/cert/key-management flows.

**Important symbols/configuration seen**
- PO header metadata:
  - `PO-Revision-Date: 2024-10-02`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Lokalize 24.04.70`
- Standard gettext structures:
  - `msgid` / `msgstr`, plural entries `msgid_plural` + `msgstr[0]`
  - Flags: `#, c-format`, `#, fuzzy`, obsolete `#~`
- Special tokenized strings used by pinentry/UI:
  - Prefixes like `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`
  - Embedded escapes like `%%0A` for line breaks in protocol text
  - Placeholder-sensitive strings (`%s`, `%d`, `%u`, `%lu`, `%F`, `%c`, etc.)

**Dependencies**
- GNU gettext toolchain/runtime (`libintl`) and PO compilation (`msgfmt`).
- GnuPG components that consume these message IDs at runtime.
- Pinentry protocol/UI conventions (accelerator markers `_`, `%%0A`, token prefixes).

**Integration role**
- This file is a shared localization layer for most of GnuPG’s security-critical UX: passphrase entry, key operations, trust decisions, certificate validation, CRL/OCSP/network errors, and command usage text.
- Translation correctness directly affects operator decisions in security workflows.

**Risks / quality concerns in this chunk**
- Multiple `fuzzy` entries indicate unfinished or potentially incorrect translations.
- At least one obvious placeholder/content mismatch risk:
  - `msgid "Quality:"` vs `msgstr "優劣程度: %s"` (extra `%s` in translation).
- Some fuzzy entries appear to carry unrelated prior translations (classic PO merge hazard), which can produce wrong runtime text if not reviewed.
- Inconsistent localization style (mixed English terms, punctuation/terminology drift) may reduce clarity in critical prompts.
- Large volume of `c-format` strings means high risk if placeholders diverge in count/type/order.

**Study notes / next checks**
- Run strict format validation (`msgfmt --check-format`) on `zh_TW.po`.
- Review all `#, fuzzy` entries first (highest regression risk).
- Diff against `msgid` for placeholder parity and protocol token preservation (`|...|`, `%%0A`, accelerators `_`).
- Continue with chunk 2 to confirm whether additional fuzzy/obsolete blocks or format hazards exist.

### Chunk 2: `chunk-37998b4f6435-00002-of-00002`

### `sources/security/gnupg/po/zh_TW.po` (chunk `00002-of-00002`)

**Purpose**
- This chunk is a Traditional Chinese (`zh_TW`) gettext PO localization segment for GnuPG user-facing text.
- It mostly contains **obsolete entries** (`#~`) and some **fuzzy** translations (`#, fuzzy`), indicating historical or not-fully-validated translations rather than active canonical strings.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source string to translated string mapping.
- `#~ msgid` / `#~ msgstr`: obsolete entries kept for translator history; typically not used in compiled catalogs.
- `#, fuzzy`: translation flagged as uncertain and requiring review.
- `msgid_plural` + `msgstr[0]`: pluralization support.
- Many format-sensitive tokens appear and must stay structurally correct:
  - printf-style placeholders: `%s`, `%d`, `%ld`, `%lu`, `%u`, `%.*s`
  - command/option literals: `--sign`, `--symmetric`, `--edit-key`, `--pgp2`
  - protocol/component identifiers: `gpg-agent`, `dirmngr`, `libgcrypt`, `TOFU`

**Dependencies**
- Gettext PO toolchain and plural-form handling.
- Runtime message producers across GnuPG components (`gpg`, `gpg-agent`, directory/keyserver paths, smartcard flows).
- Correct placeholder compatibility with C-format logging/CLI output.

**Integration Role**
- Provides localized help, warnings, and error/status text for cryptographic operations, key management, agent communication, smartcard storage, and keyserver/dirmngr interactions.
- Even obsolete/fuzzy entries act as translator memory and migration context for future string updates.

**Risks**
- Placeholder drift risk in fuzzy/legacy entries (format mismatch can break output or crash formatting paths if reactivated).
- Security UX risk from mistranslated warnings (passphrase prompts, unprotected subkey export, trust/self-signature diagnostics).
- Terminology inconsistency across old entries may confuse users if strings are revived without normalization.
- Because this is a partial chunk and largely obsolete content, active-usage assumptions must be verified against non-`#~` entries and compiled MO output.

**Study Notes**
- Prioritize auditing non-obsolete `msgid` coverage first; treat this chunk as historical backlog.
- If updating, run `msgfmt --check-format` to validate placeholders.
- Review fuzzy entries touching trust model, TOFU, and agent/protocol errors first, since they impact user decision-making and debugging quality.
