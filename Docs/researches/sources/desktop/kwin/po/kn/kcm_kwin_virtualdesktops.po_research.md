# Research: sources/desktop/kwin/po/kn/kcm_kwin_virtualdesktops.po

Source group: `group-011066-14e77865d80e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/kn/kcm_kwin_virtualdesktops.po`
- **Purpose:** Kannada localization for KWin Virtual Desktops KCM (desktop grid rows, add/rename/remove desktop, wrap navigation, compositor error messages).
- **Important symbols/config:** `msgctxt` usage is strong (`@action:button`, `@info:tooltip`), pluralized `"Desktop %1"` with `msgid_plural`, `Plural-Forms: nplurals=2; plural=n != 1;`, and multiple new strings tied to `desktopsmodel.cpp` and `ui/main.qml`.
- **Dependencies:** KDE i18n/Gettext PO pipeline; runtime strings consumed by KCM C++ (`desktopsmodel.cpp`) and QML (`ui/main.qml`).
- **Integration role:** Provides user-facing text for desktop layout/settings UI and compositor failure paths.
- **Risks:** Many untranslated `msgstr ""`; some `#, fuzzy` entries may be semantically outdated; very old `PO-Revision-Date` (2010) vs `POT-Creation-Date` (2026-04-14) indicates drift.
- **Study notes:** Prioritize translating empty compositor error strings and safety warning about external changes; verify plural handling and terminology consistency for “Virtual desktop(s)” vs legacy “ಗಣಕತೆರೆ”.

### `sources/desktop/kwin/po/kn/kcm_kwindecoration.po`
- **Purpose:** Kannada localization for window decoration KCM, including titlebar button configuration and CLI helper messages (`kwin-applywindowdecoration`).
- **Important symbols/config:** Button model strings (`Window menu`, `Application menu`, `Hide from screenshots...`), border size labels from `utils.cpp`, and many operational CLI messages (theme resolution/apply/list/failure).
- **Dependencies:** KDE localization stack; KCM QML (`ui/*.qml`), declarative plugin (`buttonsmodel.cpp`), helper executable text output.
- **Integration role:** Localizes both GUI settings and command-line feedback for applying KWin decoration themes.
- **Risks:** Heavy untranslated coverage; fuzzy mappings from old terminology; one suspicious source string says “Successfully applied the pointer theme” in window-decoration tool context (likely upstream text mismatch, worth checking).
- **Study notes:** Review security/privacy wording consistency for screenshot-hiding feature across titlebar UI and rules KCM; validate border-size terminology consistency with other PO files.

### `sources/desktop/kwin/po/kn/kcm_kwinrules.po`
- **Purpose:** Kannada localization for KWin window rules editor (matching criteria, rule actions, import/export, property forcing modes).
- **Important symbols/config:** Rich rule-mode vocabulary in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.); large property catalog in `rulesmodel.cpp` (geometry, activities, layer, adaptive sync, screenshot hiding, focus policies); multi-string UI workflow in `ui/RulesEditor.qml` and `ui/main.qml`.
- **Dependencies:** KDE i18n with mixed C++/QML UI; relies on precise terminology for advanced behavior and tooltips.
- **Integration role:** Critical for advanced per-window behavior configuration; governs how users understand potentially disruptive rule semantics.
- **Risks:** High ambiguity risk from untranslated and fuzzy entries in safety-critical descriptions; very dense tooltips can lose meaning if partially translated; old translation baseline (2008) vs 2026 template.
- **Study notes:** Prioritize translating warning/tooltip strings first (focus stealing, geometry override, unmanaged window). Keep consistent terms for “Virtual desktop(s)”, “Activities”, “Screen”, and action strengths.

### `sources/desktop/kwin/po/kn/kcm_kwintabbox.po`
- **Purpose:** Kannada localization for Task Switcher (Alt+Tab/tabbox) settings and layout preview helper.
- **Important symbols/config:** Strings span preview executable options (`layoutpreview.cpp`), settings tabs (`Main`, `Alternative`), filtering dimensions (desktop/activity/screen/minimization), visualization toggles, and shortcut labels (`Walk Through Windows...` variants).
- **Dependencies:** KDE Gettext integration across Qt UI (`main.ui`) and C++ settings/preview code.
- **Integration role:** Controls discoverability and usability of window-switching behavior, including multi-screen and current-app variants.
- **Risks:** Numerous untranslated labels in core settings/shortcuts; fuzzy historical translations may not match current feature model (activities/screens now first-class).
- **Study notes:** Verify naming consistency for “Peek at Desktop”, “Current application”, and “Alternative” switcher actions; ensure shortcut descriptions remain distinguishable between normal and alternative modes.

### `sources/desktop/kwin/po/kn/kcmkwinscreenedges.po`
- **Purpose:** Kannada localization for Active Screen Edges/Corners and touch-edge gestures.
- **Important symbols/config:** Action catalog in `main.cpp`/`touch.cpp` (`No Action`, `Present Windows`, `Overview`, `Grid`, window-switch toggles), plus behavior tuning in `main.ui` (activation delay, cooldown, corner/edge barrier, fullscreen behavior, tiling triggers).
- **Dependencies:** KDE i18n for desktop-edge and touch-edge KCM UIs; depends on precise action labels shared with KWin effects/features.
- **Integration role:** Translates edge-triggered behavior setup that directly affects navigation/window-management ergonomics.
- **Risks:** Key action names and explanatory strings still untranslated; terminology drift between older “Show Desktop” and newer “Peek at Desktop/Overview/Grid”.
- **Study notes:** Harmonize action names with tabbox/kwm modules where features overlap; prioritize barrier/latency descriptions since they impact accessibility and multi-monitor usability.

### `sources/desktop/kwin/po/kn/kcmkwm.po`
- **Purpose:** Kannada localization for core KWin window behavior KCM (focus, titlebar/window actions, movement snapping, advanced placement, picture-in-picture corner/margin).
- **Important symbols/config:** Large set of click/wheel action enums (`Activate`, `Raise`, `Lower`, `Move`, `Resize`, opacity actions), focus policy options (`Click to focus`, `Focus follows mouse`, etc.), placement policies, snap-zone pixel settings, and PiP placement strings.
- **Dependencies:** KDE/Qt UI files (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus explanatory text from `windows.cpp`.
- **Integration role:** Central localization for high-impact window-management defaults and interaction policy explanations.
- **Risks:** Very high stale-translation risk (2008 revision vs 2026 template); many new strings untranslated; fuzzy mappings can mislead users in complex policy tradeoffs (focus stealing, activation desktop behavior).
- **Study notes:** Translate policy-description paragraphs carefully (they encode behavioral contracts). Keep term consistency with `kcm_kwinrules.po` for shared concepts (`Focus stealing prevention`, `Virtual Desktop`, `Raise/Lower`, `Do nothing`).

