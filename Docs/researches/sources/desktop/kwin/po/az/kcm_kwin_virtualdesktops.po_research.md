# Research: sources/desktop/kwin/po/az/kcm_kwin_virtualdesktops.po

Source group: `group-010952-451d54468eaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/az/kcm_kwin_effects.po`
- **Purpose:** Azerbaijani localization for the KWin Desktop Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Effect metadata strings (`Author`, `License`), action labels (`Configure…`, `Get New…`), filter toggles (`Exclude unsupported effects`), `msgctxt` use for UI semantics.
- **Dependencies:** GNU gettext PO format; consumed by KDE i18n pipeline; tied to QML IDs/strings in KWin effects KCM.
- **Integration role:** Provides user-facing text for effect browsing/configuration and KNewStuff entry points.
- **Risks:** Includes obsolete entries (`#~`), and phrasing drift (“hide” vs “exclude”) may cause UX mismatch with behavior.
- **Study notes:** Verify that current QML still uses these exact source strings and that tooltip/action ellipsis style is consistent across locale.

## `sources/desktop/kwin/po/az/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM (import/install/delete script workflows).
- **Important symbols/config:** File filter string `KWin Script (*.kwinscript)`, import success/failure templates with `%1`, action labels (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** `module.cpp` and `ui/main.qml` strings; KDE install service error propagation via placeholder substitution.
- **Integration role:** Enables script management UX in Azerbaijani, including package import and uninstall error reporting.
- **Risks:** Multiple `#, fuzzy` entries and old PO revision date vs newer POT suggest untranslated/uncertain strings.
- **Study notes:** Check placeholder safety (`%1`) and confirm fuzzy entries were reviewed after source text modernization (ellipsis/context updates).

## `sources/desktop/kwin/po/az/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching behavior).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error messages, options like wrap navigation, per-screen switching, OSD/animation toggles.
- **Dependencies:** `desktopsmodel.cpp` runtime status strings; `ui/main.qml` controls and tooltips.
- **Integration role:** Surfaces desktop topology and behavior settings in System Settings.
- **Risks:** PO revision is much older than POT; several empty/fuzzy translations (`Rows:`, `Cancel rename`, per-screen switch text) can leak English.
- **Study notes:** Prioritize updating untranslated controls that are core to interactive rename/add/remove flows.

## `sources/desktop/kwin/po/az/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI helper.
- **Important symbols/config:** Titlebar button labels (`Window menu`, `Hide from screenshots…`), border size names, theme application status/errors, “Configure Titlebar Buttons…”.
- **Dependencies:** C++ (`buttonsmodel.cpp`, `utils.cpp`, CLI tool) and QML (`Buttons.qml`, `ConfigureTitlebar.qml`, `main.qml`, `Themes.qml`).
- **Integration role:** Connects theme selection, button layout editing, and command-line theme application messages.
- **Risks:** Many fuzzy/empty fields; very old PO revision; possible semantic mismatch in success message (“pointer theme” inside decoration tool path) should be validated.
- **Study notes:** Reconcile border-size terminology consistency and ensure screenshot/privacy button strings are fully translated.

## `sources/desktop/kwin/po/az/kcm_kwinrules.po`
- **Purpose:** Localization for advanced per-window/per-app rule editor in KWin.
- **Important symbols/config:** Rule policy modes (`Apply initially`, `Force`, `Remember`, etc.), matching criteria (`window class`, `title`, `role`, `types`), many explanatory tooltips with rich KUIT markup.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and multiple QML editor components.
- **Integration role:** Critical text layer for a high-complexity configuration module where meaning affects window behavior directly.
- **Risks:** High: one translation appears incorrect (`ui/RulesEditor.qml` “No” -> `"1"`), many fuzzy/empty translations, dense tooltip text increases mistranslation risk.
- **Study notes:** Audit placeholder/markup integrity (`%1`, `<nl/>`, `<interface>`, `<shortcut>`), then run an i18n QA pass focusing on boolean/value editors.

## `sources/desktop/kwin/po/az/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) KCM and preview utility.
- **Important symbols/config:** Switching modes, filtering by desktops/activities/screens/minimization, visualization delay/screen placement, shortcut action names.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Controls discoverability and behavior of primary window navigation UX.
- **Risks:** Many untranslated strings (empty `msgstr`) in preview/shortcut labels and newer UI options; inconsistent capitalization/terminology across legacy/new strings.
- **Study notes:** Focus on untranslated command/shortcut names first since they are high-frequency UI surfaces.

## `sources/desktop/kwin/po/az/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM (provider selection and show policy).
- **Important symbols/config:** Keyboard provider “None”, description of no virtual keyboard, visibility policy enum (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** Defines how on-screen keyboard behavior is presented to touch/tablet/mouse users.
- **Risks:** Old revision date; several new policy strings still untranslated, so mixed-language UI likely.
- **Study notes:** Validate policy wording for clarity because it maps directly to accessibility/input behavior expectations.

## `sources/desktop/kwin/po/az/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components, especially effects categories and scripted-config loader errors.
- **Important symbols/config:** Category headers (`Accessibility`, `Appearance`, etc.), package metadata/file existence error strings (`metadata.json`, `%1 does not exist`).
- **Dependencies:** `effectsmodel.cpp` and `genericscriptedconfig.cpp`; reused by multiple KCMs.
- **Integration role:** Foundational string set used across modules; affects error diagnostics and category grouping.
- **Risks:** Empty translations in loader error paths can reduce diagnosability; one fuzzy category rename (“Peek at Desktop Animation”).
- **Study notes:** Prioritize translating error messages to keep troubleshooting viable for Azerbaijani users.

## `sources/desktop/kwin/po/az/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edges/touch edges KCM (hot corners, edge actions, barriers, delays).
- **Important symbols/config:** Action map (`No Action`, `Overview`, `Grid`, window switch toggles), timing (`activation delay`, `reactivation delay`), multi-screen barrier settings (`CornerBarrier`, `EdgeBarrier`).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Configures gesture/edge-triggered system actions and multi-monitor pointer crossing behavior.
- **Risks:** Several new strings empty/fuzzy (barrier controls, grid/overview labels), increasing mixed-language configuration in newer features.
- **Study notes:** Check consistency between mouse-pointer terminology updates and existing locale phrasing to avoid duplicated concept terms.

## `sources/desktop/kwin/po/az/kcmkwm.po`
- **Purpose:** Localization for core KWin window behavior KCM (focus, titlebar/mouse actions, movement snap zones, advanced placement, picture-in-picture).
- **Important symbols/config:** Extensive action enums (`Activate`, `Raise`, `Lower`, `Move`, `Resize`, `Window menu`, etc.), policy selectors (`Focus stealing prevention`, placement modes), PIP corner/margin controls.
- **Dependencies:** Multiple UI forms (`actions.ui`, `advanced.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `pip.ui`) plus `main.cpp` and explanatory text in `windows.cpp`.
- **Integration role:** Central behavior module; translations directly shape user understanding of nuanced WM semantics.
- **Risks:** Very large surface area with fuzzy and untranslated additions (notably PIP and newer action labels); outdated translation base increases semantic drift risk.
- **Study notes:** Treat as priority for terminology normalization (focus/activation/raise/lower) and verify long HTML help strings remain faithful and readable.

