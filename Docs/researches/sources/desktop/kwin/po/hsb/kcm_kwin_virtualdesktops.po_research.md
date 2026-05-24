# Research: sources/desktop/kwin/po/hsb/kcm_kwin_virtualdesktops.po

Source group: `group-011032-d6b93c46f798`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/hsb/kcm_kwin_virtualdesktops.po`
- **Purpose:** Upper Sorbian (`hsb`) localization catalog for the Virtual Desktops KCM (settings UI + model errors).
- **Important symbols/config:** PO header with `Plural-Forms: nplurals=4`; key strings from `desktopsmodel.cpp` and `ui/main.qml` (desktop naming, add/remove/rename, rows, wrap navigation, per-screen switching, animation/OSD toggles, layout indicators).
- **Dependencies:** KDE i18n system (`kde-format`, `msgctxt`, pluralized `msgid_plural`), QML UI, compositor-facing model logic.
- **Integration role:** Supplies translated runtime text for virtual desktop management and compositor error reporting inside System Settings.
- **Risks:** Many empty `msgstr` values and `#, fuzzy` entries; old revision date (2008) vs POT date (2026) implies major translation lag and likely English fallback.
- **Study notes:** Compare with current `desktopsmodel.cpp`/`ui/main.qml` to prioritize missing strings and verify plural handling for `%1`.

## `sources/desktop/kwin/po/hsb/kcm_kwindecoration.po`
- **Purpose:** Upper Sorbian localization for KWin window decoration KCM, titlebar button editor, and `kwin-applywindowdecoration` CLI text.
- **Important symbols/config:** Button labels in `declarative-plugin/buttonsmodel.cpp`; border size names in `utils.cpp`; titlebar config options in QML; theme apply/list/error messages in `kwin-applywindowdecoration.cpp`.
- **Dependencies:** KDE KCM/QML UI, Aurorae theme resolution path, i18n contexts (`@action:button`, `@info:tooltip`, etc.).
- **Integration role:** Localizes both GUI customization flows and command-line feedback for applying/listing decoration themes.
- **Risks:** Many untranslated/fuzzy strings; possible terminology drift across old/new UI (“Get New…”, screenshot-hiding button); one message mentions “pointer theme” in decoration tool context, worth upstream sanity check.
- **Study notes:** Audit fuzzy entries that were previously mapped to generic “Desktop %1” text; verify consistency of “window border size” vocabulary across KCM and utils.

## `sources/desktop/kwin/po/hsb/kcm_kwinrules.po`
- **Purpose:** Upper Sorbian localization for the KWin Window Rules KCM (rule matching, property overrides, import/export).
- **Important symbols/config:** Extensive rule taxonomy in `rulesmodel.cpp`; policy modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); editor and file dialogs in QML (`Add Property...`, `Detect Window Properties`, export selection).
- **Dependencies:** Rules engine model + QML editor + KConfig-backed rule semantics; rich tooltip text (`kde-kuit-format`) describing behavior and edge cases.
- **Integration role:** User-facing layer for creating persistent per-window/per-app behavior rules that map to KWin rule properties.
- **Risks:** Large untranslated surface and fuzzy markers; nuanced tooltip guidance may be lost if untranslated; plural forms for selection/delay strings need careful validation.
- **Study notes:** Cross-check this catalog against `rulesettings.kcfg` labels (seen in `kwin.po`) to ensure terminology alignment between KCM editor and underlying rule keys.

## `sources/desktop/kwin/po/hsb/kcmkwm.po`
- **Purpose:** Upper Sorbian localization for KWin window behavior KCM (focus, titlebar/window actions, movement, advanced, PiP).
- **Important symbols/config:** UI-driven options in `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; includes focus policy variants, click/wheel mappings, snapping zones, virtual desktop activation behavior.
- **Dependencies:** Qt Designer `.ui` forms, KConfig-bound widgets (`kcfg_*` keys), explanatory `whatsThis` text for behavior semantics.
- **Integration role:** Translates core interaction-policy settings that directly affect daily window management behavior.
- **Risks:** Strongly outdated translation baseline (2008) with many fuzzy/empty entries; behavior-critical text (focus stealing, activation policy) may appear in English and reduce clarity.
- **Study notes:** Prioritize translation of options that alter safety/usability (focus policies, raise behavior, modifier key actions) to reduce misconfiguration risk.

## `sources/desktop/kwin/po/hsb/kwin.po`
- **Purpose:** Main Upper Sorbian localization catalog for KWin runtime: compositor/backends, debug console, helpers, plugins/effects, window actions, virtual desktops, rules metadata.
- **Important symbols/config:**  
  - Backend/runtime messages (`wayland_output`, `x11_windowed_backend`, compositor resets, ICC profile validation).  
  - Debug console event vocabulary (pointer/keyboard/touch/gesture/tablet).  
  - Helper tools (`dialoghelper`, `killer`) and “Not Responding” flows.  
  - Plugin KCM/effect strings (overview, windowview, screencast, blur, night light, zoom, etc.).  
  - Rule schema labels from `rulebooksettingsbase.kcfg` and `rulesettings.kcfg`.  
  - User action/menu command labels in `useractions.cpp`.
- **Dependencies:** Broad KWin stack (Wayland/X11 backends, plugins, KCMs, helpers, QML, KConfig schemas) and KDE i18n infrastructure.
- **Integration role:** Central localization layer for almost all visible KWin runtime and configuration text.
- **Risks:** Very large untranslated/fuzzy backlog; high chance of mixed-language UX; potential stale terminology for newer Wayland, screencast, input-capture, and security prompts.
- **Study notes:** Treat this as the anchor catalog for consistency. Reconcile repeated concepts across modules (desktop/screen/window actions, focus terms, rule names) before bulk translation updates.

