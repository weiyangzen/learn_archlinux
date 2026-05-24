# Research: sources/desktop/kwin/po/da/kcm_kwin_virtualdesktops.po

Source group: `group-010978-f87b93eacfa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/da/kcm_kwin_effects.po`
- **Purpose:** Danish localization for the KWin Desktop Effects KCM (effect list, filter UI, configure/get-new actions).
- **Important symbols/config:** Standard PO header (`Plural-Forms`, `POT-Creation-Date`, `X-Generator`), active strings from `ui/Effect.qml` and `ui/main.qml`, plus obsolete legacy entries (`#~`).
- **Dependencies:** KDE i18n/gettext pipeline, KCM QML files that emit these msgids.
- **Integration role:** Runtime UI text for effects settings in System Settings; built into compiled translation catalogs.
- **Risks:** Obsolete strings can hide drift history; current active strings look mostly complete.
- **Study notes:** Cross-check with current `ui/main.qml` to ensure filter wording (“unsupported effects”) still matches behavior.

## FILE: `sources/desktop/kwin/po/da/kcm_kwin_scripts.po`
- **Purpose:** Danish strings for KWin Scripts KCM (install/import/delete/get-new flows).
- **Important symbols/config:** Import workflow strings in `module.cpp` (success/failure placeholders `%1`), UI actions in `ui/main.qml`.
- **Dependencies:** Script install service error messages passed through `%1`; KCM UI actions.
- **Integration role:** User-facing text for managing `.kwinscript` packages.
- **Risks:** `Delete…` translated as `Sket…` appears incorrect; could reduce UX clarity. Mixed ellipsis style (`...` vs `…`).
- **Study notes:** Verify translator QA for action verbs and destructive action wording consistency.

## FILE: `sources/desktop/kwin/po/da/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for virtual desktop management KCM (rows, add/remove/rename, switching options).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error paths (`desktopsmodel.cpp`), many UI options in `ui/main.qml`.
- **Dependencies:** Desktops model/backend (compositor interaction), QML controls, KDE plural rules.
- **Integration role:** Controls labels, warnings, and options for desktop layout/switch behavior.
- **Risks:** Several `#, fuzzy` entries and empty translation (`Cancel rename`), so some UI may fall back to source language.
- **Study notes:** Prioritize fuzzy/empty entries around rename workflow and per-screen switching option.

## FILE: `sources/desktop/kwin/po/da/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM and `kwin-applywindowdecoration` CLI helper.
- **Important symbols/config:** Titlebar button names (`buttonsmodel.cpp`), border sizes (`utils.cpp`), theme apply/list/error messages, new privacy button strings.
- **Dependencies:** Declarative plugin models, QML settings pages, CLI argument/help text.
- **Integration role:** Covers both GUI configuration and command-line feedback for decoration theme changes.
- **Risks:** Multiple untranslated empty strings (notably new “Hide from screenshots…” related items). Fuzzy entries remain. One msgid mentions “pointer theme” in this module context, worth upstream sanity check.
- **Study notes:** Audit all privacy-button-related strings first; they are new and UX-critical.

## FILE: `sources/desktop/kwin/po/da/kcm_kwinrules.po`
- **Purpose:** Localization for KWin window rules editor (matching criteria, property policies, import/export, detection).
- **Important symbols/config:** Extensive rule/property taxonomy from `rulesmodel.cpp` and policy semantics from `optionsmodel.cpp`; many tooltip-rich `kde-kuit-format` entries.
- **Dependencies:** Rules model logic, editor QML, file dialogs for `.kwinrule`, KUIT markup rendering.
- **Integration role:** Primary text layer for advanced per-window/app behavior control.
- **Risks:** High: multiple fuzzy/new entries, empty translations (e.g., “Match”), and at least one truncated translation (`Ignore global shortcuts` tooltip: `Brug denne `). Several wording anomalies (“Add New…” translated as “Få nye…”).
- **Study notes:** Highest-priority QA target in this group due breadth and security/usability implications of misunderstood rule semantics.

