# Research: sources/desktop/kwin/po/ms/kcm_kwin_virtualdesktops.po

Source group: `group-011083-df5a7b3be2a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ms/kcm_kwin_virtualdesktops.po`
- **Purpose:** Malay localization for the KWin Virtual Desktops KCM (desktop count/layout, naming, switching behavior, compositor error messaging).
- **Important symbols/config:** Standard PO header (`Language: ms`, `Plural-Forms: nplurals=2; plural=1;`), source refs (`desktopsmodel.cpp`, `ui/main.qml`), `msgctxt` for UI intent, pluralized `"Desktop %1"`.
- **Dependencies:** KDE i18n/gettext pipeline; strings originate from C++ model + QML UI; runtime integration with compositor-related KWin settings flow.
- **Integration role:** Provides translated labels/tooltips/errors in System Settings for virtual desktop management.
- **Risks:** Very old `PO-Revision-Date` (2011) vs POT 2026; many empty `msgstr`; fuzzy entries may be semantically wrong; untranslated compositor error strings degrade UX consistency.
- **Study notes:** Review all empty/fuzzy entries first, especially destructive-warning text about overwriting external changes and navigation/switching options.

## `sources/desktop/kwin/po/ms/kcm_kwindecoration.po`
- **Purpose:** Malay localization for KWin window decoration KCM, including titlebar button customization and theme selection/apply CLI messages.
- **Important symbols/config:** Strings tied to `declarative-plugin/buttonsmodel.cpp`, `kwin-applywindowdecoration.cpp`, QML pages (`Buttons.qml`, `ConfigureTitlebar.qml`, `main.qml`), and border-size labels in `utils.cpp`.
- **Dependencies:** KWin decoration subsystem, Aurorae theme resolution path, KCM QML frontend, KDE translation formatting (`kde-format`, context tags).
- **Integration role:** User-facing text for decoration theme browsing, button layout editing, and feedback from the apply tool.
- **Risks:** Large untranslated surface; fuzzy mistranslations on critical labels (e.g., “Window menu”); legacy terminology drift (`Desktop` vs modern “Virtual Desktop” naming). Also one source string mentions “pointer theme” in decoration tool output, worth upstream verification.
- **Study notes:** Prioritize consistency of button/action terms (“Keep above/below”, screenshot-hiding button) and validate CLI status/error strings for accuracy.

## `sources/desktop/kwin/po/ms/kcm_kwinrules.po`
- **Purpose:** Malay localization for KWin per-window/per-app rules editor (matching criteria, property actions, import/export flow).
- **Important symbols/config:** Dense option taxonomy in `optionsmodel.cpp` (“Apply initially”, “Force”, “Remember”, etc.); large property catalog in `rulesmodel.cpp`; QML editor/list dialogs; plural entries (`"%1 selected"`).
- **Dependencies:** Rules model/options model logic, KCM QML UI, KUIT markup (`<nl/>`, `<interface>`, `<shortcut>`, lists in tooltips).
- **Integration role:** Core text layer for advanced window behavior policy authoring and explanation.
- **Risks:** High complexity + many untranslated help/tooltips can cause misconfiguration; fuzzy entries on matching semantics are particularly risky; markup-heavy strings must preserve tags exactly.
- **Study notes:** Audit translation quality for rule action semantics first, then match criteria terms (class/role/title/tag/type), then long tooltips with KUIT markup.

## `sources/desktop/kwin/po/ms/kcm_kwintabbox.po`
- **Purpose:** Malay localization for task/window switcher (Alt+Tab) KCM and layout preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` CLI/help strings, example app names (“Dolphin”, “Konqueror”), `main.ui` groups for content filtering, shortcuts, visualization, delay, target screen; shortcut action names in `shortcutsettings.cpp`.
- **Dependencies:** Tabbox switcher QML layouts, KCM UI forms, KDE shortcut/action naming.
- **Integration role:** Controls discoverability and usability of task switcher configuration and shortcut mapping.
- **Risks:** Many empty translations; fuzzy legacy terms (“Current Desktop” etc.); mismatch in shortcut phrasing can confuse action differentiation (main vs alternative switchers).
- **Study notes:** Ensure consistent translation of “Current application” variants and “Alternative” switcher actions to avoid ambiguity in shortcut UI.

## `sources/desktop/kwin/po/ms/kcmkwinscreenedges.po`
- **Purpose:** Malay localization for screen-edge and touch-edge trigger actions (corners/edges gestures, delays, barriers, tiling/maximize behavior).
- **Important symbols/config:** Action list in `main.cpp`/`touch.cpp` (“Peek at Desktop”, “Overview”, “Grid”, toggled switchers), timing and barrier controls in `main.ui`, touch guidance in `touch.ui`.
- **Dependencies:** KWin edge-action engine, touch gesture mapping, multi-screen pointer barrier settings.
- **Integration role:** User text for configuring edge-triggered workflow/gestures in Plasma.
- **Risks:** Sparse translations and fuzzy entries around desktop scope strings (`%1 - All/Current Desktop`); incorrect wording here can cause wrong mental model of triggers and delays.
- **Study notes:** Validate terminology for edge “activation delay” vs “reactivation delay” and barrier settings (`corner` vs `edge`) since these are behavior-critical.

## `sources/desktop/kwin/po/ms/kcmkwm.po`
- **Purpose:** Malay localization for broad KWin window behavior KCM: focus policy, titlebar/window mouse actions, movement snapping, advanced placement, and picture-in-picture placement.
- **Important symbols/config:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), tab labels from `main.cpp`, detailed policy descriptions from `windows.cpp`.
- **Dependencies:** KWin core focus/activation/placement logic, mouse action command enums, snapping configuration, virtual desktop behavior.
- **Integration role:** Central localization surface for everyday window-management policy settings.
- **Risks:** Very large and mixed-era catalog; many fuzzy/legacy strings can invert meaning of interaction policies; focus-policy descriptions are nuanced and high-impact if mistranslated.
- **Study notes:** Prioritize correctness for focus policies and action verbs (“activate/raise/lower/pass click”), then snapping/placement labels, then PiP corner/margin strings for completeness.

