# Research: sources/desktop/kwin/po/sk/kcm_kwin_virtualdesktops.po

Source group: `group-011152-7791d26a5a25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/sk/kcm_animations.po`
- **Purpose:** Slovak localization for KWin’s Animations KCM (`ui/AnimationComboBox.qml`, `ui/main.qml`), covering global speed and per-effect controls.
- **Important symbols/config:** Standard PO header with `Plural-Forms` for Slovak; strong use of `msgctxt` (`@label:listbox`, `@info:tooltip`, `Animation speed`) to disambiguate UI strings.
- **Dependencies:** KDE i18n pipeline (`kde-format`, `kde-kuit-format`), QML UI keys, KWin effects metadata.
- **Integration role:** Supplies runtime Slovak strings for System Settings’ animation pane.
- **Risks:** Tooltip text references GTK behavior and accessibility/security implications; translation quality here affects user understanding of cross-toolkit behavior.
- **Study notes:** Revision date (2026-04-11) is close to POT (2026-04-23), suggesting relatively fresh coverage.

### `sources/desktop/kwin/po/sk/kcm_kwin_effects.po`
- **Purpose:** Slovak strings for Desktop Effects listing/config UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Includes action labels (`Get New…`, filter controls) and author/license metadata formatting.
- **Dependencies:** KNewStuff (“Get New…”), effect plugin metadata, QML effect cards.
- **Integration role:** Localizes effect browsing and filtering in KWin effects KCM.
- **Risks:** `PO-Revision-Date` (2023-11-11) is much older than POT (2025-11-17), so newer source strings may be missing/stale.
- **Study notes:** Many `#~` obsolete entries indicate UI evolution and potential terminology drift.

### `sources/desktop/kwin/po/sk/kcm_kwin_scripts.po`
- **Purpose:** Slovak localization for KWin Scripts KCM and script import/uninstall flows (`module.cpp`, `ui/main.qml`).
- **Important symbols/config:** Error/success templates with `%1` placeholders; file filter for `*.kwinscript`; destructive action tooltip (`Delete…`).
- **Dependencies:** KPackage/script installer service, QML management UI, KWin scripting subsystem.
- **Integration role:** User-facing text for script lifecycle management in System Settings.
- **Risks:** Old revision (2023) vs POT (2025) can leave untranslated/new strings; import failure message clarity is critical for debugging permissions/conflicts.
- **Study notes:** Translation preserves placeholder semantics and multiline error format.

### `sources/desktop/kwin/po/sk/kcm_kwin_virtualdesktops.po`
- **Purpose:** Slovak strings for Virtual Desktops KCM, including grid layout, rename/add/remove, switching animation/OSD options.
- **Important symbols/config:** Pluralized desktop naming in `desktopsmodel.cpp`; compositor error messages; conflict warning when external changes occur.
- **Dependencies:** KWin compositor IPC/state sync, QML desktop model/editor.
- **Integration role:** Localized control surface for desktop count/layout/navigation behavior.
- **Risks:** PO revision (2023) trails POT (2026), increasing chance of stale or missing strings around newer options.
- **Study notes:** Strong operational/error messaging present; useful for tracing compositor interaction points (`connect`, `save`, `request info` failures).

### `sources/desktop/kwin/po/sk/kcm_kwindecoration.po`
- **Purpose:** Slovak localization for Window Decoration KCM, titlebar button editor, and CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Rich button-name catalog (`buttonsmodel.cpp`), border-size labels (`utils.cpp`), and theme-apply command messages.
- **Dependencies:** Aurorae/theme metadata resolution, QML drag/drop titlebar editor, KNewStuff for downloading themes.
- **Integration role:** Provides UI/CLI text for selecting decoration themes and configuring titlebar controls.
- **Risks:** Translation includes security/privacy-relevant UI (“Hide from screenshots…”), so wording accuracy matters; one message references “pointer theme” in this module, which is semantically suspicious and worth source-side verification.
- **Study notes:** Large legacy `#~` block documents long-term feature/label changes.

### `sources/desktop/kwin/po/sk/kcm_kwinrules.po`
- **Purpose:** Slovak localization for Window Rules KCM (matching logic, property actions, import/export, rule editor).
- **Important symbols/config:** Core policy vocabulary (`Apply initially`, `Force`, `Remember`, `Do not affect`), extensive tooltips explaining behavior semantics.
- **Dependencies:** Rules model/options model C++ backend, QML editor widgets, `.kwinrule` import/export format.
- **Integration role:** Critical localization layer for advanced per-window behavior automation.
- **Risks:** Several likely quality issues visible: untranslated `msgstr` (`No properties match "%1"`), potentially incorrect translation (`Critical notification` mapped to unrelated text), and possibly mismatched placeholder text around “No properties left to add.”
- **Study notes:** High-complexity module; translation correctness directly affects user comprehension of nontrivial rule precedence and focus behavior.

