# Research: sources/desktop/mutter/po/en_GB.po

Source group: `group-011589-128d490b9cdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/en_GB.po`
- **Purpose:** British English localization catalog for Mutter UI, keybinding labels, GSettings descriptions, MDK UI text, and runtime diagnostics.
- **Important symbols/configuration:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`), `Language: en_GB`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `msgctxt` usage for ambiguous `%s %s` monitor-name formats, and `c-format` placeholders (`%d`, `%s`, `%i`).
- **Dependencies:** Gettext toolchain and GNOME i18n flow; references map to Mutter source/schema/UI files (`data/*.xml`, `*.gschema.xml.in`, `mdk/*.ui`, `src/*`).
- **Integration role:** Feeds translated strings into runtime UI and settings surfaces while preserving placeholders and keyboard mnemonic markers (`_Input`, etc.).
- **Risks:** Placeholder or mnemonic mismatches can break formatting or shortcuts; terminology drift vs upstream English could create UX inconsistency even in en_GB.
- **Study notes:** Good file to trace feature surface area (Wayland/Xwayland options, workspace/window actions, MDK tooling, compositor CLI flags) via referenced source locations.

## `sources/desktop/mutter/po/eo.po`
- **Purpose:** Esperanto localization for the same Mutter domains (navigation, system/window controls, schemas, MDK, runtime messages).
- **Important symbols/configuration:** Same gettext structure as other locales; includes `msgctxt`/`c-format` entries and schema-heavy long-form explanatory translations.
- **Dependencies:** Same gettext and GNOME localization pipeline; tightly coupled to source `msgid` churn in schema descriptions.
- **Integration role:** Provides user-facing Esperanto in compositor UI paths and configuration help text.
- **Risks:**  
  - `PO-Revision-Date` (`2026-02-26`) is earlier than `POT-Creation-Date` (`2026-03-10`), indicating potential unsynced template merge state.  
  - The “Enable experimental features” translation contains extra feature keywords not present in shown `msgid`, suggesting semantic drift/stale carryover risk.  
  - Some apparent wording/typo quality issues (example: “Motri version”).
- **Study notes:** Prioritize `msgfmt --check`/gettext QA and targeted review of long schema paragraphs where drift is most likely.

## `sources/desktop/mutter/po/es.po`
- **Purpose:** Spanish (Spain) localization for Mutter, spanning active UI strings plus a large legacy/obsolete tail.
- **Important symbols/configuration:** `Language: es_ES`, plural rule `n != 1`; active entries include `c-format`, mnemonic underscores, and schema/help strings. File also contains many `#~` obsolete and `#, fuzzy` old translations.
- **Dependencies:** Gettext lifecycle with merge history from Metacity/Mutter; obsolete entries come from historic templates and are ignored at runtime.
- **Integration role:** Active (non-`#~`) strings localize current Mutter UX; obsolete section mainly preserves translator history/context.
- **Risks:**  
  - Very large obsolete/fuzzy block increases maintenance noise and review burden.  
  - Potential normalization/encoding inconsistencies in accented text can complicate diffs/search.  
  - Minor quality issues in active strings (grammar/typos in a few messages) may leak to UI.
- **Study notes:** Separate analysis of active vs obsolete entries is essential; cleanup policy for stale `#~` content could improve maintainability without runtime impact.

