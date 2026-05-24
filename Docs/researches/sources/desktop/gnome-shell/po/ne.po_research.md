# Research: sources/desktop/gnome-shell/po/ne.po

Source group: `group-010281-0b22896b0ae6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/nb.po`

- **Purpose**: Norwegian Bokmål localization catalog for GNOME Shell core, login UI (GDM), quick settings, notifications, screenshots/screencasts, accessibility, networking, power/session dialogs, plus `extensions-app`, `extensions-tool`, and `gvc` subprojects.
- **Important symbols/configuration**: Standard gettext PO structure with `msgid/msgstr`, contextual keys via `msgctxt`, pluralized entries via `msgid_plural` + `msgstr[0/1]`, and format flags like `javascript-format`, `c-format`, `no-c-format`. Header shows active maintenance (`PO-Revision-Date: 2026-04-17`) and `Plural-Forms: nplurals=2; plural=(n != 1);`.
- **Dependencies**: Consumes source strings from GNOME Shell XML schemas/keybindings (`data/*.xml`, `org.gnome.shell.gschema.xml.in`), JS UI modules (`js/ui/*`, `js/misc/*`, `js/gdm/*`), C components (`src/*`), and extension tooling subprojects. Runtime dependency chain is gettext + GNOME Shell locale loading.
- **Integration role**: This file is the nb locale layer mapping stable internal string keys to user-facing text across shell, lock/login, and extension-management surfaces. It must stay synchronized with POT updates to avoid untranslated/fallback English UI.
- **Risks**:  
  - Translation correctness drift in a large catalog (example risk visible: `Screen brightness down` translated as “Lysstyrke opp”).  
  - Placeholder safety risk across `%s/%d`, plural forms, and punctuation variants.  
  - Terminology consistency risk across modules (e.g., “Dash/Hylle”, “Quick Settings/Kontrollsenter”) when multiple translators touch different domains.
- **Study notes**:  
  - References show broad coverage and recent GNOME features (screen-time limits, break manager, power profiles, background apps).  
  - Presence of translator comments and formatting flags indicates this file is used in both UI copy and formatted runtime messages; QA should include `msgfmt --check-format`.

## `sources/desktop/gnome-shell/po/ne.po`

- **Purpose**: Nepali localization catalog for GNOME Shell and related subprojects, serving the same functional surface as other locale files but for `ne`.
- **Important symbols/configuration**: Same PO primitives (`msgid/msgstr`, `msgctxt`, plural blocks, format flags). Header indicates older sync point (`POT-Creation-Date: 2022-09-17`, `PO-Revision-Date: 2022-09-19`) with `nplurals=2`.
- **Dependencies**: Bound to GNOME Shell’s extracted strings from JS/C/XML schema sources and extension tooling. Build/runtime behavior depends on gettext compilation and string key matching.
- **Integration role**: Provides localized UX for Nepali users across shell/session/network/power/extension workflows, but currently appears to track an older source snapshot.
- **Risks**:  
  - **Version drift**: older POT baseline likely misses newer GNOME Shell strings/features present in current sources.  
  - **Fallback risk**: missing/new keys will appear in English, causing mixed-language UX.  
  - **Quality debt**: includes many obsolete `#~` entries and some inconsistent terminology/transliteration, suggesting incomplete refresh.  
  - **Format risk**: large number of formatted messages (`%s/%d`) requires strict placeholder validation during refresh.
- **Study notes**:  
  - File reflects older architecture references (e.g., older string sets and paths), useful for historical comparison but not current completeness.  
  - Prioritize rebase against latest POT, prune obsolete entries, and run automated format/plural checks before shipping.

