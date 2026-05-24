# Research: sources/desktop/kwin/po/ru/kcm_kwin_virtualdesktops.po

Source group: `group-011130-0613efa64d88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kwin/po/ru/kcm_animations.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_animations.po)
- **Purpose:** Russian localization for KWin “Animations” KCM (global animation speed + per-effect toggles/configure actions).
- **Important symbols/config:** `Plural-Forms` (4-form Russian), heavy `msgctxt` usage for UI semantics (`@label:listbox`, `@info:tooltip`, `Animation speed`), KDE markup strings (`kde-kuit-format` with `<interface>` tags).
- **Dependencies:** Source strings from `ui/main.qml`, `ui/AnimationComboBox.qml`; KDE i18n pipeline (`kde-format`, gettext PO).
- **Integration role:** Text layer for animation controls in System Settings; includes GTK compatibility warning text.
- **Risks:** Semantic mismatch risk: English `Instant` translated as “Быстро”; could soften “instant” meaning. No obvious missing active translations here.
- **Study notes:** Validate speed-level semantics and tooltip accuracy against actual behavior in KWin/GTK bridge.

### [sources/desktop/kwin/po/ru/kcm_kwin_effects.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwin_effects.po)
- **Purpose:** Russian strings for desktop effects list/filter/get-new UI.
- **Important symbols/config:** Small active catalog; many historical `#~` obsolete entries preserved.
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`, KNewStuff (“Get New…”).
- **Integration role:** Localizes effect metadata panel and filtering controls.
- **Risks:** `PO-Revision-Date` (2023) is older than `POT-Creation-Date` (2025), so new strings may lag. Obsolete strings can hide drift history.
- **Study notes:** Check whether any current upstream strings are untranslated but not shown in this excerpt.

### [sources/desktop/kwin/po/ru/kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwin_scripts.po)
- **Purpose:** Russian localization for KWin scripts management/import/delete UI and backend messages.
- **Important symbols/config:** Error/success templates with `%1` placeholders; file filter string `KWin Script (*.kwinscript)`.
- **Dependencies:** `module.cpp` logic (install/uninstall), `ui/main.qml`.
- **Integration role:** User-facing text for script lifecycle operations and failure diagnostics.
- **Risks:** Runtime error messages rely on `%1`; placeholder corruption would break clarity.  
- **Study notes:** Verify import/export terminology consistency with other KCMs (“Install from File…”, “Get New…”).

### [sources/desktop/kwin/po/ru/kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwin_virtualdesktops.po)
- **Purpose:** Russian localization for virtual desktops model/editor, including compositor error states.
- **Important symbols/config:** Pluralized “Desktop %1” entries; conflict warning about out-of-band changes; toggles for wraparound, per-screen switching, animation/OSD.
- **Dependencies:** `desktopsmodel.cpp`, `ui/main.qml`, compositor IPC error paths.
- **Integration role:** Provides all labels/messages for configuring desktop count/layout/navigation behavior.
- **Risks:** One active untranslated string: `Switch desktops independently for each screen` has empty `msgstr`.
- **Study notes:** Prioritize filling untranslated active entries and test line-wrapping of long conflict warning text.

### [sources/desktop/kwin/po/ru/kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwindecoration.po)
- **Purpose:** Russian localization for window decoration themes, titlebar button editor, and CLI helper messages.
- **Important symbols/config:** Button taxonomy (`buttonsmodel.cpp`), border size labels (`utils.cpp`), CLI docs/errors from `kwin-applywindowdecoration.cpp`.
- **Dependencies:** QML UI (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`), C++ helper tool, KNewStuff.
- **Integration role:** Core translation surface for decoration UX and command-line theme application feedback.
- **Risks:** Multiple `fuzzy` entries and at least one empty active translation (`Hide from screenshots and screen recordings` in buttons model). Also suspicious source/target mismatch: “Successfully applied the pointer theme…” inside window-decoration tool text.
- **Study notes:** Audit all screencast/screenshot terminology upgrades and confirm CLI strings match actual command behavior.

### [sources/desktop/kwin/po/ru/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwinrules.po)
- **Purpose:** Russian localization for advanced per-window rule engine (matching + property enforcement).
- **Important symbols/config:** Rich rule mode vocabulary (`Apply initially`, `Remember`, `Force`, etc.), many grouped sections (“Window matching”, “Size & Position”, “Appearance & Fixes”), extensive tooltips with KUIT markup.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editor/import/export.
- **Integration role:** Critical for expert window behavior customization and troubleshooting.
- **Risks:** Several `fuzzy`/empty active translations (e.g., `Match`, `Has parent window`, `Hide from screenshots and screen recordings`). High semantic risk due to dense explanatory text.
- **Study notes:** Validate placeholder and policy meaning consistency; prioritize security/privacy-related untranslated strings.

