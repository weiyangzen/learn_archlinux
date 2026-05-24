# Research: sources/desktop/kwin/po/lv/kcm_kwin_virtualdesktops.po

Source group: `group-011073-a5cdb7762dc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/lv/kcm_animations.po`
- **Purpose:** Latvian localization for KWin’s Animations KCM (global animation speed + per-animation toggles/config buttons).
- **Important symbols/config:** `msgctxt` usage is strong (`@info:tooltip`, `Animation speed`, `@label:listbox`), and plural rule is Latvian 3-form.
- **Dependencies:** Strings map to `ui/main.qml` and `ui/AnimationComboBox.qml`; rendered through KDE i18n in QML.
- **Integration role:** User-facing labels/tooltips for animation controls, including GTK compatibility warning.
- **Risks/study notes:** Mostly complete; watch consistency of imperative tone (“Configure…/Pielāgot…”) across modules.

## `sources/desktop/kwin/po/lv/kcm_kwin_effects.po`
- **Purpose:** Latvian localization for the KWin Effects KCM list/filter UI.
- **Important symbols/config:** Includes effect metadata template (`Author: %1\nLicense: %2`) and actions (`Get New…`, filter controls).
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`, KDE format handling for multiline `%1/%2`.
- **Integration role:** Supports effect browsing, filtering, and per-effect configuration UI.
- **Risks/study notes:** `PO-Revision-Date` is much older than `POT-Creation-Date`; likely untranslated/new strings in upstream delta.

## `sources/desktop/kwin/po/lv/kcm_kwin_scripts.po`
- **Purpose:** Latvian localization for KWin Script management (install/import/delete).
- **Important symbols/config:** Import flow strings in `module.cpp` with `%1` placeholders for error and script name.
- **Dependencies:** KCM backend (`module.cpp`) + QML actions (`Install from File…`, `Get New…`, `Delete…`).
- **Integration role:** Covers both UI labels and runtime notifications/errors.
- **Risks/study notes:** Placeholder-sensitive messages must preserve newline and `%1`; verify punctuation/quotes consistency with KDE style.

## `sources/desktop/kwin/po/lv/kcm_kwin_virtualdesktops.po`
- **Purpose:** Latvian localization for Virtual Desktops KCM (layout, naming, navigation behavior, switch animation/OSD).
- **Important symbols/config:** Contains pluralized desktop naming (`Desktop %1`) and compositor error paths.
- **Dependencies:** `desktopsmodel.cpp` + `ui/main.qml`; heavy reliance on runtime state from compositor.
- **Integration role:** Critical for desktop topology editing and conflict warning when external changes occurred.
- **Risks/study notes:** At least one untranslated active string (`Switch desktops independently for each screen` empty `msgstr`), plus fuzzy/obsolete backlog.

## `sources/desktop/kwin/po/lv/kcm_kwindecoration.po`
- **Purpose:** Latvian localization for Window Decoration KCM and `kwin-applywindowdecoration` CLI text.
- **Important symbols/config:** Button role names, border size labels, titlebar customization options, and CLI status/error diagnostics.
- **Dependencies:** QML UI + C++ helper tool output; `%1/%2` placeholders and quoted theme names.
- **Integration role:** Bridges GUI theme selection and command-line theme application messaging.
- **Risks/study notes:** Multiple `fuzzy` entries and one suspicious source string (“pointer theme” in window decoration tool context) suggest upstream text churn and potential semantic mismatch.

## `sources/desktop/kwin/po/lv/kcm_kwinrules.po`
- **Purpose:** Latvian localization for KWin Window Rules editor (matching criteria + property enforcement policies).
- **Important symbols/config:** Rich taxonomy in `rulesmodel.cpp` and policy modes in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.).
- **Dependencies:** C++ models + QML editors (`RulesEditor.qml`, `ValueEditor.qml`, import/export dialog flow).
- **Integration role:** High-impact configuration surface for per-window behavior across placement, focus, appearance, and access.
- **Risks/study notes:** Very large file with many obsolete/fuzzy items; high regression risk in nuanced tooltips and rule semantics if translations drift from source intent.

## `sources/desktop/kwin/po/lv/kcm_kwintabbox.po`
- **Purpose:** Latvian localization for Task Switcher (Alt+Tab/tabbox) KCM, preview tool, and shortcuts labels.
- **Important symbols/config:** Distinguishes Main vs Alternative switcher profiles and filtering/sorting/visualization options.
- **Dependencies:** `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`.
- **Integration role:** Drives discoverability and usability of window-switching behavior and hotkeys.
- **Risks/study notes:** Several active strings are untranslated/empty (`Enable the window list effect`, delay/show-screen labels/tooltips), indicating incomplete update vs 2026 POT.

## `sources/desktop/kwin/po/lv/kcm_kwinxwayland.po`
- **Purpose:** Latvian localization for XWayland security-compatibility controls (keystroke/mouse listening and input control permissions).
- **Important symbols/config:** Security-tiered option texts and warnings; context-heavy labels for sensitive permissions.
- **Dependencies:** `ui/main.qml` only, but semantics tied to Wayland/XWayland permission subsystem.
- **Integration role:** Communicates security posture choices to end users; wording clarity is critical.
- **Risks/study notes:** Some new strings remain untranslated (`See Allowed Applications…`, app-allowlist warnings, revoke tooltip); high user-risk area if unclear.

## `sources/desktop/kwin/po/lv/kcm_virtualkeyboard.po`
- **Purpose:** Latvian localization for virtual keyboard policy selection.
- **Important symbols/config:** Selector label and trigger modes (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + `ui/main.qml`.
- **Integration role:** Small but user-visible input-method policy surface.
- **Risks/study notes:** Multiple empty `msgstr` for new mode labels indicate incomplete localization.

## `sources/desktop/kwin/po/lv/kcmkwincommon.po`
- **Purpose:** Shared Latvian localization for common KWin KCM components (effect categories, generic scripted config errors).
- **Important symbols/config:** Category headers (`Accessibility`, `Appearance`, etc.) and package/widget loading errors.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`; reused by multiple KCMs.
- **Integration role:** Central shared vocabulary and error text backbone.
- **Risks/study notes:** Empty translation for `Error loading widget from %1: %2`; because shared, this gap can surface broadly.

## `sources/desktop/kwin/po/lv/kcmkwinscreenedges.po`
- **Purpose:** Latvian localization for Screen Edges/Touch Edges actions and edge/corner barrier behavior.
- **Important symbols/config:** Action enum labels (`No Action`, `Overview`, `Grid`, task switch toggles), plus timing/barrier controls in UI.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Defines UX for hot-corner/edge-triggered actions and multi-screen pointer crossing behavior.
- **Risks/study notes:** Several `fuzzy` entries around “cursor”→“pointer” terminology migration; consistency check needed across related modules.

## `sources/desktop/kwin/po/lv/kcmkwm.po`
- **Purpose:** Latvian localization for core window behavior KCM (focus, titlebar/mouse actions, movement/snapping, advanced, PiP).
- **Important symbols/config:** Large action matrices in `actions.ui`/`mouse.ui`, focus policy explanations (`windows.cpp`), snap zones, desktop activation policy.
- **Dependencies:** Multiple UI forms + `main.cpp` tab wiring + explanatory helper text.
- **Integration role:** Foundational configuration text for how KWin interacts with mouse/focus/window placement globally.
- **Risks/study notes:** Very broad surface with many legacy obsolete entries; highest maintenance burden. Terminology consistency (focus/activate/raise/lower) is critical to avoid user misconfiguration.

