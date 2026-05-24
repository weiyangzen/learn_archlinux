# Research: sources/desktop/kwin/po/nl/kcm_kwin_virtualdesktops.po

Source group: `group-011090-10ef4efa47f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/nl/kcm_animations.po`
- **Purpose:** Dutch localization for the KWin Animations KCM (global speed + per-animation effect selectors).
- **Important symbols/config:** PO header metadata, `Plural-Forms: nplurals=2; plural=n != 1;`, heavy use of `msgctxt` (`@label:listbox`, `@info:tooltip`) and KUIT `<interface>…</interface>` tags.
- **Dependencies:** Source strings come from `ui/AnimationComboBox.qml` and `ui/main.qml`; consumed by KDE i18n runtime.
- **Integration role:** Provides user-facing labels/tooltips for animation behavior controls, including GTK caveat messaging.
- **Risks / study notes:** POT is newer than revision date (2026-04 vs 2025-09), so new upstream strings may be missing; verify tag/placeholder integrity and terminology consistency (`Peek at desktop`, `Instant`).

### FILE: `sources/desktop/kwin/po/nl/kcm_kwin_effects.po`
- **Purpose:** Dutch translations for the Desktop Effects KCM list/filter UI and “Get New…” flow.
- **Important symbols/config:** Strings for author/license display, filter toggles, unsupported-effect exclusion; many obsolete `#~` entries retained.
- **Dependencies:** Referenced by `ui/Effect.qml` and `ui/main.qml`.
- **Integration role:** Localizes effect browsing/configuration and KNewStuff entry point.
- **Risks / study notes:** Revision is old vs POT (2023 vs 2025), making drift likely; audit untranslated/new strings and stale terminology in removed entries.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin scripts management (import/install/delete UI and backend error reporting).
- **Important symbols/config:** Placeholders `%1` in import/uninstall success/failure messages; file filter `KWin Script (*.kwinscript)`.
- **Dependencies:** `module.cpp` backend messages + `ui/main.qml` actions.
- **Integration role:** Bridges C++ installer outcomes to localized UX feedback.
- **Risks / study notes:** Ensure `%1` placeholders remain preserved and line breaks are intact in multiline errors; check translation freshness against POT 2025.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwin_virtualdesktops.po`
- **Purpose:** Dutch strings for virtual desktop layout/count/navigation KCM.
- **Important symbols/config:** Numbered desktop naming with plural form handling, compositor communication errors, switching animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` + `ui/main.qml`.
- **Integration role:** Localizes both model-level runtime errors and interactive desktop arrangement controls.
- **Risks / study notes:** Error texts are user-critical; validate terminology consistency for “compositor/opsteller” and conflict-warning message clarity.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration/theme KCM plus titlebar button configuration and CLI helper output.
- **Important symbols/config:** Large symbol surface: button names, border-size enums, theme apply/list/resolve messages, and multiple `@info:tooltip`/`@option:check` contexts.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`.
- **Integration role:** Shared localization across GUI settings and command-line theme application tool.
- **Risks / study notes:** High regression surface due many placeholders/quoted theme names; verify semantic accuracy of CLI success text and consistency of “Hide from screenshots…” across modules.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwinrules.po`
- **Purpose:** Dutch localization for the advanced per-window rule system (matching criteria + property override strategies).
- **Important symbols/config:** Core enums (`Apply initially`, `Force`, `Remember`, etc.), rich KUIT tooltips, many property labels grouped by categories (`Window matching`, `Size & Position`, `Appearance & Fixes`).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editors/dialogs (`ui/main.qml`, `ui/RulesEditor.qml`, `ui/ValueEditor.qml`).
- **Integration role:** Critical UX layer for a complex policy engine; translations must preserve precise semantics.
- **Risks / study notes:** Very high risk of mistranslating nuanced behavior text; validate `%1` placeholders, pluralization, and KUIT tags (`<nl/>`, `<list>`, `<shortcut>`) rendering.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) behavior, filtering, visualization, and shortcut labels.
- **Important symbols/config:** Distinguishes Main vs Alternative switcher profiles, filtering by desktop/activity/screen/minimization, delay and screen-target options.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Localizes both configuration UI and preview helper command descriptions.
- **Risks / study notes:** Mixed Qt Widgets and backend strings; ensure shortcut/action naming remains consistent with global shortcut settings and effect terminology.

### FILE: `sources/desktop/kwin/po/nl/kcm_kwinxwayland.po`
- **Purpose:** Dutch localization for XWayland legacy app security/compatibility controls.
- **Important symbols/config:** Security-tier radio options for keystroke listening, mouse button listening, and pointer/keyboard control permissions.
- **Dependencies:** `ui/main.qml` with extensive `@info:usagetip` explanatory text.
- **Integration role:** Communicates security tradeoffs directly to users; wording quality affects safe configuration choices.
- **Risks / study notes:** High-stakes phrasing; verify cautionary warnings remain explicit and not softened, and that “allowed apps” caveat about unverifiable identity stays clear.

### FILE: `sources/desktop/kwin/po/nl/kcm_virtualkeyboard.po`
- **Purpose:** Localization for selecting virtual keyboard backend and auto-show policy.
- **Important symbols/config:** Backend “None” option plus trigger modes (`Never`, touch/tablet, touch/tablet/mouse).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** Small but user-visible config surface for input method behavior.
- **Risks / study notes:** Low complexity; verify consistency of “None/Geen” with other KCMs and check for any new backend names not yet translated.

### FILE: `sources/desktop/kwin/po/nl/kcmkwincommon.po`
- **Purpose:** Shared Dutch strings used across KWin KCMs, especially effect category labels and scripted-config error messages.
- **Important symbols/config:** Category headers (`Accessibility`, `Appearance`, etc.), generic package/metadata load failures.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Centralized vocabulary used by multiple modules; consistency anchor for effect classification.
- **Risks / study notes:** Any terminology issue propagates widely; prioritize consistency checks with module-specific PO files.

### FILE: `sources/desktop/kwin/po/nl/kcmkwinscreenedges.po`
- **Purpose:** Localization for active screen edges/corners and touch-edge gesture actions.
- **Important symbols/config:** Action catalog (`Peek at Desktop`, `Overview`, `Grid`, window switch toggles), timing configs (activation/reactivation delay), corner/edge barrier options.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Defines localized action names reused in edge/corner assignment UI.
- **Risks / study notes:** Action naming overlaps with other KCMs; ensure identical translations for shared actions and unit suffixes (`ms`, `px`) remain correct.

### FILE: `sources/desktop/kwin/po/nl/kcmkwm.po`
- **Purpose:** Dutch localization for broad window management behavior KCM (focus, titlebar/mouse actions, movement/snapping, advanced policy, picture-in-picture).
- **Important symbols/config:** Very large option matrix across `actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; includes policy descriptions and action enums.
- **Dependencies:** Qt Widgets UI files plus `main.cpp` and `windows.cpp` explanatory texts.
- **Integration role:** Core KWin behavior configuration surface; translations directly shape understanding of nuanced focus/raise/placement policies.
- **Risks / study notes:** POT (2026-05) newer than PO revision (2025-08) indicates likely untranslated updates; prioritize diff against template, verify long HTML-rich help texts, and check consistency with `kcm_kwinrules.po`/`kcm_kwintabbox.po` terminology.

