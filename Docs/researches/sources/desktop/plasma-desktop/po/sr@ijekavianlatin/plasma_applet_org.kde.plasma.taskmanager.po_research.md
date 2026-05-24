# Research: sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012294-c22948ce80de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Serbian (ijekavian latin) localization catalog for Plasma Task Manager UI, menus, tooltips, accessibility labels, and config pages.
- **Important symbols/config:** PO header (`Plural-Forms` with 4 forms, `X-Text-Markup: kde4`), many `msgctxt`-scoped entries, plural pairs (`msgid_plural`), and numerous `#, fuzzy` flags.
- **Dependencies:** Tied to upstream C++/QML callsites (`backend.cpp`, `qml/*.qml`) and KDE i18n/gettext extraction workflow.
- **Integration role:** Supplies runtime strings for task buttons, grouped-task behavior, context menus, audio controls, recent files/places/actions, and configuration UX.
- **Risks:** Large translation drift: POT is 2026 while PO revision is 2017; many empty `msgstr` and fuzzy carry-overs from older strings; potential mixed-language UI and context mismatches.
- **Study notes:** Prioritize fuzzy/empty entries in new features (audio controls, task width/layout options, recent places/downloads, accessibility text). Verify plural forms and accelerator markers after updates.

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** Localization for the Trash plasmoid status text and context menu actions.
- **Important symbols/config:** State/action disambiguation via contexts (`@info:status`, `@action:inmenu`), singular/plural item count entry.
- **Dependencies:** `main.qml` string keys; KDE gettext pipeline.
- **Integration role:** Controls displayed trash state (“Emptying…”, item counts) and menu actions (“Open”, “Empty”, settings).
- **Risks:** PO revision (2016) lags POT (2025); several fuzzy flags may blur action-vs-state wording, important for UX clarity.
- **Study notes:** Validate imperative verb translations for menu actions separately from status adjectives; check ellipsis normalization (`…` vs `...`).

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.windowlist.po)
- **Purpose:** Localization for Window List widget configuration and empty-state UI.
- **Important symbols/config:** Rich config labels for filtering/sorting/open-on-hover behavior; pluralized millisecond suffix entries.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml` in the windowlist applet.
- **Integration role:** Drives localized preferences for window list behavior (scope filters, sort mode, active app display mode).
- **Risks:** Many untranslated (`msgstr ""`) entries; users likely see fallback English in settings-heavy surfaces.
- **Study notes:** Focus translation on sort/filter options and accessibility/usagetip strings, since these directly affect discoverability of behavior.

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_runner_kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_runner_kwin.po)
- **Purpose:** Localization for KRunner plugin that opens KWin debug console.
- **Important symbols/config:** Two core messages: command label and description.
- **Dependencies:** `kwin-runner.cpp`; KRunner plugin metadata/action exposure.
- **Integration role:** Provides localized command text shown in runner results/help.
- **Risks:** Minimal surface, low risk; PO revision older than POT but no obvious untranslated entries in snippet.
- **Study notes:** Confirm wording consistency with other KWin/console terminology in Serbian locale.

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_runner_plasma-desktop.po)
- **Purpose:** Localization for Plasma desktop/KWin interactive-console KRunner commands.
- **Important symbols/config:** Keyword entries (`msgctxt "Note this is a KRunner keyword"`) including parameterized forms (`:q:`), plus action descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner keyword matching behavior.
- **Integration role:** Determines which localized trigger phrases users can type to launch desktop/wm consoles.
- **Risks:** Keyword translations are behavior-critical; changes can break discoverability if not aligned with expected localized commands/documentation.
- **Study notes:** Treat keyword strings as functional interface, not only UI copy; test runner matching after any edits.

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_shell_org.kde.plasma.desktop.po)
- **Purpose:** Broad localization catalog for Plasma shell desktop surfaces: activity manager, widget explorer, panel config, containment config, lock screen, edit mode.
- **Important symbols/config:** Very high `msgctxt` usage for accessibility/tooltips/actions; many plurals and UI-state strings; header shows PO revision 2017 vs POT 2026.
- **Dependencies:** Extensive QML tree (`contents/.../*.qml`) across shell modules.
- **Integration role:** Core locale layer for desktop shell UX, including panel behavior, widget management, lockscreen controls, and configuration dialogs.
- **Risks:** Significant stale/fuzzy/untranslated backlog on high-visibility flows (panel settings, lock screen, widget explorer, accessibility labels); likely mixed-language UX and possible semantic ambiguity in safety-sensitive actions (delete/remove/exit).
- **Study notes:** Triage by user impact: lockscreen and panel configuration first, then widget explorer and accessibility-only labels. Keep context-sensitive translations strict (`@action`, `@info`, `@title` distinctions).

### [sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasmaactivitymanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasmaactivitymanager.po)
- **Purpose:** Localization for activity recency labels and activity switcher actions.
- **Important symbols/config:** Time-relative pluralized strings (months/days/hours/minutes) and switcher action labels.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`; activity manager sorting/switching UI.
- **Integration role:** Provides human-readable recency buckets and navigation action text in activity workflows.
- **Risks:** Smaller scope, mostly translated; main risk is temporal grammar correctness across plural forms.
- **Study notes:** Validate plural categories against Serbian rules already declared in header; test edge values (`1`, `2-4`, `11`, etc.) for correct inflection.

