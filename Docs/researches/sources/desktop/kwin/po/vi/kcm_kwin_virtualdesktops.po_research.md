# Research: sources/desktop/kwin/po/vi/kcm_kwin_virtualdesktops.po

Source group: `group-011220-3fd487509aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwin_effects.po`
- **Purpose:** Vietnamese localization for the KWin Desktop Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** `msgctxt` usage for UI semantics, `%1/%2` placeholders in author/license text, `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies:** KDE i18n/gettext pipeline; source strings from QML files in KWin effects KCM.
- **Integration role:** Supplies runtime `vi` strings for effect list, filter config, and “Get New…” action.
- **Risks:** Several `fuzzy`/empty entries (notably “Get New…”); revision date (2021) is old vs POT date (2025-11-17), so drift risk is high.
- **Study notes:** Prioritize non-obsolete active entries, clear `fuzzy` flags, and validate punctuation changes (`…` vs `...`) across UI consistency.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwin_scripts.po`
- **Purpose:** Vietnamese localization for KWin Scripts KCM (import/install/delete/get-new scripts).
- **Important symbols/config:** File filter string `KWin Script (*.kwinscript)`, install/uninstall success/error messages with `%1`.
- **Dependencies:** `module.cpp` logic (script import service), `ui/main.qml` actions.
- **Integration role:** User-facing messaging for script lifecycle operations in System Settings.
- **Risks:** Multiple `fuzzy` entries and style drift (“…” modernization); mistranslation risk in file filter labels can confuse file picker behavior.
- **Study notes:** Verify terminology consistency for “Import/Install/Get New/Delete” against other KDE `vi` modules.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (rows, add/rename/remove desktops, switching behavior).
- **Important symbols/config:** Model error strings from `desktopsmodel.cpp` (compositor connection/save/request errors); pluralized desktop naming (`Desktop %1`).
- **Dependencies:** KWin compositor APIs, QML UI controls, desktop model backend.
- **Integration role:** Provides all end-user labels/tooltips for desktop layout and switching options.
- **Risks:** Untranslated/fuzzy active strings (e.g., “Rows:”, “Add Desktop”, “Cancel rename”, “Switch desktops independently for each screen”); outdated PO revision vs 2026 POT.
- **Study notes:** High-value check: terms around compositor errors and rename workflow, because they directly affect recoverability and conflict warnings.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decorations KCM and related CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button labels (`buttonsmodel.cpp`), border size names (`utils.cpp`), theme application status/error messages, and multiple new screenshot/privacy-button texts.
- **Dependencies:** Decoration plugin QML, backend C++ models, theme metadata, CLI utility path resolution.
- **Integration role:** Covers both interactive settings UI and command-line feedback for session theme changes.
- **Risks:** Many `fuzzy` and empty entries; security/privacy-related button text not translated; possible source/term inconsistency (“pointer theme” message inside window-decoration tool path).
- **Study notes:** Review semantic accuracy for new privacy-related controls and border size naming normalization (new “window borders” phrasing).

