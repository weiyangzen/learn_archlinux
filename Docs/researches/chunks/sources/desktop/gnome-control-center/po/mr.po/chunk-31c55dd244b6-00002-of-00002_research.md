## `sources/desktop/gnome-control-center/po/mr.po` (chunk `31c55dd244b6-00002-of-00002`)

**Purpose**
- Marathi (`mr`) gettext catalog content for GNOME Control Center UI strings.
- This chunk is dominated by **obsolete entries** (`#~`), i.e., historical translations kept in the PO file but not active for current message extraction.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string to Marathi translation mapping.
- `msgctxt`: disambiguation context (for example rotation/contrast/password strength variants).
- `msgid_plural` + `msgstr[0]` / `msgstr[1]`: plural handling.
- Format placeholders and tokens appear throughout (`%s`, `%d`, `%u`, `%a %R`, `%l:%M %p`) and must stay structurally correct.
- Mnemonic/accelerator markers (`_`) are embedded in many UI labels and need uniqueness/valid placement per dialog.
- Initial `��...` indicates possible encoding/chunk-boundary artifact in this excerpt view.

**Dependencies**
- GNU gettext PO semantics/tooling (parser, merge/update, compile pipeline for locale resources).
- Upstream GNOME string extraction workflow (the file is data consumed by localization build steps, not executable logic).

**Integration role**
- Supplies localized UI text across many control-center domains (display, network, power, users, accessibility, themes, keyboard/mouse, proxy, etc.).
- Because entries here are mostly `#~`, they mainly serve as translator history/reference; active runtime localization depends on non-obsolete entries elsewhere in the same PO.

**Risks**
- Placeholder drift risk: incorrect `%` specifiers or order can break runtime formatting.
- Accelerator conflicts: duplicated `_` mnemonics may degrade keyboard navigation.
- Obsolete-heavy sections can hide stale/incorrect terminology and increase maintenance noise.
- Potential encoding issues (as seen at chunk start) can corrupt display if present in actual file bytes.

**Study notes**
- When reviewing this file, separate active entries from `#~` first; prioritize active untranslated/fuzzy keys.
- Validate format strings and plural forms with gettext QA (`msgfmt --check*` style checks).
- If modernizing translations, cross-check terminology consistency across repeated domains (e.g., “System Settings”, “Display”, “Accessibility”, “Proxy”).
