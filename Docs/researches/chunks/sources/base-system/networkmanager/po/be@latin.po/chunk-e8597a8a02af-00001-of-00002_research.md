## CHUNK Research Notes — `sources/base-system/networkmanager/po/be@latin.po` (bytes 0–262144)

### Purpose
- Belarusian (Latin script, `be@latin`) gettext catalog for NetworkManager.
- Maps English `msgid` strings from many NetworkManager components to localized `msgstr`.
- In this chunk, most entries are untranslated (`msgstr ""`), so it mostly reflects source strings and feature surface.

### Important symbols / configuration
- PO header fields define localization behavior:
  - `Language: be@latin`
  - `Plural-Forms: nplurals=3; ...` (critical for plural selection logic)
  - metadata (`Project-Id-Version`, `POT-Creation-Date`, translator/team info).
- Gettext mechanics present:
  - `msgid` / `msgstr`
  - `msgctxt` (contextual disambiguation, e.g., connection-id fallback)
  - flags like `c-format` (format placeholders must remain valid), `fuzzy` (possibly outdated translation).
- Source references (`#:`) point to many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`, policy files), giving a broad index of where strings originate.
- Large embedded documentation strings from `settings-docs.h.in` expose supported connection properties and semantics.

### Dependencies
- GNU gettext toolchain and PO compilation (likely to MO at build/install time).
- NetworkManager runtime i18n hooks in daemon, `nmcli`, `nmtui`, client libs, and polkit policy descriptions.
- Tight coupling to source string stability: changed `msgid` invalidates previous translations.

### Integration role
- User-facing text layer for:
  - Polkit authorization prompts.
  - Device/connection type names.
  - Validation and error messages across settings parsing/verification.
  - CLI/TUI prompts and help text.
  - Long-form property documentation surfaced by tooling.
- Also useful as a cross-module inventory of features (WireGuard, OVS, SR-IOV, MACsec, routing rules, etc.).

### Risks
- High untranslated volume in this chunk means fallback to English likely.
- `fuzzy` entries risk stale or incorrect meanings.
- `c-format` strings are sensitive: placeholder mismatch can break output or crash formatting paths.
- Security/ops implications: mistranslated auth/policy/error messages can mislead users during sensitive actions.

### Study notes
- Treat this file as both localization artifact and feature map.
- For behavior analysis, follow `#:` references back to C sources where validation rules/messages originate.
- Pay extra attention to:
  - Plural handling correctness.
  - Format-string integrity.
  - Policy and auth-related message quality.
- This is a partial chunk; continuation likely includes remaining settings-docs strings and additional entries.
