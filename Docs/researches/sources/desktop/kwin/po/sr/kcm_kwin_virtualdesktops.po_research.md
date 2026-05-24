# Research: sources/desktop/kwin/po/sr/kcm_kwin_virtualdesktops.po

Source group: `group-011166-a4e97ced4bd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/sr/kcm_kwin_scripts.po`

- **Purpose:** Serbian localization catalog for the KWin Scripts KCM (install/import/remove script UI and related error/success text).
- **Important symbols/config:** Standard PO header (`Language: sr`, `Plural-Forms` with 4 Serbian plural forms), `msgctxt` for disambiguation, and source refs (`module.cpp`, `ui/main.qml`). Contains `#, fuzzy` markers and several empty `msgstr`.
- **Dependencies:** GNU gettext PO tooling; upstream strings from KWin C++/QML (`module.cpp`, `ui/main.qml`).
- **Integration role:** Provides runtime translated UI strings in Plasma System Settings for script management.
- **Risks:** `PO-Revision-Date` (2017) is much older than `POT-Creation-Date` (2025), so newer strings are likely untranslated/fuzzy; potential mixed terminology (“Get New…”, “Delete…” left blank).
- **Study notes:** Prioritize non-empty/fuzzy cleanup for install/remove flows and file filter text consistency (`KWin Script (*.kwinscript)`).

## `sources/desktop/kwin/po/sr/kcm_kwin_virtualdesktops.po`

- **Purpose:** Serbian localization for Virtual Desktops KCM (desktop rows, add/rename/remove, compositor error states, switching visuals/options).
- **Important symbols/config:** Pluralized “Desktop %1”; many UI strings in `ui/main.qml`; compositor error messages in `desktopsmodel.cpp`.
- **Dependencies:** gettext PO; KWin virtual desktop model and compositor-facing code.
- **Integration role:** Localizes core desktop layout/settings workflow in KWin settings.
- **Risks:** Header revision (2014) is far behind POT (2026); many empty translations for critical warnings/errors and controls may degrade Serbian UX.
- **Study notes:** Verify plural forms for numbered desktop labels and ensure warnings about external changes are translated clearly (high-impact data-loss warning text).

## `sources/desktop/kwin/po/sr/kcm_kwindecoration.po`

- **Purpose:** Serbian localization for Window Decoration KCM, including titlebar buttons, border sizes, theme selection, and CLI helper messaging.
- **Important symbols/config:** Strings span `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`; includes newer features like screenshot/recording privacy button.
- **Dependencies:** gettext; KWin decoration plugin/QML UI; `kwin-applywindowdecoration` command interface.
- **Integration role:** Localizes both GUI configuration and CLI feedback for applying decoration themes.
- **Risks:** Old translation timestamp (2015) vs POT (2026); many untranslated operational/error strings (theme resolution/apply failures) can hurt diagnosability.
- **Study notes:** Audit terminology consistency for “window borders” size ladder and confirm CLI messages avoid incorrect wording (one string mentions “pointer theme” in decoration tool context).

## `sources/desktop/kwin/po/sr/kcm_kwinrules.po`

- **Purpose:** Serbian catalog for KWin Window Rules KCM (rule creation, matching semantics, per-property enforcement modes, import/export).
- **Important symbols/config:** Very large rule/property surface from `rulesmodel.cpp`, `optionsmodel.cpp`, and QML editors; extensive `msgctxt` and tooltip text; plural handling for selection counters and delays.
- **Dependencies:** gettext; KWin rule engine models; QML rule editor/import-export UI.
- **Integration role:** Localizes advanced behavior control for matching windows/apps and enforcing geometry/focus/visibility/compositing policies.
- **Risks:** High complexity + many fuzzy/empty entries; mistranslation here can cause users to apply wrong enforcement mode (`Apply initially`, `Force`, `Do not affect`), leading to unintended window behavior.
- **Study notes:** Review all option-mode strings as a set (they are semantically coupled); prioritize tooltips explaining focus stealing, geometry override, and shortcut blocking.

## `sources/desktop/kwin/po/sr/kcm_kwintabbox.po`

- **Purpose:** Serbian localization for task/window switcher (Alt+Tab/tabbox) configuration, preview utility, filtering/sorting, and shortcuts.
- **Important symbols/config:** Mix of C++ (`layoutpreview.cpp`, `shortcutsettings.cpp`) and Qt Designer UI (`main.ui`); includes “Main/Alternative” profiles and “Get New Task Switcher Styles…”.
- **Dependencies:** gettext; KWin tabbox module; QML layout preview path option.
- **Integration role:** Localizes switcher behavior controls and related shortcut names shown to users.
- **Risks:** Revision (2016) behind POT (2026); untranslated preview/shortcut labels reduce discoverability, especially for new “Peek at Desktop” terminology.
- **Study notes:** Check consistency between legacy “Show Desktop” and newer “Peek at Desktop” wording across this file and other KWin modules.

## `sources/desktop/kwin/po/sr/kcmkwinscreenedges.po`

- **Purpose:** Serbian localization for screen-edge and touch-edge trigger KCM (actions, delays, barriers, tiling triggers).
- **Important symbols/config:** Action enums in `main.cpp`/`touch.cpp` (`No Action`, `Overview`, `Grid`, window switching toggles); detailed control labels/tooltips in `main.ui` and `touch.ui`.
- **Dependencies:** gettext; KWin screen edge/touch gesture settings UI.
- **Integration role:** Localizes edge-trigger behavior setup that ties into desktop switching, overview/present windows, launcher, and locking.
- **Risks:** Older translation date (2018) vs POT (2026); untranslated barrier/tiling settings may cause misconfiguration on multi-screen systems.
- **Study notes:** Validate new barrier concepts (“corner barrier”, “edge barrier”) for clarity and maintain consistent pointer terminology (“mouse cursor” vs “mouse pointer”).

## `sources/desktop/kwin/po/sr/kcmkwm.po`

- **Purpose:** Serbian localization for general KWin window behavior KCM: focus policy, titlebar/window actions, movement/snapping, advanced placement, PiP defaults.
- **Important symbols/config:** Large UI surface across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus explanatory policy text from `windows.cpp`.
- **Dependencies:** gettext; KWin behavior configuration module (multiple tabs/subpages).
- **Integration role:** Core localization layer for everyday window interaction semantics (click/focus/raise/snap/placement).
- **Risks:** High-impact semantics with many fuzzy strings; translation drift can change perceived behavior choices (e.g., focus policies, raise/lower actions). Some tooltips are long and nuanced, increasing error risk.
- **Study notes:** Treat focus-policy descriptions and action labels as a consistency set across tabs; verify Serbian wording for paired opposites (`raise/lower`, `maximize/restore`, `switch vs bring window`).

