# Research: sources/desktop/kwin/po/gl/kcm_kwin_virtualdesktops.po

Source group: `group-011021-2d9323888ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/gl/kcm_animations.po`
- **Purpose:** Galician localization for the KWin Animations KCM UI (`ui/main.qml`, `AnimationComboBox.qml`), including global animation speed and per-effect controls.
- **Important symbols/config:** `msgctxt` usage is strong (`@info:tooltip`, `Animation speed`, `@label:listbox`) to disambiguate repeated labels like “None”.
- **Dependencies:** GNU gettext PO pipeline, KDE i18n (`kde-format`, `kde-kuit-format`), and upstream QML string IDs.
- **Integration role:** Provides runtime UI text for Plasma System Settings animation module; affects discoverability of animation-related controls.
- **Risks:** GTK compatibility tooltip is nuanced; mistranslation could mislead users about what “Instant” actually changes.
- **Study notes:** Check consistency of “Peek at desktop” and “Instant” terminology across other KWin KCM POs.

### `sources/desktop/kwin/po/gl/kcm_kwin_effects.po`
- **Purpose:** Galician strings for desktop effects KCM list/filter UI and effect metadata display.
- **Important symbols/config:** Active strings are minimal (`Get New…`, `Configure Filter`, `Exclude unsupported effects`); many legacy strings are obsolete (`#~`).
- **Dependencies:** KDE QML UI (`ui/main.qml`, `ui/Effect.qml`) and KNewStuff-style “Get New…” flows.
- **Integration role:** Localizes effect browsing and filtering workflow in KWin effects settings.
- **Risks:** `PO-Revision-Date` (2023) is older than `POT-Creation-Date` (2025), so new upstream strings may be missing elsewhere.
- **Study notes:** Audit for untranslated/fuzzy entries in other locales to ensure this KCM is fully current.

### `sources/desktop/kwin/po/gl/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, especially import/uninstall messaging and script acquisition actions.
- **Important symbols/config:** Error and success flows in `module.cpp` include placeholders (`%1`) and multiline error text.
- **Dependencies:** C++ backend (`module.cpp`) + QML frontend (`ui/main.qml`), gettext placeholder substitution.
- **Integration role:** User-facing text for script package operations (`*.kwinscript`) and management actions.
- **Risks:** Import error text must preserve newline and `%1`; formatting mistakes reduce diagnostics clarity.
- **Study notes:** Validate consistency of “script/guión” terminology with older obsolete entries (“script” vs “guión”).

### `sources/desktop/kwin/po/gl/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM: layout rows, renaming, switching behavior, animation/OSD toggles.
- **Important symbols/config:** Includes pluralized desktop naming (`msgid_plural`) and compositor error messages from `desktopsmodel.cpp`.
- **Dependencies:** Backend model (`desktopsmodel.cpp`) and QML editor UI.
- **Integration role:** Critical for desktop management UX, especially warnings about external changes and save overwrite behavior.
- **Risks:** Contains `#, fuzzy` entries and at least one empty translation (`Cancel rename`), which can surface English fallback.
- **Study notes:** Prioritize fuzzy cleanup and untranslated strings; these are high-visibility interaction labels.

### `sources/desktop/kwin/po/gl/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM, titlebar button configuration, border sizes, and CLI helper text.
- **Important symbols/config:** Covers both UI and CLI tool messaging (`kwin-applywindowdecoration.cpp`), including theme resolution and failure paths.
- **Dependencies:** QML UI, C++ config/utility code, and button model enums.
- **Integration role:** Bridges theme selection, titlebar customization, and scriptable theme application feedback.
- **Risks:** New security/privacy button strings (“Hide from screenshots…”) currently untranslated in places; one likely semantic mismatch (“pointer theme” message in window decoration tool) should be source-reviewed.
- **Study notes:** Cross-check “pointer/cursor/theme” wording against source intent; resolve empty `msgstr` entries.

### `sources/desktop/kwin/po/gl/kcm_kwinrules.po`
- **Purpose:** Large localization surface for KWin Window Rules editor (matching criteria, rule actions, import/export, tooltips).
- **Important symbols/config:** Dense option taxonomy in `rulesmodel.cpp` and `optionsmodel.cpp`; many contextual tooltips explain behavior semantics.
- **Dependencies:** Rules backend models + QML editors (`RulesEditor.qml`, `ValueEditor.qml`), gettext plural/forms.
- **Integration role:** Core text layer for advanced per-window behavior policy authoring.
- **Risks:** Multiple `fuzzy` and empty strings (e.g., “Match”, “Has parent window”, screenshot-hiding labels) can degrade precision in a high-complexity UI.
- **Study notes:** This file merits targeted QA due to safety-impacting options (focus, shortcuts, compositing, input behavior).

