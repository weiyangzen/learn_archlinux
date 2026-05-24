## `sources/security/gnupg/po/zh_CN.po` (CHUNK 1/2, bytes 0–262144)

### Purpose
This is a GNU gettext PO catalog for Simplified Chinese (`zh_CN`) in GnuPG. It localizes interactive prompts, warnings, errors, help text, and command descriptions across major components (`gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: GNU gnupg 2.3.8`
  - `PO-Revision-Date: 2022-10-22`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation structure:
  - `msgid`/`msgstr` pairs, `#, c-format` for printf placeholders.
  - `msgid_plural` + `msgstr[0]` (Chinese single plural form).
  - `#, fuzzy` marks uncertain/stale translations.
  - `#~` marks obsolete/deprecated entries.
- Special token conventions that must stay intact:
  - Placeholder macros: `%s`, `%d`, `%u`, `%F`, `%c`, `%lu`, etc.
  - Escapes used by pinentry: `%%0A`, `%%25`.
  - Prefix markers: `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`.
  - Product macros: `@GPG@`, `@GNUPG@`, `@DIRMNGR@`, etc.
  - Accelerator underscores (`_`) for UI hotkeys.

### Dependencies
- GNU gettext/libintl loading for runtime localization.
- Pinentry UI parser for special prefixes and line-break encoding.
- GnuPG component code paths that expect exact format placeholders and tokenized strings.
- Translator tooling (`Poedit` metadata present).

### Integration role
This file is a cross-component UX/security boundary:
- Users rely on localized confirmations for destructive/security-sensitive actions (key deletion, trust, revocation, passphrase policies, smartcard PIN/PUK operations).
- It also localizes diagnostics/help, affecting operability and troubleshooting in Chinese locales.

### Risks observed in this chunk
- `fuzzy` entries indicate potential mismatch with current source semantics.
- Some `msgstr` are empty (untranslated in this chunk), causing fallback to English.
- High-impact semantic drift risk in security prompts/warnings (small wording differences can change user decisions).
- Placeholder/token integrity is critical; any breakage can cause malformed output or incorrect runtime behavior.
- Accelerator/hotkey and yes/no token handling can be fragile (`yes/no`, `yY/nN` entries are intentionally special).
- Mixed terminology across modules may reduce clarity (agent/daemon/trust/policy wording consistency).

### Study notes
- Prioritize review of:
  - All `#, fuzzy` items.
  - Empty `msgstr` entries.
  - Strings with `c-format`, `%%0A`, and `|...|` prefixes.
- Validate that translations preserve intent, not just literal wording, for security prompts.
- Keep a shared glossary for key terms (trust, revocation, keygrip, policy, signer, issuer, etc.).
- Since this is chunk 1/2, final quality assessment needs chunk 2 to catch remaining untranslated/fuzzy/obsolete patterns.
