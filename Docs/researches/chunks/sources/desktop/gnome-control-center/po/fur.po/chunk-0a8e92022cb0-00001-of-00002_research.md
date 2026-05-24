## `sources/desktop/gnome-control-center/po/fur.po` (chunk `0a8e92022cb0-00001-of-00002`)

**Purpose**
- Friulian (`fur`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Friulian translations (`msgstr`) across many panels (Applications, Network, Privacy, Power, Printers, Users, etc.).

**Important symbols / configuration**
- PO header metadata defines translation behavior and provenance:
  - `Language: fur`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-07-05`
  - `PO-Revision-Date: 2025-07-06`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - context keys via `msgctxt` (disambiguation)
  - format-marked entries (`#, c-format`) requiring placeholder parity.
- Source references (`#:`) point to originating UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`), enabling traceability.

**Dependencies**
- Depends on gettext/i18n tooling in the GNOME build pipeline (PO -> MO compilation).
- Coupled to upstream source message catalogs generated from GNOME Control Center code and UI templates.
- Runtime dependency is GNOME locale loading for `fur` to render translated strings.

**Integration role**
- Acts as the language layer for GNOME Settings in Friulian.
- Covers both visible UI labels and operational/system messages (errors, auth prompts, security states), so accuracy impacts usability and safety comprehension.

**Risks / issues visible in this chunk**
- Placeholder-sensitive strings (`%s`, `%d`, `%u`, `%1$s`) can break UI/runtime messaging if mismatched.
- This chunk contains at least one suspicious control character artifact (`...tastierestandard`) suggesting encoding/content QA needed.
- The chunk ends mid-string (`"Login;Name;Fingerprint;Avatar;Logo;Face;Password;Parenta`), so review requires chunk 2 for completeness.
- Terminology consistency risk across long catalogs (same concept translated differently in different panels).

**Study notes**
- For validation, prioritize:
  - `msgfmt --check` (format/plural checks),
  - grep for malformed characters,
  - consistency checks for recurring technical terms (security, network, power, login/auth).
- Focus high-impact areas first: authentication, privacy/security warnings, and destructive-action confirmations.
