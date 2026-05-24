# Research: sources/desktop/kwin/po/hne/kcm_kwin_virtualdesktops.po

Source group: `group-011028-faaec005ee44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/hne/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization catalog for KWin’s Virtual Desktops settings module (desktop naming, layout rows, add/remove/rename, wrap navigation, per-screen switching, animation/OSD toggles).
- **Important symbols/configuration:** PO header shows `Language: hne`, `Plural-Forms: nplurals=2; plural=(n!=1);`; source references point to `desktopsmodel.cpp` and `ui/main.qml`; several entries are `#, fuzzy` or empty `msgstr`.
- **Dependencies:** KDE i18n/`gettext` pipeline, KWin Virtual Desktop KCM backend (`desktopsmodel.cpp`), QML UI (`ui/main.qml`), compositor error paths.
- **Integration role:** Provides runtime UI text in this locale for the Virtual Desktops KCM; missing strings fall back to source language.
- **Risks:** Very old translation revision date (2009) vs modern POT date (2026) suggests drift; many untranslated/error strings can produce mixed-language UI; fuzzy pluralized “Desktop %1” may be semantically stale.
- **Study notes:** Prioritize translating compositor error messages and core action labels (`Add Desktop`, `Rename`, `Remove`) because they directly affect usability and failure handling.

## `sources/desktop/kwin/po/hne/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decoration KCM, including titlebar button configuration, border-size labels, theme management, and `kwin-applywindowdecoration` CLI messaging.
- **Important symbols/configuration:** Strings map to `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `ui/*.qml`, `utils.cpp`, and `kwin-applywindowdecoration.cpp`; many new button concepts exist (e.g., hide from screenshots/recordings); several `fuzzy` entries and empty `msgstr`.
- **Dependencies:** KDE translation system, KWin decoration/theme subsystem (Aurorae themes), QML configuration UIs, command-line apply tool.
- **Integration role:** Supplies translated UI and CLI feedback for choosing/applying decoration themes and titlebar behavior.
- **Risks:** Heavy untranslated surface in interactive flows (“Get New…”, tooltips, apply/failure messages) can confuse users; stale legacy translations may mismatch current terminology; obsolete `#~` entries indicate significant historical UI churn.
- **Study notes:** Validate terminology consistency for button actions and border-size scale; check `kwin-applywindowdecoration` success/failure strings first, since they are user-facing diagnostics.

## `sources/desktop/kwin/po/hne/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor (rule matching criteria, apply modes, property categories, import/export, detection workflow).
- **Important symbols/configuration:** Key rule semantics are visible in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.) and `rulesmodel.cpp` (matching fields, size/position, arrangement, appearance/fixes); UI comes from `ui/*.qml`; plural entries exist (`%1 selected`, `After %1 seconds`) with empty translations.
- **Dependencies:** KWin rules engine/models, QML editor components, KDE i18n plural/context handling.
- **Integration role:** Enables localized authoring of per-window/per-app behavior policies, including advanced focus/compositing/tearing/screenshot-hiding controls.
- **Risks:** Missing translations in warning/tooltips can cause incorrect rule configuration; fuzzy legacy mappings around core fields (`Window matching`, class/title/role) increase misconfiguration risk; old revision date vs 2026 POT indicates semantic drift.
- **Study notes:** Highest-value review area is explanatory tooltips/warnings (focus protection, ignore geometry, global shortcuts) because they encode behavior contracts users rely on.

## `sources/desktop/kwin/po/hne/kcmkwm.po`
- **Purpose:** Localization for the broader KWin Window Behavior module (focus policy, titlebar/window mouse actions, movement snap zones, advanced placement, and picture-in-picture corner/margin).
- **Important symbols/configuration:** Extensive `kcfg_*` keys in `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui` describe configurable behavior; `main.cpp` defines tab structure (`Focus`, `Titlebar Actions`, `Window Actions`, `Movement`, `Advanced`, `Picture-in-picture`); `windows.cpp` contains policy descriptions/warnings.
- **Dependencies:** Qt Designer `.ui` forms, KConfigXT bindings (`kcfg_*`), KWin behavior engine, KDE i18n.
- **Integration role:** Localized text for high-impact window-management defaults and interaction model selection.
- **Risks:** Mixed translated/untranslated labels across dense settings can lead to unsafe or unintended behavior choices (focus stealing, raise-on-hover, modifier-click actions); fuzzy entries and obsolete `#~` blocks suggest long-term maintenance lag.
- **Study notes:** Review focus-policy descriptions and warnings first (they are decision-critical), then action mappings for click/wheel/modifier combinations to prevent user input-model confusion.

