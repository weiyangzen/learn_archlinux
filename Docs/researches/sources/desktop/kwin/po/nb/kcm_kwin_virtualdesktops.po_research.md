# Research: sources/desktop/kwin/po/nb/kcm_kwin_virtualdesktops.po

Source group: `group-011085-5653c9764ed1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/nb/kcm_kwin_effects.po`
- **Purpose:** Norwegian Bokmål localization for the KWin Effects KCM (effect list/config/filter UI).
- **Important symbols/config:** Header metadata (`Language: nb`, plural rule `n != 1`, Lokalize generator); strings tied to `ui/Effect.qml` and `ui/main.qml` (`Configure…`, `Get New…`, unsupported-effect filter).
- **Dependencies:** KDE i18n pipeline (`kde-format`), QML UI ids/placeholders (`%1`, `%2`).
- **Integration role:** Supplies translated UI labels/tooltips in System Settings for desktop effects management.
- **Risks:** Ellipsis and punctuation consistency; dynamic placeholder ordering (`Author/License`) must stay exact.

## `sources/desktop/kwin/po/nb/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM (install/import/delete scripts).
- **Important symbols/config:** `module.cpp` import/uninstall success/error messages; `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KPackage/script installer flow (`*.kwinscript`), runtime error text insertion (`%1`).
- **Integration role:** User-facing translation for script lifecycle operations in KWin settings.
- **Risks:** Error-message placeholder context must remain intact; destructive action labels must remain unambiguous.

## `sources/desktop/kwin/po/nb/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (desktop count/layout/behavior options).
- **Important symbols/config:** Strings from `desktopsmodel.cpp` and `ui/main.qml`; compositor error messages; options like wrapping, per-screen switching, animation/OSD.
- **Dependencies:** Compositor communication status text; pluralized desktop naming (`Desktop %1`).
- **Integration role:** Translates configuration and conflict warnings when desktops changed externally.
- **Risks:** Contains `fuzzy` entries and some empty translations (`Cancel rename`, `Switch desktops independently...`) indicating partial localization.

## `sources/desktop/kwin/po/nb/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM and related CLI helper text.
- **Important symbols/config:** Button role names (`buttonsmodel.cpp`), titlebar config strings, border-size labels, `kwin-applywindowdecoration.cpp` CLI/help/error messages.
- **Dependencies:** QML KCM UI + command-line utility output; dynamic placeholders (`%1`, `%2`) for theme names.
- **Integration role:** Covers both GUI customization and terminal feedback when applying decoration themes.
- **Risks:** Multiple untranslated/fuzzy entries, including new privacy button text (“Hide from screenshots…”); one likely semantic mismatch (`pointer theme` in a window-decoration tool string).

## `sources/desktop/kwin/po/nb/kcm_kwinrules.po`
- **Purpose:** Localization for per-window/per-application rules editor KCM.
- **Important symbols/config:** Extensive option taxonomy in `optionsmodel.cpp`/`rulesmodel.cpp`; rule modes (`Apply initially`, `Force`, etc.); import/export/editor UI in QML.
- **Dependencies:** Rule engine schema mirrored in UI strings; heavy use of contextual tooltips (`kde-kuit-format`) and placeholders.
- **Integration role:** Central translated surface for advanced window behavior policy authoring.
- **Risks:** Very high translation-safety sensitivity (many similar terms, rule-type semantics); some fuzzy/new fields (`Window tag`, `Has parent window`) may be inconsistent.

## `sources/desktop/kwin/po/nb/kcm_kwintabbox.po`
- **Purpose:** Localization for Task Switcher (Alt+Tab/tabbox) configuration and preview utility.
- **Important symbols/config:** `layoutpreview.cpp` CLI options and sample app names; `main.ui` filtering/sorting/shortcut/visualization controls; show-screen target options.
- **Dependencies:** Tabbox effect modules, shortcut settings, QML switcher preview files.
- **Integration role:** Translates both settings UI and preview/demo labels for switcher styles.
- **Risks:** Several untranslated/fuzzy strings around newer “Peek at Desktop”, delay/show-screen options.

