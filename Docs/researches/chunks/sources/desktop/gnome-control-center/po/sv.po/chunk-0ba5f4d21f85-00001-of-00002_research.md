## `sources/desktop/gnome-control-center/po/sv.po` (chunk `00001/00002`)

### Purpose
Swedish (`sv`) gettext catalog for GNOME Control Center UI text.  
This chunk contains metadata plus a large cross-panel set of `msgid` → `msgstr` translations used in dialogs, panel labels, errors, and security/network/device messaging.

### Important symbols / configuration
- Header metadata defines translation/catalog behavior:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-25`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Gettext features heavily used:
  - `msgctxt` for disambiguation (same English text, different meaning)
  - `msgid_plural` + `msgstr[0|1]` for Swedish pluralization
  - `#, c-format` for runtime format substitutions (`%s`, `%d`, `%u`, etc.)
- Source references (`#:`) map each string to concrete UI/code locations (`.blp`, `.ui`, `.c`, `.desktop.in`, policy files), useful for traceability.

### Dependencies
- GNU gettext tooling and runtime locale loading (`.po` → compiled `.mo`).
- GNOME Control Center modules/panels that call gettext for labels/errors.
- GTK/Libadwaita UI definitions (`.blp`/`.ui`) and C code that consume these keys.

### Integration role
- Central localization asset spanning many subsystems: apps permissions, display, network/Wi-Fi/VPN/WireGuard, privacy/security, users/auth, power, printers, sharing, sound, system info, etc.
- Ensures Swedish UX consistency across both static UI and dynamic status/error messages.

### Risks
- Placeholder integrity risk: translated `c-format` strings must preserve specifiers/order exactly.
- Markup/mnemonic risk:
  - UI markup (`<a href=...>`, `<b>...</b>`) must remain structurally valid.
  - `_` accelerator markers can conflict or be dropped.
- Terminology consistency risk across large surface area (security/network jargon, product names, protocol names).
- Chunk is partial (file ends mid-entry in this view), so final validation requires full-file checks.

### Study notes
- This file is a strong architectural index: referenced paths reveal feature boundaries and component ownership without reading implementation first.
- For source research, use the `#:` paths as jump points into panel code when investigating behavior tied to specific user-facing strings.
- Prioritize audits around high-impact strings: auth/security warnings, destructive actions, and network setup flows.
