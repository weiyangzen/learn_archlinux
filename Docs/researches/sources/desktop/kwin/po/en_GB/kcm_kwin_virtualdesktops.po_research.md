# Research: sources/desktop/kwin/po/en_GB/kcm_kwin_virtualdesktops.po

Source group: `group-010993-467ad2c672bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/en_GB/kcm_kwin_effects.po`
- **Purpose:** en_GB localization catalog for the KWin Desktop Effects KCM UI.
- **Important symbols/config:** UI strings tied to `ui/Effect.qml` and `ui/main.qml` (`Configure…`, `Get New…`, filter toggles, unsupported-effects exclusion).
- **Dependencies:** GNU gettext PO flow; KWin QML UI IDs/contexts (`kde-format`, `msgctxt`).
- **Integration role:** Supplies British English wording in System Settings for effect metadata, configuration actions, and filtering.
- **Risks:** Some legacy strings are obsolete (`#~`), so translation maintenance must track current QML usage; PO revision date (2023) is older than POT creation date (2025), suggesting possible drift.
- **Study notes:** Good example of minimal locale delta (notably “License”→“Licence”) and context-tag usage for UI actions/tooltips.

## `sources/desktop/kwin/po/en_GB/kcm_kwin_scripts.po`
- **Purpose:** en_GB strings for KWin Scripts KCM (import/install/remove flows).
- **Important symbols/config:** `module.cpp` messages for import success/failure and uninstall errors; `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KCM backend service responses interpolated via `%1`; file filter `KWin Script (*.kwinscript)`.
- **Integration role:** User-facing text for script package lifecycle operations in KWin settings.
- **Risks:** Error text relies on backend-provided `%1`; unclear/overly technical backend errors can degrade UX.
- **Study notes:** Clear split between backend operational messages (`module.cpp`) and front-end command labels (`main.qml`).

## `sources/desktop/kwin/po/en_GB/kcm_kwin_virtualdesktops.po`
- **Purpose:** en_GB localization for Virtual Desktops KCM.
- **Important symbols/config:** Desktop naming plural form (`Desktop %1`), compositor communication errors, row/layout controls, wraparound navigation, per-screen desktop switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` (state + compositor I/O), `ui/main.qml` controls and tooltips.
- **Integration role:** Localizes both normal desktop-management workflow and conflict/error messaging.
- **Risks:** Contains fuzzy/untranslated entries (e.g., `Cancel rename`, some tooltips/options), so en_GB may fall back to source text inconsistently.
- **Study notes:** Highlights race/conflict handling (“changed outside this settings application”) that matters for concurrent desktop state edits.

