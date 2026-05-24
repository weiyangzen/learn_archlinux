# Research: sources/desktop/kwin/po/si/kcm_kwin_virtualdesktops.po

Source group: `group-011150-dc3cdd731e8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/si/kcm_kwin_virtualdesktops.po`

- **Purpose**: Sinhala (`si`) localization catalog for KWin Virtual Desktops KCM UI and related error/status text.
- **Important symbols/config**:
  - Header shows very old translation revision (`2009-10-31`) vs recent POT (`2026-04-14`).
  - `Plural-Forms: nplurals=2; plural=(n != 1);` controls plural selection.
  - Contextual strings (`msgctxt`) for UI semantics (buttons, tooltips, labels).
  - `#, fuzzy` markers indicate uncertain/needs-review translations.
- **Dependencies**: KDE i18n/gettext pipeline; source keys come from `desktopsmodel.cpp` and `ui/main.qml`.
- **Integration role**: Supplies translated labels/errors for desktop count, layout rows, navigation wrapping, animation/OSD options, and compositor error messages.
- **Risks**:
  - Many untranslated `msgstr ""` entries for newer UI.
  - Fuzzy legacy entries may produce low-quality wording.
  - Behavioral warning text (external changes overwrite) is currently untranslated.
- **Study notes**: Prioritize translating operational/error strings first (`compositor` failures), then settings labels/tooltips affecting discoverability.

---

## FILE: `sources/desktop/kwin/po/si/kcm_kwindecoration.po`

- **Purpose**: Sinhala localization for KWin Window Decoration KCM (theme selection, titlebar buttons, border size, decoration tooling).
- **Important symbols/config**:
  - POT date `2026-05-14`; PO revision still `2009`.
  - Rich button/action vocabulary from `declarative-plugin/buttonsmodel.cpp` (e.g., keep above/below, screenshot hiding).
  - CLI helper strings from `kwin-applywindowdecoration.cpp` include theme resolution, apply/list errors.
  - Border-size labels mapped in `utils.cpp`.
- **Dependencies**: KWin decoration KCM, Aurorae theme handling, QML UI (`ui/*.qml`), gettext contexts.
- **Integration role**: Localizes both GUI config flow and command-line apply tool messaging.
- **Risks**:
  - Large number of untranslated modern entries, including security/privacy-related button text.
  - One string appears semantically inconsistent: success text says “pointer theme” in window-decoration tool context (likely upstream string issue worth verifying).
  - Many obsolete `#~` strings indicate significant UI evolution; old translations are not active.
- **Study notes**: Validate terminology consistency for “titlebar”, “window menu”, and privacy-related controls; review fuzzy entries around border-size naming.

---

## FILE: `sources/desktop/kwin/po/si/kcm_kwinrules.po`

- **Purpose**: Sinhala localization for KWin Window Rules editor (matching conditions + per-property enforcement policy).
- **Important symbols/config**:
  - Broad rule-action model reflected in strings from `rulesmodel.cpp` and `optionsmodel.cpp`.
  - Core policy modes explicitly present: `Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`.
  - Extensive grouped categories: *Window matching*, *Size & Position*, *Arrangement & Access*, *Appearance & Fixes*.
  - Import/export UX strings (`*.kwinrule`) in QML UI.
- **Dependencies**: KWin rules engine, QML editor (`RulesEditor.qml`, `ValueEditor.qml`), KDE shortcut and desktop/activity concepts.
- **Integration role**: Provides localized guidance/tooltips for high-impact behavior overrides (focus, geometry, layer, compositing, screenshots visibility).
- **Risks**:
  - Many new explanatory tooltips are untranslated, reducing safe use of advanced rules.
  - Some existing Sinhala translations appear semantically off (example: “Application settings for %1” line translation text does not match source meaning).
  - Missing translations in plural/select strings can degrade rule export/editor usability.
- **Study notes**: Highest-value translation targets are warning/tooltips for focus stealing, geometry override, and global-shortcut blocking due to behavioral side effects.

---

## FILE: `sources/desktop/kwin/po/si/kcm_kwintabbox.po`

- **Purpose**: Sinhala localization for KWin task switcher (Alt+Tab/tabbox) configuration and layout preview tooling.
- **Important symbols/config**:
  - Header revision `2011` vs POT `2026-04-14` implies long drift.
  - Strings span both runtime preview utility (`layoutpreview.cpp`) and config UI (`main.ui`, `shortcutsettings.cpp`).
  - Key configuration axes: content inclusion (“Peek at Desktop”), sort order, filters (desktop/activity/screen/minimization), visualization, delay, display screen.
- **Dependencies**: Tabbox QML layouts, KDE shortcut system, desktop effects, multi-screen handling.
- **Integration role**: Localizes the full switcher setup path including shortcut names for normal/alternative/current-app traversal.
- **Risks**:
  - Many recent options untranslated (screen selection, delays, filter group text), making complex setup harder.
  - Fuzzy legacy mappings may preserve outdated wording (“Current Desktop” reused where semantics changed).
- **Study notes**: Verify consistency between “current application” traversal actions and UI labels; prioritize translation of filter/scope options to avoid misconfiguration.

---

## FILE: `sources/desktop/kwin/po/si/kcmkwinscreenedges.po`

- **Purpose**: Sinhala localization for KWin Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/config**:
  - Very old PO revision (`2007`) with POT `2026-03-20`.
  - Action registry in `main.cpp`/`touch.cpp` includes desktop peek, lock, KRunner, overview/grid, present windows scopes, and window-switch toggles.
  - Timing/behavior controls in `main.ui`: activation delay, reactivation delay, edge/corner barriers, fullscreen behavior.
- **Dependencies**: KWin edge activation framework, touch gesture handling, Plasma actions, multi-screen pointer barrier logic.
- **Integration role**: Localized control surface for mapping edge/corner/touch gestures to workspace actions.
- **Risks**:
  - Many critical option labels/tooltips untranslated (barriers, quarter tiling trigger zone).
  - Outdated translations may reference old concepts and miss modern actions (“Overview”, “Grid”).
- **Study notes**: Translate action names and delay/barrier descriptions first; these directly affect user understanding of gesture-trigger reliability.

---

## FILE: `sources/desktop/kwin/po/si/kcmkwm.po`

- **Purpose**: Sinhala localization for KWin Window Behavior KCM (focus policy, titlebar/window mouse actions, movement/snap, advanced placement, PiP behavior).
- **Important symbols/config**:
  - Multi-tab module represented by `main.cpp`: Focus, Titlebar Actions, Window Actions, Movement, Advanced, Picture-in-picture.
  - Extensive action enumerations across `actions.ui`/`mouse.ui` for click/wheel/modifier combinations.
  - Focus semantics documented in `windows.cpp` (click-to-focus variants, focus-follows-mouse variants, strict-under-mouse caveats).
  - Placement and snapping parameters in `advanced.ui`/`moving.ui`; PiP corner + margin in `pip.ui`.
- **Dependencies**: KWin focus manager, input handling, multi-screen behavior, snapping/placement engine, KDE config binding (`kcfg_*` keys).
- **Integration role**: Primary localization surface for low-level window-management behavior and defaults.
- **Risks**:
  - Mixed translation quality: many strings still English/untranslated; some fuzzy legacy terms.
  - High-impact explanatory text (focus-stealing warnings and policy nuances) partly untranslated can cause incorrect policy choices.
  - Old obsolete blocks are large, indicating heavy historical churn and potential terminology inconsistency.
- **Study notes**: Treat this file as priority for QA because mistranslation here changes user mental model of core window behavior (focus, raise/lower, snapping, activation).

