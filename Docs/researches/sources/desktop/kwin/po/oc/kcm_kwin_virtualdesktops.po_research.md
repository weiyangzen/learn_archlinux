# Research: sources/desktop/kwin/po/oc/kcm_kwin_virtualdesktops.po

Source group: `group-011102-7c1ee44495dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/oc/kcm_kwin_virtualdesktops.po`
- **Purpose:** Occitan (`oc`) localization catalog for the KWin Virtual Desktops KCM (settings UI + model/runtime errors).
- **Important symbols/configuration:** `Project-Id-Version: kcm_kwindesktop`; `Plural-Forms: nplurals=2; plural=(n > 1);`; source anchors in `desktopsmodel.cpp` and `ui/main.qml`; includes pluralized desktop naming (`Desktop %1`), compositor error messages, and desktop-layout/navigation options.
- **Dependencies:** KDE i18n/gettext pipeline, KCM QML UI, compositor-backed desktop model APIs.
- **Integration role:** Supplies user-facing strings for adding/renaming/removing desktops, row layout, wrap navigation, per-screen switching, animation/OSD toggles.
- **Risks:** Many empty `msgstr` and `fuzzy` entries; very old `PO-Revision-Date` (2008) vs `POT-Creation-Date` (2026) indicates high drift and likely mixed-language UI.
- **Study notes:** Prioritize untranslated warnings/errors and action buttons first; verify plural handling of `Desktop %1`; check legacy `#~` entries to avoid reintroducing removed wording.

## FILE: `sources/desktop/kwin/po/oc/kcm_kwindecoration.po`
- **Purpose:** Occitan translations for Window Decoration KCM, including titlebar button configuration and decoration theme application tool messaging.
- **Important symbols/configuration:** Strings from `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`; border-size labels and titlebar button semantics (menu, maximize, screenshot-hiding button, etc.).
- **Dependencies:** KWin decoration/theme subsystem (Aurorae themes), KCM QML frontend, CLI helper for applying themes.
- **Integration role:** Covers both interactive settings UI and command-line feedback for theme resolution/application/listing.
- **Risks:** Significant untranslated modern strings (privacy/screenshot hiding, tooltips, CLI diagnostics); older fuzzy mappings from unrelated legacy terms can mislabel controls.
- **Study notes:** Validate consistency of button/action terminology across KCMs; review the “pointer theme” success string contextually (appears in window-decoration tool text and may need source-level check).

## FILE: `sources/desktop/kwin/po/oc/kcm_kwinrules.po`
- **Purpose:** Occitan catalog for the KWin Window Rules editor (per-app/per-window matching and property enforcement).
- **Important symbols/configuration:** Core rule modes in `optionsmodel.cpp` (`Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`); large property matrix in `rulesmodel.cpp` (matching keys, size/position, arrangement, appearance/fixes, layers, focus, capture privacy); import/export/editor UI in `ui/*.qml`.
- **Dependencies:** KWin rules engine, KCM data models, QML rule editor, rule file format (`*.kwinrule`).
- **Integration role:** Text directly shapes how users define matching criteria and enforcement semantics for window behavior.
- **Risks:** Untranslated/fuzzy explanatory tooltips can cause incorrect rule semantics (especially force vs apply-once behavior, focus controls, geometry overrides).
- **Study notes:** Treat long tooltip strings as high-priority because they encode behavior contracts; cross-check naming parity with `rulesettings.kcfg` keys in core `kwin.po`.

## FILE: `sources/desktop/kwin/po/oc/kcmkwm.po`
- **Purpose:** Occitan translations for general KWin window-management behavior KCM (focus, titlebar/window actions, movement/snapping, advanced, picture-in-picture).
- **Important symbols/configuration:** UI-heavy entries from `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; many `kcfg_*` controls for click behavior, modifier actions, placement policy, focus stealing level, snap zones, multi-screen focus, PiP corner/margin.
- **Dependencies:** KConfigXT-backed KCM settings, KWin input/focus/window-placement policies, UI tabs wired by `main.cpp`.
- **Integration role:** Primary control surface for default global WM interaction model.
- **Risks:** Numerous empty/fuzzy strings across behavior enums and warnings; mistranslation here can lead to misconfigured core interaction patterns.
- **Study notes:** Verify terminology consistency for “activate/raise/lower/focus” across all click contexts; ensure warning text for focus-policy incompatibilities remains explicit.

## FILE: `sources/desktop/kwin/po/oc/kwin.po`
- **Purpose:** Main Occitan translation domain for KWin runtime, helpers, effects/plugins, debug console, shortcuts/actions, rule schema labels, Wayland/X11 messaging, and system dialogs.
- **Important symbols/configuration:** Broad coverage from core (`main*.cpp`, `useractions.cpp`, `virtualdesktops.cpp`, `workspace.cpp`), diagnostics (`debug_console*`), helpers (`killer`, `dialoghelper`), Wayland/Xwayland/output management, screencast/screenshot, and many plugin config UIs; includes `rulesettings.kcfg`/`rulebooksettingsbase.kcfg` labels that mirror rule-engine fields.
- **Dependencies:** Nearly all KWin subsystems plus Qt/KDE i18n stack, Wayland/X11 backends, PipeWire, effects framework, KRunner integration.
- **Integration role:** Central localization surface for operational UX, troubleshooting UX, and command/action discoverability.
- **Risks:** Very high translation debt (many empty/fuzzy entries) with 2026 POT and 2008 PO revision; risk of partial English UI in critical dialogs (termination, output errors, security prompts, input capture).
- **Study notes:** Prioritize safety/decision dialogs, error paths, and action names first; maintain exact technical tokens (e.g., `Alt+Tab`, `V120`, option names) while localizing surrounding prose; reconcile legacy `#~` strings carefully during sync.

