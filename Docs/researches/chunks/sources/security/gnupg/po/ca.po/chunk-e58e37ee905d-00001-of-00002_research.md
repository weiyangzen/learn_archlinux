## `sources/security/gnupg/po/ca.po` (chunk 1/2)

**Purpose**
- Catalan (`ca`) gettext catalog for GnuPG user-facing messages.
- Provides localized text for multiple GnuPG components (not just `gpg`): `gpg-agent`, `pinentry`, smartcard flows, trustdb, key import/export, dirmngr/OCSP/CRL, gpgsm, gpgconf, etc.

**Important symbols/configuration**
- PO header metadata is present and old: `Project-Id-Version: gnupg 1.4.0`, revision date `2005-02-04`.
- Core PO structure: `msgid` (source English) -> `msgstr` (Catalan).
- Many entries are marked `#, fuzzy` (tentative/needs review).
- Formatting-sensitive flags appear often: `c-format`, plural forms (`msgid_plural`/`msgstr[n]`), escaped tokens like `%%0A`.
- Special control prefixes must be preserved exactly in translations:
  - `|pinentry-label|...`, `|pinentry-tt|...`
  - `|audit-log-result|...`
  - macro-like placeholders: `@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@EMAIL@`
- Translator comments explicitly warn about accelerator underscores and literal prefixes.

**Dependencies**
- GNU gettext runtime/tooling (`.po` catalog consumption by binaries).
- Tight coupling to GnuPG string contracts: format specifiers (`%s`, `%d`, `%u`, `%lu`, `%zu`), pinentry protocol conventions, and command help text generation.
- Indirect dependency on UI behavior in pinentry (button labels/tooltips, keyboard accelerators).

**Integration role**
- Acts as a shared localization layer across security-critical UX paths:
  - passphrase/PIN prompts
  - key deletion/revocation confirmations
  - trust and certificate validation warnings
  - daemon/network diagnostics and policy/compliance messaging
- Influences both interactive CLI output and pinentry dialogs.

**Risks**
- **Security UX risk:** mistranslation or ambiguity in confirmation/warning prompts can cause unsafe user actions.
- **Runtime risk:** incorrect format tokens or escaped sequences can break output or cause formatting errors.
- **Semantic drift:** very old base version plus many fuzzy/untranslated entries suggests mismatch with modern GnuPG behavior/features.
- **Consistency risk:** translator notes show historical terminology/style disputes; mixed wording may reduce clarity in critical flows.

**Study notes**
- Prioritize review of:
  1. `fuzzy` entries in passphrase/PIN/trust/revocation/certificate warnings.
  2. Entries with `c-format`, pluralization, and `%%0A`.
  3. Prefix-protected strings (`|...|`) and accelerator underscore rules.
- This chunk already shows broad component coverage; chunk 2 likely continues remaining command/help and daemon strings.
