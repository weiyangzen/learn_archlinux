# Research: sources/desktop/gnome-shell/po/hr.po

Source group: `group-010268-464f7954805c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/hi.po`

- **Purpose:** Hindi (`hi`) gettext catalog for GNOME Shell and related subprojects (Shell UI, GDM/login, extensions app/tool, portal helper, mixer control). It maps English `msgid` UI strings to Hindi `msgstr`.
- **Important symbols/configuration:** Header defines locale metadata and build behavior: `Language: hi`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `POT-Creation-Date: 2024-07-26`, `PO-Revision-Date: 2024-07-27`. Uses `msgctxt` for disambiguation and `msgid_plural`/indexed `msgstr[]` for plural forms. Source references (`#:`) tie each string to XML schema, JS, C, and subproject files.
- **Dependencies:** Standard gettext PO toolchain, GNOME Shell string extraction from `data/*.xml`, `data/*.gschema.xml.in`, `js/ui/*`, `js/gdm/*`, `src/*`, and `subprojects/extensions-*`/`subprojects/gvc`.
- **Integration role:** Provides runtime localization for Hindi sessions across shell surfaces: keybindings, notifications, lock/login flows, networking/auth prompts, screenshot/screencast UI, power/session dialogs, extensions management, and CLI/tool messages.
- **Risks:**  
  - Format-token safety (`%s`, `%d`, `%H∶%M`, no-c-format blocks) must remain exact.  
  - Plural handling is simple (2-form); incorrect index use can break grammar.  
  - Terminology consistency varies (borrowed transliterations vs native terms), which can affect UX coherence.  
  - Because this file tracks many modules, upstream string churn can leave stale/partial translations.
- **Study notes:** This catalog appears relatively current (mid-2024) and includes newer GNOME Shell areas (quick settings, background apps, updated extensions app/tool flows). Translator comments highlight known lexical compromises and domain-specific ambiguities.

## `sources/desktop/gnome-shell/po/hr.po`

- **Purpose:** Croatian (`hr`) gettext catalog for GNOME Shell and bundled subcomponents; same role as `hi.po` for Croatian UI text.
- **Important symbols/configuration:** Header sets `Language: hr`, `Plural-Forms: nplurals=3; ...`, `POT-Creation-Date: 2022-09-14`, `PO-Revision-Date: 2022-09-15`. Uses `msgctxt`, plural blocks with three forms, and source refs to JS/C/XML/schema locations.
- **Dependencies:** Same gettext + GNOME extraction pipeline; references include shell JS/C, extension app/tool, and gvc mixer strings.
- **Integration role:** Supplies Croatian text for shell interactions, session/power dialogs, networking/security prompts, accessibility labels, extension lifecycle actions, and command-line extension tooling.
- **Risks:**  
  - Older template baseline (2022) suggests likely coverage drift vs newer upstream strings.  
  - `#~` obsolete entries indicate historical string churn; some UI areas may be lagging current codepaths.  
  - 3-form plural logic is more error-prone if translators/editors mismatch grammatical cases.  
  - Placeholder and punctuation fidelity remains critical for runtime formatting and UI polish.
- **Study notes:** Compared with `hi.po`, this file reflects an earlier GNOME Shell snapshot (older source line mapping and legacy/obsolete messages). Useful as a version-drift indicator when auditing localization completeness across locales.