### `sources/desktop/kwin/po/gl/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) configuration, preview utility, filters, shortcuts, and visualization options.
- **Important symbols/config:** Mix of `.ui` (Qt Widgets) and C++ strings (`layoutpreview.cpp`, `shortcutsettings.cpp`), plus “Main/Alternative” profiles.
- **Dependencies:** Tabbox preview executable, KCM UI forms, effect selection integration.
- **Integration role:** Controls window switching behavior and displayed switcher style/options.
- **Risks:** Several fuzzy/untranslated recent additions (`Delay`, `Show on screen`, `Enable the window list effect`) may leave partial English UI.
- **Study notes:** Review terminology consistency between older “Show Desktop” and newer “Peek at Desktop”.

### `sources/desktop/kwin/po/gl/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility settings around keystroke listening and pointer/keyboard control.
- **Important symbols/config:** Security-graded options (“Prohibited” to “Always allowed”) with explicit risk warnings; new “allowed apps” management UI.
- **Dependencies:** QML settings page, permission-list management UI, KDE KUIT rich text.
- **Integration role:** User guidance for sensitive interoperability settings impacting global shortcuts and input capture.
- **Risks:** Some newly added strings are still empty/fuzzy, which is risky in security-critical explanations.
- **Study notes:** Prioritize complete translation and wording accuracy here; this module communicates threat tradeoffs directly.

### `sources/desktop/kwin/po/gl/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard selection and display policy.
- **Important symbols/config:** Backend “None/Do not use…” plus new UI selector modes (“Never”, “With Touch and Tablet”, etc.).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + QML frontend setting selector.
- **Integration role:** Governs when virtual keyboard appears under Wayland desktop usage contexts.
- **Risks:** New mode labels are untranslated/possibly fuzzy, causing mixed-language settings UX.
- **Study notes:** Confirm translation style for modality labels (“with touch/tablet/mouse”) across Plasma input modules.

### `sources/desktop/kwin/po/gl/kcmkwincommon.po`
- **Purpose:** Shared/common localization for KWin KCM components, especially effect categories and scripted config errors.
- **Important symbols/config:** Category names used as section headers (`Accessibility`, `Focus`, etc.) and package metadata load errors.
- **Dependencies:** Shared C++ library components (`effectsmodel.cpp`, `genericscriptedconfig.cpp`).
- **Integration role:** Reused vocabulary and error text across multiple KWin settings modules.
- **Risks:** One new error string (`Error loading widget from %1: %2`) untranslated; can reduce debugging clarity.
- **Study notes:** Because this is common/shared, missing translations propagate to multiple KCMs.

### `sources/desktop/kwin/po/gl/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edge/corner actions, trigger timing, edge barriers, and touch-edge gestures.
- **Important symbols/config:** Action enumerations in `main.cpp`/`touch.cpp` and detailed option labels/tooltips in `main.ui`/`touch.ui`.
- **Dependencies:** Edge action backend and UI forms; multi-screen behavior semantics.
- **Integration role:** Defines how users configure hot corners/edges and gesture-triggered shell actions.
- **Risks:** Pointer terminology migration (cursor/rato/punteiro) appears mid-transition with fuzzy lines; inconsistency can confuse users.
- **Study notes:** Normalize “pointer” wording and verify tooltips for corner/edge barrier behavior.

### `sources/desktop/kwin/po/gl/kcmkwm.po`
- **Purpose:** Very broad localization for KWin window behavior KCM (focus policy, titlebar/window mouse actions, movement snap zones, advanced placement, PiP).
- **Important symbols/config:** Extensive action enums and explanatory help text across `actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, and `windows.cpp`.
- **Dependencies:** Mixed Qt Widgets UI + C++ descriptive text; tightly coupled to KWin behavior settings schema.
- **Integration role:** Primary user-facing configuration language for window-management semantics in Plasma.
- **Risks:** Some newer PiP strings are untranslated; given module breadth, translation drift can create contradictory UX between tabs.
- **Study notes:** High-priority for glossary consistency (`focus`, `raise`, `activate`, `snap`, `tile`) because these terms recur across many controls.

