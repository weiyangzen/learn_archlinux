## CHUNK Notes — `sources/security/gnupg/po/eo.po` (chunk `95f8305b3ff0`, 0–262144)

### Purpose
- Esperanto (`eo`) gettext catalog for GnuPG-family tools.
- Maps English `msgid` runtime/UI strings to localized `msgstr` values for CLI output, prompts, warnings, and Pinentry dialogs.

### Important symbols/configuration in this chunk
- PO header metadata is old (`Project-Id-Version: gnupg 1.0.6d`, `PO-Revision-Date: 2002-04-14`), indicating long-lived translation drift.
- Core gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural`, `msgstr[0]`, `msgstr[1]`
  - flags like `#, fuzzy` and `#, c-format`
  - obsolete entries prefixed with `#~`
- Pinentry-special strings and prefixes appear:
  - `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - `%%0A` escaped line-break conventions in formatted prompts.
- Interactive accelerator tokens and choice alphabets are present (e.g., `yY`, `nN`, `NnCcEeOoQq`), which are behavior-critical for TTY UX.

### Dependencies / interfaces
- Depends on GNU gettext tooling and GnuPG i18n loading at runtime.
- Consumed across multiple binaries/subsystems (visible in strings): `gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, `gpgconf`, `gpg-connect-agent`, key/cert/TOFU/card flows.
- Format-safe rendering depends on correct placeholder preservation (`%s`, `%d`, `%u`, `%lu`, `%zu`, etc.) and escaping.

### Integration role
- Central localization surface for security-sensitive user interactions:
  - passphrase/PIN entry
  - key deletion/revocation confirmations
  - trust decisions and signature verification results
  - card/token and certificate validation messaging
- If untranslated or fuzzy, fallback is typically English; otherwise localized Esperanto appears in CLI/pinentry.

### Risks observed from this chunk
- High staleness risk: many new strings are empty `msgstr ""` or still `fuzzy`.
- Potential semantic mismatch risk in security prompts (confirmation text, trust/revocation decisions).
- `c-format` placeholder mismatch risk can break output or cause runtime issues if edited incorrectly.
- Mixed legacy/obsolete entries (`#~`) can confuse maintenance and review.
- Plural and accelerator correctness must be preserved; mistakes can degrade UX or produce wrong prompt behavior.

### Study notes
- Treat as a high-impact localization file (security UX, not cosmetic only).
- Audit priorities:
  1. `#, c-format` entries for placeholder parity.
  2. Empty/fuzzy strings in security-critical prompts.
  3. Pinentry-prefixed strings and accelerator mappings.
  4. Plural entries consistency.
- Practical verification focus (when running checks later): gettext compile/check diagnostics and targeted runtime spot checks for key confirmation dialogs.
