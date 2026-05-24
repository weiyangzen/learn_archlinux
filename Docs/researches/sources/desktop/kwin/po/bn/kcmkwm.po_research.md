# Research: sources/desktop/kwin/po/bn/kcmkwm.po

Source group: `group-010959-36143697c305`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/bn/kcmkwm.po`

### Purpose
Bengali localization catalog for the KWin window-behavior KCM (`kcmkwm`), covering UI text from `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, and related C++ (`main.cpp`, `windows.cpp`).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kcmkwm`
  - `POT-Creation-Date: 2026-05-12`
  - `PO-Revision-Date: 2010-06-01` (very old vs template)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Many `kcfg_*` keys are user-facing settings labels/help, e.g.:
  - Focus/activation: `kcfg_FocusStealingPreventionLevel`, `kcfg_DelayFocusInterval`, `kcfg_AutoRaise`
  - Mouse/titlebar actions: `kcfg_CommandWindow1/2/3`, `kcfg_CommandAll*`, `kcfg_TitlebarDoubleClickCommand`
  - Placement/desktop: `kcfg_Placement`, `kcfg_ActivationDesktopPolicy`
  - Snap/PiP: `kcfg_BorderSnapZone`, `kcfg_WindowSnapZone`, `kcfg_CenterSnapZone`, `kcfg_PictureInPictureHomeCorner`
- Contains many `#, fuzzy` entries and several empty `msgstr`.

### Dependencies
- KDE i18n toolchain (gettext PO + KI18n runtime).
- String sources from Qt Designer `.ui` and C++ code referenced in `#:` comments.
- Loaded when locale is `bn` and KCM is displayed.

### Integration role
Provides translated labels/tooltips/descriptions for KWin settings UI in System Settings, directly affecting comprehensibility of window/focus/mouse behavior configuration.

### Risks
- Translation staleness: old revision date vs 2026 POT implies high drift risk.
- Numerous fuzzy/untranslated entries can cause mixed English/Bengali UI.
- Semantic risk in changed options (e.g., newer focus/desktop policies) if legacy translation no longer matches behavior.

### Study notes
- Prioritize review of fuzzy and empty `msgstr` entries tied to changed behavior text.
- Cross-check with current upstream `kcmkwm.pot` and the referenced `windows.cpp` policy descriptions.
- Verify terminology consistency for “focus”, “raise/lower”, “virtual desktop”, and modifier-key actions.

---

## FILE: `sources/desktop/kwin/po/bn/kwin.po`

### Purpose
Main Bengali localization catalog for the KWin compositor/window manager runtime, including core compositor/Wayland/X11 messages, debug console, helper tools, plugins, rules, and window actions.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2009-01-09` (very old vs template)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Broad message domains visible from references:
  - Backend/runtime: `backends/wayland/*`, `backends/x11/*`, `compositor.cpp`, `workspace.cpp`
  - Diagnostics: `debug_console.cpp/.ui`
  - Safety helpers: `helpers/dialoghelper`, `helpers/killer`
  - Session/CLI: `main.cpp`, `main_wayland.cpp`
  - User actions/shortcuts: `useractions.cpp`, `tabbox/*`, `virtualdesktops.cpp`
  - Effects/plugins: blur, overview, screencast, screenshot, translucency, zoom, etc.
  - Rule system schema labels: `rulebooksettingsbase.kcfg`, `rulesettings.kcfg`
- Includes many new strings with empty `msgstr`, plus fuzzy legacy translations.

### Dependencies
- KDE KI18n/gettext runtime.
- Strings originate from C++, QML, `.ui`, and `.kcfg` metadata.
- Integrated with KWin core and effect/plugin modules; displayed in runtime notifications, menus, dialogs, and KCMs.

### Integration role
This is the primary Bengali language surface for KWin behavior and diagnostics: window menu actions, compositor errors, input/debug tooling, plugin configs, and rule descriptions.

### Risks
- Severe freshness gap (2009 revision vs 2026 template) likely leaves many untranslated modern features (Wayland, PipeWire, EIS, tiles editor, etc.).
- Fuzzy/legacy strings may misrepresent current behavior or terminology.
- Operational impact: users may miss important warnings/errors if key runtime messages stay untranslated.

### Study notes
- Triage by user impact first:
  1. Error/warning paths (Wayland/output management, ICC profile, screencast failures).
  2. Security/consent prompts (remote input control, kill dialogs).
  3. Window action/menu strings and shortcuts.
- Audit `.kcfg` rule labels for consistency with current KWin rules UI.
- Compare against latest upstream Bengali PO status to avoid duplicating already-fixed terms.

