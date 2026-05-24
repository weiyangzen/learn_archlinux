## CHUNK Notes — `sources/desktop/gnome-control-center/po/lt.po` (bytes 0–262144)

- **Purpose**: Lithuanian (`Language: lt`) gettext catalog for GNOME Control Center UI text. It localizes labels, dialogs, errors, tooltips, desktop metadata keywords, and permission/security wording across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- **Chunk Scope**: This is a **partial file view** (chunk 1 of 2). It contains header metadata plus a large body of `msgid`/`msgstr` pairs and source references; it ends mid-entry (`cc-user-page.c`), so full-file completeness cannot be assessed here.

- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language-Team`, encoding UTF-8.
  - `Plural-Forms: nplurals=3; ...` is critical for Lithuanian plural logic; many entries use `msgid_plural` with `msgstr[0..2]`.
  - Context-sensitive keys via `msgctxt` (e.g., `Calibration quality`, `Wifi security`, `Power profile`) prevent collisions of same English source text in different UI contexts.
  - Many strings include formatting/markup constraints: `%s`, `%d`, `%u`, `%1$s`, `%2$s`, `<b>...</b>`, `<a href=...>`, escaped entities (`&amp;`), and mnemonic underscores (`_Cancel`, `_Apply`).

- **Dependencies**:
  - Consumes source extraction output from `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in`, and policy files.
  - Runtime dependency on GNOME i18n/gettext loading for locale `lt`.
  - Build/QA dependency on gettext tools (`msgfmt`/merge/update flow) to validate placeholders, plural indices, and syntax.

- **Integration role**:
  - Acts as the locale layer between upstream GNOME Control Center code and Lithuanian users.
  - Cross-panel consistency is important because shared terms recur globally (`Disabled`, `Settings`, `Unknown`, etc.) and affect discoverability/search keywords in `.desktop` metadata.
  - Supports accessibility/usability by localizing onboarding/help/error messaging across system-critical flows (network auth, firmware security, remote desktop, user account management).

- **Risks observed in this chunk**:
  - **Placeholder/markup breakage risk**: Incorrect `%` specifiers, HTML tags, or entity handling can cause runtime format errors or broken UI text.
  - **Mnemonic collision risk**: Underscore accelerators may conflict within the same dialog in translation.
  - **Terminology drift risk**: Same concepts appear with variants; inconsistency can confuse users.
  - **Quality drift risk**: Large catalog size and many contributors over years increase chance of typos/grammar issues.
  - **Partial-view risk**: Since this is chunked, duplicate/conflicting entries later in file cannot be verified yet.

- **Study notes / follow-up checks**:
  - Run strict validation on the full file: placeholder parity, plural completeness, and syntax checks.
  - Review accelerator uniqueness per dialog-heavy sections (Network, Users, Privacy, Printers).
  - Do a terminology pass for high-impact domains (security/privacy/power/network) to keep consistent Lithuanian phrasing.
  - After chunk 2 review, reconcile any repeated msgids and confirm no regressions introduced near file end.