### `sources/desktop/kwin/po/sk/kcm_kwintabbox.po`
- **Purpose:** Slovak strings for task/window switcher (Alt+Tab) configuration, preview tool, filtering, shortcuts, and visualization behavior.
- **Important symbols/config:** Dual profiles (`Main`, `Alternative`), filtering scopes (desktops/activities/screens/minimized state), shortcut labels.
- **Dependencies:** Tabbox effect backends, QML/Qt UI (`main.ui`), shortcut settings module.
- **Integration role:** Localizes both switcher behavior controls and preview/testing tools.
- **Risks:** At least one string remains English in `msgstr` (“The time in milliseconds…”), indicating partial untranslated content.
- **Study notes:** Contains both CLI preview utility text and full settings UI text, useful for mapping all switcher entry points.

### `sources/desktop/kwin/po/sk/kcm_kwinxwayland.po`
- **Purpose:** Slovak localization for XWayland security/compatibility policy KCM (keyboard/mouse listening and input-control permissions).
- **Important symbols/config:** Security tier options (`Prohibited` → `Always allowed`), explicit risk warnings, allowed-app management UI.
- **Dependencies:** XWayland compatibility layer, permission policy backend, QML settings page.
- **Integration role:** User-facing policy explanation and controls for legacy X11 behavior under Wayland.
- **Risks:** Security-critical text must stay precise; mistranslation could lead to unsafe user choices.
- **Study notes:** Revision (2023) older than POT (2026), so review for newly added policy strings is advisable.

### `sources/desktop/kwin/po/sk/kcm_virtualkeyboard.po`
- **Purpose:** Slovak strings for selecting virtual keyboard backend and auto-show policy.
- **Important symbols/config:** Option set (`Never`, touch/tablet, touch+tablet+mouse), explicit “None” backend semantics.
- **Dependencies:** Virtual keyboard plugin registry, KCM backend (`kcmvirtualkeyboard.cpp`), QML selector UI.
- **Integration role:** Localization for input-method behavior in Plasma/KWin session.
- **Risks:** Very old revision date (2021) vs POT (2026) suggests high staleness risk.
- **Study notes:** Small file, good candidate for quick completeness audit.

### `sources/desktop/kwin/po/sk/kcmkwincommon.po`
- **Purpose:** Shared Slovak localization for common KWin KCM components (effects categories, scripted config loader errors).
- **Important symbols/config:** Category headers (`Accessibility`, `Window Management`, animation categories) and package/metadata error messages.
- **Dependencies:** Effects model and generic scripted config loader (`metadata.json` validation).
- **Integration role:** Cross-module vocabulary and diagnostics reused by multiple KWin settings pages.
- **Risks:** Shared strings amplify impact of mistakes across modules.
- **Study notes:** PO revision (2023) lags POT (2026), but content appears compact and structured.

### `sources/desktop/kwin/po/sk/kcmkwinscreenedges.po`
- **Purpose:** Slovak localization for active screen edges/corners and touch-edge gestures.
- **Important symbols/config:** Action catalog (`Peek at Desktop`, `Overview`, `Present Windows`, switcher toggles), timing/barrier controls, edge-switch policy.
- **Dependencies:** Edge trigger backend (`main.cpp`, `touch.cpp`), Qt UI forms (`main.ui`, `touch.ui`), compositor/screen topology behavior.
- **Integration role:** Localizes ergonomic and multi-monitor edge behavior settings.
- **Risks:** Some `msgstr` remain in English (`whatsThis` and tooltips for corner/edge barrier), showing incomplete translation in user-help text.
- **Study notes:** Mix of mouse-edge and touch-swipe workflows; useful for understanding trigger semantics and cooldown model.

### `sources/desktop/kwin/po/sk/kcmkwm.po`
- **Purpose:** Slovak localization for broad Window Behavior KCM: focus policy, mouse/titlebar actions, movement/snapping, advanced placement, PiP.
- **Important symbols/config:** Large matrix of action enums (activate/raise/lower/move/resize/minimize/menu), focus-stealing levels, placement strategies, snap-zone pixel settings.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), KWin window-management policy backend.
- **Integration role:** Core localization for classic KWin behavior tuning, spanning several tabs/modules.
- **Risks:** High string volume and nuanced semantics increase mistranslation risk; some legacy wording indicates historical drift and possible inconsistency.
- **Study notes:** Strong source for mapping KWin’s policy model to user-facing controls; includes rich explanatory text in `windows.cpp` descriptions.

