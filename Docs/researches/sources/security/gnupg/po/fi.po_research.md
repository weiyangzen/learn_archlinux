# Research: sources/security/gnupg/po/fi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/fi.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/fi.po/chunk-f7453e8d32d8-00001-of-00002_research.md` |
| 2 | 262144-309679 | `Docs/researches/chunks/sources/security/gnupg/po/fi.po/chunk-f7453e8d32d8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f7453e8d32d8-00001-of-00002`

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

### Chunk 2: `chunk-f7453e8d32d8-00002-of-00002`

## `sources/security/gnupg/po/fi.po` (chunk `f7453e8d32d8-00002-of-00002`)

- **Purpose:** Finnish localization catalog for GnuPG-family tools (`gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `gpgconf`). This chunk is mostly legacy/retired UI and error text.
- **Important symbols/configuration:**
  - PO constructs: `msgid` (source string), `msgstr` (Finnish translation).
  - `#~` marks **obsolete** entries; many strings here are no longer active.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - Extensive printf-style placeholders (`%s`, `%d`, `%u`, `%08lX`) and escaped newlines must stay structurally identical to source strings.
- **Dependencies:** GNU gettext PO toolchain (`msgfmt`, merge/update flows) and GnuPG runtime i18n lookup keyed by exact `msgid`.
- **Integration role:** Provides localized operator-facing messages for crypto operations (key generation, trust DB, keyserver I/O, passphrase prompts, algorithm warnings). Even obsolete entries document prior behavior and migration history.
- **Risks:**
  - Placeholder/order mismatch can break runtime formatting or produce misleading diagnostics.
  - `fuzzy` translations may be semantically wrong for security-critical prompts.
  - Many entries reference deprecated crypto/legacy modes (PGP2, IDEA, old keysize guidance), so accidental reactivation could surface outdated security UX.
  - Because this is a byte-chunk view, global PO validity (headers, plural forms, encoding metadata) is not verifiable here.
- **Study notes:**
  - Prioritize review of non-obsolete (`#~` absent) security prompts and warnings for translation precision.
  - Validate format specifier parity automatically during CI/l10n checks.
  - Treat this chunk as historical-heavy; cross-check against current upstream English strings before editing.