## `sources/desktop/kwin/po/en_GB/kcm_kwindecoration.po`
- **Purpose:** en_GB localization for Window Decorations KCM and related CLI helper.
- **Important symbols/config:** Titlebar button names (`buttonsmodel.cpp`), border-size labels (`utils.cpp`), theme application CLI text (`kwin-applywindowdecoration.cpp`), QML actions for button layout and theme management.
- **Dependencies:** Decoration theme metadata, Aurorae theme resolution, KCM QML pages (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`).
- **Integration role:** Covers both interactive settings UI and command-line theme application feedback.
- **Risks:** Multiple fuzzy/new strings, including security/privacy button labels and a likely semantic mismatch (“Successfully applied the pointer theme…” inside window-decoration tool text).
- **Study notes:** Useful file for tracing end-to-end wording across model, UI, and helper binary in one module.

## `sources/desktop/kwin/po/en_GB/kcm_kwinrules.po`
- **Purpose:** en_GB localization for KWin Window Rules editor (matching + property enforcement).
- **Important symbols/config:** Rule match modes (`Unimportant`, `Exact match`, regex), enforcement policies (`Apply initially`, `Force`, etc.), extensive property taxonomy (size/position, arrangement/access, appearance/fixes), import/export UI.
- **Dependencies:** `rulesmodel.cpp`, `optionsmodel.cpp`, `kcmrules.cpp`, QML editors/dialog loaders.
- **Integration role:** Core text layer for advanced per-window behavior automation in KWin.
- **Risks:** High complexity and many long explanatory tooltips increase translation consistency risk; some fuzzy entries (`Window tag`, `Has parent window`, etc.) may be unstable.
- **Study notes:** Strong reference file for KWin’s rule engine semantics and user-facing explanation strategy.

## `sources/desktop/kwin/po/en_GB/kcm_kwintabbox.po`
- **Purpose:** en_GB localization for task switcher (Alt+Tab/tabbox) configuration and preview tooling.
- **Important symbols/config:** Main/Alternative profiles, content filtering (desktops/activities/screens/minimization), shortcut labels, visualization options, delay and display-screen selection, preview app names in `layoutpreview.cpp`.
- **Dependencies:** Qt Designer UI (`main.ui`), preview helper (`layoutpreview.cpp`), shortcut settings backend.
- **Integration role:** Localizes both configuration controls and interactive preview command metadata.
- **Risks:** Many untranslated/fuzzy new strings (delay/screen-selection/preview labels), causing inconsistent locale coverage.
- **Study notes:** Shows migration from “Show Desktop” wording to “Peek at Desktop” in switcher UX.

## `sources/desktop/kwin/po/en_GB/kcm_kwinxwayland.po`
- **Purpose:** en_GB localization for XWayland security/compatibility controls.
- **Important symbols/config:** Policy levels for keystroke listening, mouse-button listening, pointer/keyboard control permissions, and allowed-application management UI.
- **Dependencies:** `ui/main.qml` with rich `@info:usagetip` explanatory copy and risk warnings.
- **Integration role:** Communicates security tradeoffs for legacy X11 app compatibility under Wayland sessions.
- **Risks:** Large set of currently empty/fuzzy translations in safety-critical text can reduce clarity for en_GB users.
- **Study notes:** High-value file for documenting KWin’s user-consent model around input capture and control delegation.

## `sources/desktop/kwin/po/en_GB/kcm_virtualkeyboard.po`
- **Purpose:** en_GB localization for virtual keyboard KCM.
- **Important symbols/config:** Provider choice baseline (`None`, “Do not use any virtual keyboard”) and display policy options (`Never`, touch/tablet/mouse modes).
- **Dependencies:** `kcmvirtualkeyboard.cpp` provider list + `ui/main.qml` selector.
- **Integration role:** Controls when on-screen keyboard is shown and whether any backend is selected.
- **Risks:** Old PO revision (2021) versus newer POT (2026); several new UI strings remain untranslated/fuzzy.
- **Study notes:** Compact module; likely easiest to fully synchronize and use as translation QA baseline.

## `sources/desktop/kwin/po/en_GB/kcmkwincommon.po`
- **Purpose:** Shared en_GB localization for common KWin KCM components (especially effects model/scripted config loader).
- **Important symbols/config:** Effects category headers, generic scripted-config error messages (`metadata.json` presence/validity, widget loading errors).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`; reused by multiple KWin settings modules.
- **Integration role:** Central string pool for cross-module effect categorization and scripted package error reporting.
- **Risks:** At least one untranslated runtime error (`Error loading widget from %1: %2`), which can surface directly during config failures.
- **Study notes:** Key file to inspect when multiple KCMs show identical category or package-loading terminology.

## `sources/desktop/kwin/po/en_GB/kcmkwinscreenedges.po`
- **Purpose:** en_GB localization for screen-edge/corner and touch-edge action configuration.
- **Important symbols/config:** Action enum labels (`No Action`, `Overview`, `Grid`, Present Windows variants), edge-trigger behavior controls (activation delay, reactivation delay, corner/edge barriers, desktop switching modes).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; integrates with gesture and pointer edge handlers.
- **Integration role:** Provides wording for assigning and tuning edge-triggered workspace/window-management actions.
- **Risks:** Several fuzzy updates (“cursor”→“pointer” terminology) may leave mixed terminology across UI.
- **Study notes:** Useful for mapping feature parity between mouse-edge and touch-swipe trigger paths.

## `sources/desktop/kwin/po/en_GB/kcmkwm.po`
- **Purpose:** en_GB localization for broad KWin window behavior settings (focus, titlebar/window actions, movement/snap, advanced, PiP).
- **Important symbols/config:** Extensive action matrices in `actions.ui`/`mouse.ui`; focus policies and stealing prevention (`focus.ui`); placement and desktop activation policy (`advanced.ui`); snap zones (`moving.ui`); PiP corner/margin (`pip.ui`); descriptive policy text in `windows.cpp`.
- **Dependencies:** Multiple UI forms and `main.cpp` tab wiring; tightly tied to KWin core behavior options.
- **Integration role:** Primary localization surface for classic window-management policy controls.
- **Risks:** Very large and historically layered file with fuzzy entries; high chance of stale strings and terminology inconsistencies as options evolve.
- **Study notes:** Best source in this group for understanding KWin’s user-facing policy model and legacy-to-modern setting evolution.

