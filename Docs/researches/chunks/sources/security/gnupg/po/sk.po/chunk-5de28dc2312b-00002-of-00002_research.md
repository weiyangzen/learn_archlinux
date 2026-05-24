### `sources/security/gnupg/po/sk.po` (CHUNK `chunk-5de28dc2312b-00002-of-00002`)

- **Purpose**
  - Slovak localization data for GnuPG user-facing text (errors, warnings, prompts, CLI help, key-edit commands).
  - This chunk is mostly **obsolete entries** (`#~`) and many **fuzzy translations** (`#, fuzzy`), indicating historical or not-fully-validated strings.

- **Important symbols / configuration cues**
  - `msgid` / `msgstr`: source English string to Slovak translation mapping.
  - `#~`: obsolete/disabled translation units retained for history.
  - `#, fuzzy`: translation likely outdated or uncertain.
  - Extensive printf-style placeholders (`%s`, `%d`, `%lu`, `%08lX`) that must remain structurally correct.
  - Includes command tokens and option/help text (`sign`, `lsign`, `revkey`, `--pgp2`, keyserver-related messages), implying UI/CLI surface coverage.

- **Dependencies**
  - GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
  - Message producers across multiple GnuPG components referenced by strings (e.g., `gpg`, `gpg-agent`, `scdaemon`, `gpgsm`, `gpgconf`, keyserver/dirmngr paths).

- **Integration role**
  - Supplies localized output for operational/security-critical flows: passphrase prompts, trust decisions, key generation/import/export, revocation, keyserver operations, cryptographic algorithm warnings.
  - Also localizes interactive key-edit menu vocabulary and status text used during command workflows.

- **Risks observed in this chunk**
  - High density of obsolete/fuzzy entries can cause drift from current behavior and inconsistent UX if merged/rehydrated incorrectly.
  - Security-impact risk from mistranslated confirmation prompts and trust/revocation language.
  - Placeholder integrity risk (`%` formats) if translations diverge from source specifiers.
  - Legacy protocol wording (`PGP 2.x`, IDEA, older algorithm guidance) suggests historical baggage that may confuse modern users if resurfaced.

- **Study notes**
  - Prioritize audit of fuzzy units tied to security decisions (`Do you really want...`, trust/revoke/passphrase/keyserver errors).
  - Validate format specifier parity (`msgid` vs `msgstr`) with automated checks.
  - Compare obsolete units against current POT to determine what is still relevant versus safely removable.
  - Because this is a partial chunk, global metadata (e.g., PO header/plural-form rules) is not visible here and should be checked in the file header separately.
