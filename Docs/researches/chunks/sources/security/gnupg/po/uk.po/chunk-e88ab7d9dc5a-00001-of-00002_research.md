## `sources/security/gnupg/po/uk.po` (chunk `0-262144`, partial)

### Purpose
- Ukrainian gettext catalog for GnuPG/GnuPG-agent ecosystem UI, CLI help, warnings, and error messages.
- Localizes security-sensitive prompts (PIN/passphrase entry, key deletion/revocation, trust decisions, encryption/decryption warnings).

### Important symbols and configuration
- Standard PO header metadata (`Project-Id-Version`, `Language: uk`, `Plural-Forms`, translator info).
- Ukrainian plural logic is explicitly configured (`nplurals=3` expression).
- Many entries are `c-format`; placeholders like `%s`, `%d`, `%u`, `%lu`, `%zu`, `%lld` must remain compatible.
- Special tokenized msgids must preserve protocol conventions:
  - `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - escaped line-break tokens like `%%0A`
  - macro-like placeholders such as `@GPG@`, `@GPG_AGENT@`, `@EMAIL@`.
- Keyboard accelerators are encoded with `_` (and require careful placement).

### Dependencies and coupling
- Depends on GNU gettext PO/MO toolchain and runtime locale loading.
- Coupled to multiple GnuPG components via shared msgids: `gpg`, `gpg-agent`, `pinentry`, smartcard/PIV flows, keyserver/dirmngr flows, trustdb/TOFU messaging.
- Translation correctness depends on exact msgid stability and format-token compatibility from upstream source code.

### Integration role
- Feeds localized operator UX for command help, interactive key management, policy/trust workflows, and cryptographic status output.
- Directly affects user decisions in high-impact operations (revocation, key deletion, trust override, insecure-mode warnings).

### Risks observed in this chunk
- Multiple `#, fuzzy` entries indicate potentially stale/approximate translations.
- Several untranslated entries (`msgstr ""`) are visible.
- Some translated strings appear semantically shifted from source in places (possible meaning drift in warnings/prompts).
- Format-string and control-token corruption risk is high in this file class (could break runtime prompts or misreport details).
- Chunk ends mid-entry (`error retrieving CHV status from ...`), so full message/state cannot be assessed from this partial view.

### Study notes
- Prioritize QA on fuzzy/untranslated and security-critical prompts first (PIN/passphrase/trust/revocation/decryption warnings).
- Run strict format checks (e.g., gettext format validation) to catch `%`/token mismatches.
- Verify preserved protocol markers (`%%0A`, `|...|` prefixes, accelerator underscores) before shipping locale updates.

