## Chunk Notes — `sources/security/gnupg/po/fi.po` (partial)

### Purpose
Finnish gettext translation catalog for GnuPG user-facing text across multiple components (not just `gpg`): agent/pinentry, smartcard, key management, trust/TOFU, keyserver/network, S/MIME, dirmngr, and diagnostics.

### Important symbols / configuration
- PO header metadata defines locale and encoding (`Language: fi`, UTF-8).
- Standard gettext entries:
  - `msgid` (source string), `msgstr` (Finnish translation).
  - Plurals via `msgid_plural` + `msgstr[0..]`.
- Workflow/status markers:
  - `#, fuzzy` = uncertain/outdated translation.
  - Empty `msgstr ""` = untranslated (falls back to source language at runtime).
  - `#~` entries = obsolete/deprecated translations kept for history.
- Special formatting conventions present:
  - `c-format` entries with `%s`, `%d`, `%u`, `%lu`, `%zu`, etc.
  - Escaped line breaks/control text for pinentry like `%%0A`.
  - Pinentry label prefixes like `|pinentry-label|...` and tooltip keys like `pinentry.genpin.tooltip`.
  - Accelerator markers `_` and doubled `__` handling in UI labels.

### Dependencies
- GNU gettext PO tooling and GnuPG i18n loading.
- Runtime consumers indicated by strings: `gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, etc.
- Tight coupling to source code format strings and option/help text for CLI UX.

### Integration role
Acts as the Finnish localization layer for security prompts, warnings, command usage/help, and operational logs. It directly affects clarity and safety of interactive decisions (passphrases, trust, revocation, deletion, smartcard operations).

### Risks
- **Security UX risk:** mistranslated prompts for destructive/security actions can cause user mistakes.
- **Format-string risk:** placeholder mismatches in `c-format` entries can break output or cause runtime issues.
- **Interaction risk:** wrong `_` accelerator/`|...|` handling can degrade pinentry usability.
- **Coverage risk:** many `fuzzy`/empty entries in this chunk imply fallback to English and inconsistent Finnish UX.
- **Drift risk:** large presence of obsolete/deprecated strings suggests upstream evolution outpacing localization updates.

### Study notes
- Prioritize review of untranslated/fuzzy strings in high-impact areas: passphrase/PIN dialogs, trust/revocation, key deletion, smartcard admin actions, TOFU conflict prompts.
- Validate all `c-format` placeholders and escaped sequences (`%%0A`, `%25`) against source.
- Check consistency of core crypto terminology (comment glossary at top is useful baseline).
- Revisit plural handling and modern algorithm vocabulary (ECC/Kyber/AEAD/TOFU/OCSP terms) for clarity and correctness.
