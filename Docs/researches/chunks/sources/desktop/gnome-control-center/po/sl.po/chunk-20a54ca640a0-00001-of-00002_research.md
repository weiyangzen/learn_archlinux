## `sources/desktop/gnome-control-center/po/sl.po` (chunk `00001-of-00002`)

### Purpose
This is the Slovenian (`sl_SI`) gettext catalog for GNOME Control Center.  
It maps English UI strings (`msgid`) to localized strings (`msgstr`) across many panels (Apps, Network, Power, Privacy, Users, etc.).

### Important symbols/configuration
- Header metadata is present and current-looking:
  - `Project-Id-Version: gnome-control-center master`
  - `POT-Creation-Date: 2026-05-05`
  - `PO-Revision-Date: 2026-05-07`
  - `Language: sl_SI`
  - `Plural-Forms: nplurals=4; ...`
- Core PO constructs heavily used:
  - `msgctxt` for disambiguation (e.g., security, rotation, profile quality).
  - `msgid_plural` + `msgstr[0..3]` for Slovenian plural logic.
  - `#, c-format` entries with placeholders (`%s`, `%d`, `%u`, `%1$s` etc.).
- UI semantics encoded in strings:
  - Mnemonics via `_` (GTK accelerators).
  - Markup-bearing strings (`<b>`, `<a href=...>`), which must remain structurally valid.
- Source references (`#:`) link each string to `.blp`, `.ui`, `.c`, `.desktop.in` origins.

### Dependencies
- Gettext toolchain/runtime (`msgfmt`, libintl).
- GNOME Control Center UI/resources and C sources that consume these IDs.
- Build/update flow from POT templates; translators/editors (Poedit metadata indicates Poedit 3.8).

### Integration role
- This file is the locale layer for most of GNOME Settings UX in Slovenian.
- It affects panel labels, toggles, error dialogs, security/privacy messaging, network and account flows, and desktop search keywords (`.desktop` search terms).

### Risks observed in this chunk
- **Format/placeholder risk:** `c-format` entries must keep specifiers/order exactly.
- **Mnemonic risk:** underscore accelerators can conflict or be malformed.
- **Markup risk:** HTML-like tags in translated strings can break rendering if altered.
- **Terminology consistency risk:** broad domain coverage increases inconsistent wording across panels.
- **Potential quality anomalies visible in chunk:** a few strings appear suspicious (e.g., stray symbols/punctuation or typo-like outputs), so lint/review is warranted before release.

### Study notes
- Treat this as a **partial file view** (chunk 1/2); do not assume completeness.
- High-value QA checks:
  - `msgfmt --check --check-format sl.po`
  - accelerator collision review
  - markup/tag balance validation
  - terminology pass on security/network/admin strings
- Prioritize entries tied to authentication, permissions, device security, and destructive actions (`Delete`, `Remove`, `Forget`) for semantic accuracy.
