# Research: sources/desktop/kwin/po/ne/kcm_kwin_virtualdesktops.po

Source group: `group-011088-33b775774920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ne/kcm_kwin_virtualdesktops.po`

- **Purpose**: Nepali localization catalog for KWin’s Virtual Desktops KCM (settings UI and related model errors).
- **Important symbols/configuration**:  
  - Header shows `Project-Id-Version: kcm_kwindesktop`, `Language: ne`, `Plural-Forms: nplurals=2; plural=n !=1`.  
  - Source anchors: `desktopsmodel.cpp` and `ui/main.qml` strings for rows, add/rename/remove desktop, wrap navigation, per-screen switching, animation/OSD toggles.
  - Runtime/error text includes compositor connection/save/request failures.
- **Dependencies**: KDE i18n/Gettext PO pipeline, KWin desktop model backend, QML KCM UI.
- **Integration role**: Loaded as locale messages for Virtual Desktop settings; affects labels, warnings, and actions shown in Plasma System Settings.
- **Risks**: Many untranslated `msgstr ""` and `fuzzy` entries; some reused old translation text is semantically wrong (e.g., “Add Desktop” mapped to “Desktop %1”). High chance of mixed Nepali/English UI and misleading actions.
- **Study notes**: Obsolete `#~` history shows migration from older desktop module wording; good file for tracking UI evolution from legacy KCM to current QML-based flow.

---

## FILE: `sources/desktop/kwin/po/ne/kcm_kwindecoration.po`

- **Purpose**: Nepali localization for Window Decoration KCM plus `kwin-applywindowdecoration` CLI messages.
- **Important symbols/configuration**:  
  - Button model strings (`declarative-plugin/buttonsmodel.cpp`) for titlebar actions (menu, minimize/maximize/close, keep above/below, screenshot-hiding button, spacer).  
  - `utils.cpp` border-size vocabulary (`No window borders` … `Oversized window borders`).  
  - CLI help/result/error messages in `kwin-applywindowdecoration.cpp` for listing/resolving/applying themes.
- **Dependencies**: KWin decoration backend (Aurorae/themes), declarative/QML UI (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`), KDE i18n runtime.
- **Integration role**: Drives localized theme/border/button customization UX and command-line theme application feedback.
- **Risks**: Significant untranslated/fuzzy coverage; several fuzzy mappings are inaccurate (e.g., “Window menu” mapped to old “Window Decoration”). This can cause user misconfiguration in titlebar button editor.
- **Study notes**: String “Successfully applied the pointer theme %1…” appears inside window-decoration tool text; likely an upstream wording inconsistency worth cross-checking.

---

## FILE: `sources/desktop/kwin/po/ne/kcm_kwinrules.po`

- **Purpose**: Nepali localization for KWin Window Rules editor (per-app/per-window matching and enforcement logic).
- **Important symbols/configuration**:  
  - Rule strategy modes in `optionsmodel.cpp`: `Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`.  
  - Large property taxonomy in `rulesmodel.cpp`: matching (class/title/role/type/tag/hostname), size & position, arrangement/access, appearance/fixes.  
  - Enums for placement, focus levels, window layers/types, desktop/activity scope, and import/export UI in QML.
  - Safety/tooltips explain high-impact behavior (`Ignore global shortcuts`, focus stealing/protection, geometry overrides).
- **Dependencies**: `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, and QML editors (`RulesEditor.qml`, `ValueEditor.qml`, file dialogs).
- **Integration role**: Localization layer for advanced policy editor that writes/loads `.kwinrule` profiles and controls runtime window behavior overrides.
- **Risks**: Many new strings untranslated; complex policy semantics are sensitive to wording. Mislocalized action modes can cause hard-to-debug behavior (unexpected focus, geometry, shortcut blocking). Plural entries like `%1 selected` are empty.
- **Study notes**: This file is semantically dense and should be prioritized for translation QA over cosmetic modules due to direct behavioral impact.

---

## FILE: `sources/desktop/kwin/po/ne/kcmkwm.po`

- **Purpose**: Nepali localization for KWin general window behavior KCM (focus, mouse/titlebar actions, movement/snap, advanced placement, picture-in-picture).
- **Important symbols/configuration**:  
  - Extensive `kcfg_*` keys in `.ui` files (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`).  
  - Focus policy matrix (`Click to focus`, `Focus follows mouse`, strict under-mouse variants) and prevention levels (`None`..`Extreme`).  
  - Mouse/titlebar/frame action mappings (raise/lower/move/resize/menu/minimize/opacity).  
  - Snap zones and PiP corner/margin options.
- **Dependencies**: Qt Designer UI forms, KConfig-backed settings keys, explanatory text from `windows.cpp`.
- **Integration role**: Main localization surface for everyday KWin interaction behavior; directly affects discoverability of core WM controls.
- **Risks**: Old 2007 translation with many fuzzy/untranslated entries against 2026 POT; terminology drift (Xinerama-era phrasing vs modern “screen”) may confuse users. Some source context labels look placeholder-like (e.g., odd `msgctxt`), increasing translation ambiguity.
- **Study notes**: Because this module controls foundational interaction patterns, translation precision here is high priority for usability and supportability.

