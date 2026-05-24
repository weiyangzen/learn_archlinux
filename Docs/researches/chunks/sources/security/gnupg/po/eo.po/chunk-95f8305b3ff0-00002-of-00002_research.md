## `sources/security/gnupg/po/eo.po` (chunk `95f8305b3ff0-00002-of-00002`)

### Purpose
This chunk is an Esperanto gettext catalog segment for GnuPG user-facing text, mostly **obsolete entries** (`#~`) plus some `#, fuzzy` markers. It preserves historical CLI prompts, warnings, and status/error messages related to key management and trust processing.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Esperanto translation.
- `#~`: obsolete/deprecated translation unit (kept for history, typically not active).
- `#, fuzzy`: translation marked uncertain/outdated and needing review.
- C-style format placeholders appear in many strings (`%s`, `%d`, `%lu`, `%08lX`) and must stay structurally aligned with source strings.
- Includes command aliases and option-help text (examples: `--nrsign-key`, `--delete-key`, `--delete-secret-key`, trust/keyserver/help text).

### Dependencies
- GNU gettext PO tooling (`msgfmt`, merge/update workflows) for localization processing.
- GnuPG code paths that emit these exact `msgid` literals at runtime.
- Locale selection/runtime i18n plumbing in GnuPG for rendering Esperanto messages.

### Integration role
- Provides localized UX for security-critical workflows: key generation, signature verification, revocation, trustdb checks, keyserver operations, passphrase prompting, file/keyring I/O errors.
- Also localizes safety warnings (weak RNG, revoked/expired keys, deprecated algorithms), which directly affect user decision quality.

### Risks
- High proportion of obsolete/fuzzy entries suggests translation drift versus current code.
- Security wording can become misleading if old prompts are revived or copied (e.g., legacy algorithm/keysize guidance).
- Placeholder mismatch risk in translated strings can cause runtime formatting issues.
- Inconsistent or stale command-term translations may confuse interactive key-edit operations.

### Study notes
- This chunk is dominated by **historical message inventory**, not authoritative current behavior.
- Review active (non-`#~`) entries separately before making UX/security conclusions.
- Prioritize validation of:
  - format-specifier fidelity,
  - modern crypto guidance strings,
  - trust/revocation wording accuracy in active catalog entries.
