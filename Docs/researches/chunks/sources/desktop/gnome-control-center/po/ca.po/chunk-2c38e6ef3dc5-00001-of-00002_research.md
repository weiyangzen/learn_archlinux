## CHUNK Notes: `sources/desktop/gnome-control-center/po/ca.po` (bytes 0–262144)

### Purpose
This chunk is the **Catalan localization catalog** for GNOME Control Center (`ca.po`). It maps English UI/source strings (`msgid`) to Catalan (`msgstr`) across many Settings panels (Apps, Network, Privacy, Power, Printers, System, etc.).

### Important symbols / configuration
- PO header metadata is present and current:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-04-02`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` + indexed plural forms
  - `msgctxt` for disambiguation
  - `#, c-format` for printf-style placeholders
- Top-of-file glossary/terminology guidance (Catalan conventions for terms like “sandbox”, “hotspot”, etc.) is a key consistency control.
- Source references (`#:`) link each string to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` locations.

### Dependencies
- Depends on gettext toolchain and GNOME i18n loading at runtime.
- Tightly coupled to upstream source string keys from many modules (display, keyboard, network, privacy, printers, users, remote desktop, etc.).
- Includes UI-markup-sensitive strings (`<b>`, `<a href=...>`, escaped entities like `&amp;`) and accelerator markers (`_`).

### Integration role
- This file is a cross-panel localization layer for the Settings app.
- It is not business logic, but it directly affects:
  - UI clarity and safety messaging
  - discoverability via translated search keywords in `.desktop` entries
  - action labels and dialog semantics (cancel/remove/unlock/authenticate flows)

### Risks observed
- High regression risk from:
  - placeholder mismatches (`%s`, `%d`, `%u`, `%1$s`)
  - context-sensitive mistranslations (`msgctxt` collisions)
  - mnemonic conflicts from `_` accelerator placement
  - malformed or altered inline markup
- Security/privacy strings are abundant; wording drift can mislead users on permissions, encryption, diagnostics, and remote access behavior.
- This is a **partial chunk** ending mid-entry, so completeness cannot be judged here.

### Study notes
- Verify formatting/placeholder parity with `msgfmt --check`.
- Audit translated `.desktop` keyword lists for search relevance.
- Review security-critical panels first: Privacy, Network/VPN, Remote Desktop, Device Security.
- Preserve glossary conventions at top when editing to avoid term drift across panels.