## FILE: `sources/desktop/kwin/po/da/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) settings, preview utility, filters, and shortcuts.
- **Important symbols/config:** Layout preview CLI strings (`layoutpreview.cpp`), settings tabs (`Main`/`Alternative`), `.ui` options for filtering/sorting/visualization and delays.
- **Dependencies:** Tabbox backend, desktop effects integration, shortcut settings.
- **Integration role:** Defines user text for switcher behavior and style configuration.
- **Risks:** Many new entries are untranslated (`msgstr ""`), including delay/screen target/preview descriptions; partial fuzzies.
- **Study notes:** Focus on untranslated operational settings first (delay/show-screen/preview) because they affect discoverability.

## FILE: `sources/desktop/kwin/po/da/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy UI (keystroke listening, mouse buttons, remote control permissions).
- **Important symbols/config:** Security-tier radio options and warning `@info:usagetip` texts in `ui/main.qml`.
- **Dependencies:** XWayland permission model, allowed-app list UI.
- **Integration role:** Communicates high-stakes security tradeoffs to users.
- **Risks:** Large number of untranslated strings, including core warnings about password/keylogging/control takeover; this is high impact.
- **Study notes:** Treat as priority localization gap due direct security messaging.

## FILE: `sources/desktop/kwin/po/da/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM.
- **Important symbols/config:** Backend option “None”/“Do not use any virtual keyboard” plus UI selector modes in `ui/main.qml`.
- **Dependencies:** Virtual keyboard backend selection and show-policy options.
- **Integration role:** Minimal but user-visible input method policy text.
- **Risks:** New mode strings are untranslated; selector label marked fuzzy and semantically shifted.
- **Study notes:** Validate terminology consistency with broader Plasma input settings.

## FILE: `sources/desktop/kwin/po/da/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (effect categories, generic scripted config errors).
- **Important symbols/config:** Effect category labels in `effectsmodel.cpp`; package metadata/file existence errors in `genericscriptedconfig.cpp`.
- **Dependencies:** Shared models used across multiple KWin modules.
- **Integration role:** Central vocabulary reused by multiple KCMs and effect UIs.
- **Risks:** One active error string untranslated (`Error loading widget from %1: %2`), which can surface in failure paths.
- **Study notes:** Check shared catalog completeness first since gaps propagate across modules.

## FILE: `sources/desktop/kwin/po/da/kcmkwinscreenedges.po`
- **Purpose:** Localization for active screen edges/corners and touch edge actions.
- **Important symbols/config:** Action enumeration in `main.cpp`/`touch.cpp`; timing/barrier/tiling controls in `main.ui`; touch guidance in `touch.ui`.
- **Dependencies:** Edge-action engine, gesture handling, multi-screen barrier logic.
- **Integration role:** Labels and help text for edge-triggered actions and ergonomics settings.
- **Risks:** A few fuzzy strings after “cursor”→“pointer” terminology updates; otherwise coverage is relatively strong.
- **Study notes:** Confirm wording consistency between mouse and touch edge descriptions.

## FILE: `sources/desktop/kwin/po/da/kcmkwm.po`
- **Purpose:** Large localization catalog for KWin window behavior KCM (focus, titlebar/window actions, movement/snapping, advanced policies, PiP options).
- **Important symbols/config:** Multi-tab UI coverage (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), explanatory policy text in `windows.cpp`, module tab names in `main.cpp`.
- **Dependencies:** KWin behavior configuration backend, Qt `.ui` forms, policy enums.
- **Integration role:** Main user-facing text for core window-management behavior.
- **Risks:** Header appears malformed with stray `"00\n"` line in metadata block; possible tooling/parsing concern. Some newer strings (notably PiP-related) are untranslated; occasional fuzzy labels.
- **Study notes:** Validate PO header integrity and run msgfmt/lint checks before downstream packaging.

