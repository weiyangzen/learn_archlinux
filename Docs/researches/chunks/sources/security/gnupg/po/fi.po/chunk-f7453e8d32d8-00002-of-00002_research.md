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
