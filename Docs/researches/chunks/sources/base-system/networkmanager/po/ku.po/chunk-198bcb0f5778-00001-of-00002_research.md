## `sources/base-system/networkmanager/po/ku.po` (chunk 1/2)

### Purpose
Kurdish (`ku`) gettext catalog for NetworkManager UI/CLI/policy strings.  
This file maps English `msgid` strings to Kurdish `msgstr` translations used across daemon messages, `nmcli`, `nmtui`, libnm validation errors, and PolicyKit action prompts.

### Important symbols/config
- PO header metadata:
  - `Language: ku`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2007-01-02` (very old)
  - global `#, fuzzy` marker appears early.
- gettext control markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - `#, c-format` and `%s/%d/%u` placeholders require format-safe translations.
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`) disambiguates same `msgid` in different contexts.
- Source references (`#:`) point to many modules (`src/core/*`, `libnm-*`, `nmcli`, `nmtui`, policy files), showing broad string coverage.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and PO loading at runtime.
- NetworkManager components that emit these strings (core daemon, client libs, CLI/TUI, VPN helpers, crypto, settings validators).
- PolicyKit policy XML templates for authorization prompt text.

### Integration role
- Runtime localization layer for user-facing diagnostics and prompts.
- Centralizes translation for:
  - connection/device type names,
  - validation/parse errors,
  - auth/secret prompts,
  - policy permission descriptions,
  - network state/reason messages.

### Risks observed in this chunk
- High staleness risk: 2007 revision date versus 2022 POT base.
- Many empty `msgstr ""` entries -> likely fallback to English.
- Many `fuzzy` entries -> potentially incorrect semantics.
- Format-string risk in translated `c-format` entries (placeholder mismatch can break output or cause runtime warnings).
- Critical operational/security prompts (policy/auth/errors) may be untranslated or ambiguous for Kurdish users.

### Study notes
- Treat this as a **partially maintained locale** pending full refresh.
- Priority QA targets:
  - all `c-format` + `msgctxt` entries,
  - policy/action messages,
  - authentication and secret prompts.
- Useful checks (next step):
  - `msgfmt --check --statistics po/ku.po`
  - `msgattrib --only-fuzzy po/ku.po`
  - `msgmerge` against current POT to reduce stale/fuzzy drift.
