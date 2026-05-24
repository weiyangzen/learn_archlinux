## `sources/security/gnupg/po/cs.po` (CHUNK: bytes 262144–344250)

- **Purpose**
  - Czech localization catalog (`.po`) for GnuPG user-facing strings: CLI help, diagnostics, prompts, and daemon/protocol messages (Assuan, dirmngr, keyboxd, OCSP/CRL, smartcard/YubiKey, gpgconf).

- **Important symbols / structure in this chunk**
  - Standard gettext pairs: `msgid` (source English) → `msgstr` (Czech).
  - Flags and markers:
    - `#, c-format` indicates printf-style placeholders must stay compatible.
    - `#, fuzzy` appears on at least one obsolete entry.
    - `#~` marks obsolete/retired translations kept for history.
  - Macro-like tokens in strings (must be preserved): `@GPG@`, `@GPGCONF@`, `%s`, `%d`, `%%0A`, option syntax like `|NAME|`.

- **Dependencies**
  - Built/validated by gettext tooling (`msgfmt`, PO processing in GnuPG build).
  - Runtime coupling to exact source strings emitted by GnuPG components; placeholder and token fidelity is required for safe formatting and correct UX.

- **Integration role**
  - Supplies Czech text for multiple binaries and subsystems, not just one command.
  - Acts as the localization layer for security-critical workflows (certificate validation status, card PIN/UIF prompts, component launch/config checks).

- **Risks observed in this chunk**
  - One visible untranslated entry: `msgid "run various checks on the keys"` has empty `msgstr`.
  - Large obsolete block (`#~`) can hide stale wording and increase maintenance noise.
  - High placeholder-safety risk in `c-format` lines if `%` tokens diverge from `msgid`.
  - Some translated security prompts/warnings are high-impact; ambiguity here can cause operator error.

- **Study notes / next checks**
  - Run format validation (`msgfmt --check-format`) and untranslated/fuzzy audits.
  - Review plural/header metadata (`Plural-Forms`, charset, project/version headers) in earlier chunk(s).
  - Prioritize review of active security prompts (OCSP/CRL/card operations) for clarity and consistency.
