## CHUNK: `sources/security/gnupg/po/hu.po` (bytes 0–262144)

### Purpose
This is the Hungarian GNU gettext catalog for GnuPG. It maps English runtime strings (`msgid`) to Hungarian translations (`msgstr`) used across CLI tools, agent daemons, smartcard flows, key management dialogs, and security warnings.

### Important symbols / configuration
- PO metadata header defines catalog identity and locale (`Language: hu`, UTF-8, translator/team, revision date).
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `#, c-format` and `msgid_plural`/`msgstr[n]` indicate format-checked and pluralized messages.
- Pinentry-specific control prefixes appear, e.g. `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`; these are protocol/UI markers, not user text.
- Special escaping/protocol tokens are heavily used and must be preserved exactly: `%s`, `%d`, `%u`, `%zu`, `%0A`, `%%`, `@GPG@`/`@GNUPG@` macros.
- Accelerator/hotkey strings (`yY`, `nN`, `qQ`, `NnCcEeOoQq`, etc.) are locale-sensitive behavior, not just display text.

### Dependencies
- Consumed by GNU gettext tooling (`msgfmt`, runtime locale loaders).
- Bound to GnuPG component string IDs from `gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, and pinentry interactions.
- Correctness depends on format-string compatibility with upstream source messages.

### Integration role
This file is a user-facing security and UX layer for Hungarian users. It affects:
- Authentication/passphrase prompts.
- Key generation/edit/revocation workflows.
- Compliance/policy warnings and trust model messaging.
- Network/OCSP/CRL/keyserver diagnostics.
A translation error can change user decisions in high-impact crypto operations.

### Risks observed in this chunk
- Many entries are untranslated (`msgstr ""`) and many are `fuzzy`, so runtime fallback to English is likely.
- Large number of security-critical prompts/warnings increases risk of mistranslation impact.
- Format-token mismatch risk is high due dense `%` usage and `c-format` strings.
- Hotkey/accelerator mismatches can break interactive flows.
- Chunk ends mid-entry, so validation must include chunk 2 before concluding catalog integrity.

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Prioritize review of `fuzzy` and empty entries tied to passphrase, deletion, trust, and revocation prompts.
- Verify all `%` placeholders and plural forms against source.
- Audit pinentry label/tooltips for length constraints and accelerator behavior.