## FILE: `sources/desktop/kwin/po/vi/kcm_kwinrules.po`
- **Purpose:** Localization for Window Rules KCM (matching rules, per-property enforcement policies, import/export/edit flows).
- **Important symbols/config:** Large taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement/access, appearance/fixes), enforcement modes (“Apply initially”, “Force temporarily”, etc.), rich tooltips via `kde-kuit-format`.
- **Dependencies:** Rules editor QML, options model, rules model, import/export file dialog (`*.kwinrule`).
- **Integration role:** Critical UX layer for advanced per-window behavior automation and conflict handling.
- **Risks:** Many new untranslated/fuzzy strings in critical explanatory tooltips (focus stealing, geometry restrictions, global shortcuts, layer/adaptive sync/tearing); high risk of misconfiguration by Vietnamese users.
- **Study notes:** Prioritize translation of safety-impacting tooltips and newly added properties first; verify `%1` placeholders and singular/plural formatting in selection/status strings.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwintabbox.po`
- **Purpose:** Localization for task switcher (Alt+Tab) KCM, including preview launcher and shortcut labels.
- **Important symbols/config:** `layoutpreview.cpp` CLI/help strings, “Main/Alternative” profiles, content/filter/sort controls in `main.ui`, delay and target-screen options.
- **Dependencies:** Tabbox effect/QML switcher styles, shortcut settings backend.
- **Integration role:** Controls discoverability and behavior of window-switcher UX and style selection.
- **Risks:** Several active untranslated entries (“Delay”, “Show on screen”, app-name examples, preview options) and fuzzy updates (“Peek at Desktop” terminology).
- **Study notes:** Check consistency with KWin overview/grid terminology and ensure shortcut labels remain aligned with action IDs.

## FILE: `sources/desktop/kwin/po/vi/kcm_kwinxwayland.po`
- **Purpose:** Localization for legacy X11 app compatibility/security settings under XWayland.
- **Important symbols/config:** Security-tier radio options for keystroke listening, mouse button listening, pointer/keyboard control, and allowed-apps dialog.
- **Dependencies:** XWayland security policy plumbing and permissions UI.
- **Integration role:** Communicates security vs compatibility trade-offs for global shortcuts and input capture.
- **Risks:** Many critical security explanation strings are untranslated; users may choose unsafe options without understanding impact.
- **Study notes:** This file should be prioritized for translation QA due to explicit threat-model messaging and high user-risk wording.

## FILE: `sources/desktop/kwin/po/vi/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM selection and display policy.
- **Important symbols/config:** “None” provider option and show-policy selector values (“Never”, touch/tablet/mouse variants).
- **Dependencies:** Virtual keyboard provider enumeration and QML settings UI.
- **Integration role:** Governs input-method availability behavior on touch/tablet/mouse setups.
- **Risks:** New policy strings are untranslated; can reduce clarity for hybrid-device users.
- **Study notes:** Validate terminology for “Show Virtual Keyboard” policy levels to avoid ambiguity between availability and auto-show behavior.

## FILE: `sources/desktop/kwin/po/vi/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (effect categories, generic scripted config errors).
- **Important symbols/config:** Effect category headers (“Accessibility”, “Window Management”, etc.), `genericscriptedconfig.cpp` file/metadata error messages.
- **Dependencies:** Common KCM components and scripted package loading (`metadata.json` checks).
- **Integration role:** Cross-module vocabulary foundation plus common error reporting for scripted widgets.
- **Risks:** Several active error strings untranslated; failure paths may become opaque to users diagnosing broken effect packages.
- **Study notes:** Ensure common-category naming matches other modules for consistent navigation vocabulary.

## FILE: `sources/desktop/kwin/po/vi/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge trigger configuration.
- **Important symbols/config:** Edge actions list (`No Action`, `Overview`, `Grid`, window switching toggles), timing (`activation delay`, `reactivation delay`), edge/corner barrier settings (`px`, `%`).
- **Dependencies:** Edge trigger backend (`main.cpp`, `touch.cpp`) and desktop effects/action bindings.
- **Integration role:** Defines UI text for pointer/swipe-triggered workflow and multi-screen barrier tuning.
- **Risks:** New barrier and some action strings untranslated/fuzzy; misunderstanding can cause usability issues in multi-monitor navigation.
- **Study notes:** Verify consistency of “pointer” vs “cursor” terminology and new Overview/Grid naming across KWin modules.

## FILE: `sources/desktop/kwin/po/vi/kcmkwm.po`
- **Purpose:** Localization for Window Behavior KCM (focus policy, titlebar/window mouse actions, movement snapping, advanced placement, PiP placement).
- **Important symbols/config:** Extensive action matrices in `actions.ui`/`mouse.ui`, focus policy explanations in `windows.cpp`, snap-zone and PiP controls (`moving.ui`, `pip.ui`), tab labels from `main.cpp`.
- **Dependencies:** Core KWin window-management behavior settings and UI forms.
- **Integration role:** One of the central KWin control surfaces; translation quality directly affects behavior customization.
- **Risks:** Mixed freshness with fuzzy/new strings (e.g., “Window menu”, PiP labels, some action names); this file is broad, so small terminology inconsistencies can propagate user confusion.
- **Study notes:** Maintain strict term consistency for “focus/activate/raise/lower” and ensure action labels map unambiguously to backend behavior.

