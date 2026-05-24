## CHUNK: `sources/base-system/networkmanager/po/ne.po` (bytes 0-262144)

### Purpose
- Nepali (`Language: ne`) gettext catalog for NetworkManager UI/CLI/policy strings.
- Maps English `msgid` strings to Nepali `msgstr` translations used at runtime in nmcli/nmtui/libnm/polkit prompts and error output.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (older than template)
  - `Plural-Forms: nplurals=2; plural=n !=1`
- Translation mechanics visible in this chunk:
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#, c-format` and `%s/%d/%u/...` placeholders require strict format compatibility.
  - `msgctxt` used for context-sensitive strings (e.g., `"connection id fallback"`).
- Content scope in this chunk is broad: policy actions, device/connection type labels, validation/error messages, crypto/VPN parsing errors, and long `settings-docs.h.in` help text.

### Dependencies
- GNU gettext toolchain and locale loading (`.po` -> compiled `.mo` in build/install flow).
- Tight coupling to source strings extracted from many modules (e.g., `src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`).
- Depends on stable `msgid` text; any upstream wording change invalidates prior translation entries.

### Integration role
- Single localization surface spanning daemon, client libs, nmcli, nmtui, and policy prompts.
- Referenced source comments (`#:` paths) show this file is generated/maintained from xgettext extraction across the whole NetworkManager codebase.
- Acts as user-facing language layer; untranslated entries fall back to English.

### Risks
- High staleness risk: old PO revision date vs newer POT date implies likely untranslated drift.
- Many entries in this chunk are empty `msgstr ""`; Nepali users may get mixed English/Nepali UI.
- Numerous `fuzzy` entries and repeated generic translations (e.g., many connection types mapped to VPN-like text) can cause semantic inaccuracies.
- Formatting risk in translated `c-format` strings (placeholder/order mismatch) could break runtime messages.
- Chunk ends mid-entry (partial file view), so completeness/consistency cannot be confirmed from this segment alone.

### Study notes
- Prioritize auditing:
  1. `fuzzy` + `c-format` entries first.
  2. Core policy/auth/error paths next (polkit, device activation failures, secret prompts).
  3. Long `settings-docs` help blocks for terminology consistency.
- Useful quality checks for full file: `msgfmt --check --check-format` and fuzzy/empty entry statistics.