### [sources/desktop/kwin/po/ru/kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwintabbox.po)
- **Purpose:** Russian localization for Alt+Tab/task switcher behavior, filtering, shortcuts, and visualization.
- **Important symbols/config:** Dual profiles (`Main`, `Alternative`), shortcut action set, layout preview app strings, Qt `.ui` option matrix.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Provides user-facing language for both configuration and preview of window switching.
- **Risks:** New strings around “Show on screen” and screen selection include empty/fuzzy translations.
- **Study notes:** Confirm distinctions among “current/other/all screens/desktops/activities” remain unambiguous in Russian.

### [sources/desktop/kwin/po/ru/kcm_kwinxwayland.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_kwinxwayland.po)
- **Purpose:** Russian localization for XWayland security/compatibility controls (keystrokes, mouse buttons, pointer/keyboard control permissions).
- **Important symbols/config:** Risk-tier radio options (“Prohibited” → “Always allowed”), warning-heavy security guidance, allowed-apps management text.
- **Dependencies:** `ui/main.qml`; policy UI likely tied to KWin/XWayland input forwarding controls.
- **Integration role:** High-stakes security UX text determining user consent and threat understanding.
- **Risks:** Multiple new active strings untranslated or fuzzy (`Allowed apps`, `See Allowed Applications…`, related tooltips). This is security-sensitive copy; incomplete localization can cause misconfiguration.
- **Study notes:** Review wording precision for threat model (identity spoofing of XWayland apps) and ensure warnings are explicit.

### [sources/desktop/kwin/po/ru/kcm_virtualkeyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcm_virtualkeyboard.po)
- **Purpose:** Russian localization for virtual keyboard visibility policy selection.
- **Important symbols/config:** Selector values: `Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`; plus “None / Do not use any virtual keyboard.”
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Text for deciding when to auto-show virtual keyboard and whether to use one at all.
- **Risks:** PO is stale (`PO-Revision-Date` 2021 vs POT 2026); several active strings remain untranslated/fuzzy.
- **Study notes:** Needs refresh pass for all post-2021 options.

### [sources/desktop/kwin/po/ru/kcmkwincommon.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcmkwincommon.po)
- **Purpose:** Shared Russian localization for common KWin KCM components (effects categories, scripted config errors).
- **Important symbols/config:** Effect category headers, generic package/metadata error messages.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common string pool reused across multiple KCMs/effect configuration flows.
- **Risks:** Error text quality affects debuggability; otherwise appears complete.
- **Study notes:** Verify consistency of “metadata/package” terminology with Plasma/KPackage conventions.

### [sources/desktop/kwin/po/ru/kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcmkwinscreenedges.po)
- **Purpose:** Russian localization for screen edge/corner and touch-edge actions, barriers, delays, and desktop switching behavior.
- **Important symbols/config:** Action catalog (`No Action`, `Overview`, `Grid`, task switch toggles), edge/corner barrier controls (`px`, `ms`, `%` settings), dual desktop/touch UIs.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Defines all interaction labels for hot-corner/hot-edge gesture configuration.
- **Risks:** Mostly complete; potential nuance risk in action names that map to effects/plugins.
- **Study notes:** Cross-check translated action labels with actual effect names shown elsewhere to avoid terminology fragmentation.

### [sources/desktop/kwin/po/ru/kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/kcmkwm.po)
- **Purpose:** Russian localization for core window behavior KCM: focus policy, titlebar/window mouse actions, snapping/movement, advanced placement, PiP.
- **Important symbols/config:** Very large option matrix across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; descriptive help text in `windows.cpp`.
- **Dependencies:** Qt Widgets UI forms + C++ controller (`main.cpp`, `windows.cpp`), KConfig-bound keys (`kcfg_*`).
- **Integration role:** Central UX text for fundamental KWin interaction model.
- **Risks:** High complexity means higher consistency risk; many legacy obsolete entries may obscure current terminology decisions.
- **Study notes:** Validate coherence between short labels and long explanatory descriptions, especially focus-policy warnings and modifier-click behavior terminology.