## `sources/desktop/kwin/po/nb/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11 app support/security policy under XWayland.
- **Important symbols/config:** Security-tier radio options for keystroke/mouse listening and pointer/keyboard control permissions; allowed-app management UI.
- **Dependencies:** XWayland compatibility subsystem and app-permission prompts/list.
- **Integration role:** Communicates security-vs-compatibility tradeoffs to users in System Settings.
- **Risks:** Large portion currently untranslated/fuzzy, especially critical warning/explanation text; this is high-impact security UX.

## `sources/desktop/kwin/po/nb/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM.
- **Important symbols/config:** Provider selection (`None`, “Do not use...”) and trigger policy (`Never`, touch/tablet/mouse modes).
- **Dependencies:** Input-method integration started by KWin session.
- **Integration role:** Translates core selector labels and visibility behavior choices.
- **Risks:** Selector label marked fuzzy; multiple new mode labels untranslated.

## `sources/desktop/kwin/po/nb/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (effect categories + scripted config errors).
- **Important symbols/config:** Effect category names (`Accessibility`, `Window Management`, etc.); `genericscriptedconfig.cpp` metadata/file-load error strings.
- **Dependencies:** Shared models used by multiple KWin KCM pages/effect managers.
- **Integration role:** Provides common terminology baseline across KWin settings modules.
- **Risks:** At least one untranslated runtime error (`Error loading widget...`) visible across modules.

## `sources/desktop/kwin/po/nb/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edges and touch-edge gesture action configuration.
- **Important symbols/config:** Edge actions (`Peek at Desktop`, `Overview`, window switching toggles), quick tile/maximize behavior, activation delays/barriers.
- **Dependencies:** Edge-action dispatcher (`main.cpp`, `touch.cpp`) + Qt Designer UIs (`main.ui`, `touch.ui`).
- **Integration role:** User-facing control surface for mouse/touch edge-triggered behaviors.
- **Risks:** Some fuzzy wording updates (cursor→pointer terminology) and untranslated nuance could confuse multi-screen barrier behavior.

## `sources/desktop/kwin/po/nb/kcmkwm.po`
- **Purpose:** Localization for classic KWin window behavior KCM (focus, mouse/titlebar actions, movement, advanced, PiP).
- **Important symbols/config:** Extensive action mapping strings in `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; tab names from `main.cpp`.
- **Dependencies:** KWin core focus/placement policy settings exposed through KConfig-backed UI.
- **Integration role:** Primary translation layer for low-level window-management ergonomics.
- **Risks:** Very dense option matrix increases inconsistency risk; some new strings untranslated/fuzzy (PiP corner/margin, “Window menu”).

## `sources/desktop/kwin/po/nb/kwin.po`
- **Purpose:** Main KWin runtime localization (compositor/core/backend messages, plugins, actions, debug console, helpers, rule schema labels).
- **Important symbols/config:** Massive coverage across Wayland/X11 backends, ICC/profile errors, input/debug events, plugin config UIs, user actions, virtual desktops, rule `.kcfg` labels.
- **Dependencies:** Nearly all KWin subsystems (core, plugins, helpers, dbus/wayland integrations, QML UIs).
- **Integration role:** Canonical Norwegian translation for runtime notifications, diagnostics, shortcuts/actions, and effect/plugin configuration.
- **Risks:** Highest blast radius file; contains many fuzzy/untranslated newer strings (security prompts, tablet/hold gestures, output management validation, new window-menu wording). Placeholder and terminology drift could cause misleading diagnostics.

### Cross-file study notes
- Prioritize review of **fuzzy/untranslated** entries in security/privacy-sensitive modules: `kcm_kwinxwayland.po`, `kcm_kwindecoration.po`, `kcm_kwinrules.po`, and `kwin.po`.
- Validate **placeholder fidelity** (`%1`, `%2`, plurals) against source contexts before merge.
- Check terminology consistency for recent wording migrations (`cursor`→`pointer`, `Show Desktop`→`Peek at Desktop`, “window menu” naming).

