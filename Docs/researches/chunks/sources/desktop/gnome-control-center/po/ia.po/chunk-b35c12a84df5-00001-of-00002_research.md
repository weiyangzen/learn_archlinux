## `sources/desktop/gnome-control-center/po/ia.po` (chunk 1/2)

**Purpose**  
Interlingua (`ia`) localization catalog for GNOME Control Center. It maps English UI strings (`msgid`) to translated strings (`msgstr`) across many settings panels (Apps, Network, Privacy, Users, Power, etc.).

**Important symbols/configuration**  
- PO header defines translation metadata and behavior:
  - `Language: ia`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2025-09-07`
  - `PO-Revision-Date: 2025-09-09`
- Uses standard gettext constructs:
  - `msgctxt` for disambiguation (same English word in different contexts)
  - `msgid_plural` + `msgstr[0]/[1]` for pluralization
  - Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.xml.in`, `.desktop.in` origins.

**Dependencies**  
- GNU gettext toolchain and GNOME i18n flow (string extraction + compile to `.mo`).
- Tight coupling to UI definition files and C sources listed in references; any upstream string change can invalidate/fuzz entries.

**Integration role**  
This file is the locale layer for runtime UI text in GNOME Settings. It affects accessibility labels, dialog actions, warnings, search keywords, and permission/security messaging.

**Risks / quality concerns observed in this chunk**  
- Many untranslated entries (`msgstr ""`) remain, including user-facing error and security text.
- Possible translation defects:
  - `cc-add-user-dialog.c:362` `_Next` translated as `hhhhhh` (likely accidental corruption).
  - Minor quality issue: `Plus informationS` capitalization typo.
- Mnemonic accelerators (`_`) must stay unique/appropriate per dialog; large file size increases collision risk.
- Search keyword entries in `.desktop.in` are sensitive; missing/poor translation can reduce discoverability.

**Study notes for continuation**  
- In chunk 2, verify remaining untranslated/fuzzy entries and consistency of key terms (permissions, privacy, security, networking).  
- Prioritize fixes for broken/garbled strings and high-impact dialogs (auth, deletion, security warnings).
