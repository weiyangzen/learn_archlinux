# Research: sources/desktop/kwin/src/kcms/xwayland/ui/main.qml

Source group: `group-011282-82e7578974a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/kcms/xwayland/ui/main.qml`

### Purpose
QML UI for the KWin XWayland KCM page that lets users tune security vs compatibility for legacy X11 app behavior under Wayland:
- Keystroke listening policy
- Mouse-button listening policy
- Pointer/keyboard control policy (EIS prompt behavior)
- Per-app allowlist management for no-prompt control

### Important Symbols / Configuration
- Root: `KCM.SimpleKCM` with fixed implicit sizing.
- `kcm.settings.xwaylandEavesdrops` (int, radio group):
  - `0`: prohibited
  - `1`: modifiers only (`Meta/Ctrl/Alt/Shift`)
  - `2`: modifiers + keys pressed with `Ctrl/Alt/Meta`
  - `3`: always allowed
- `kcm.settings.xwaylandEavesdropsMouse` (bool):
  - Checkbox for mouse button snooping; disabled when keystroke snooping is fully prohibited.
- `kcm.settings.xwaylandEisNoPrompt` (bool, radio group):
  - `false`: “Allowed apps” mode
  - `true`: allow all without permission prompt
- `kcm.settings.xwaylandEisNoPromptApps` (list model):
  - Backing model for allowed app list in secondary page.
  - Removal action filters matching `modelData` from the list.
- `KCM.SettingStateBinding` is attached to key settings for KCM dirty-state/change tracking.
- `KCM.ScrollViewKCM` (`appsPage`) is pushed via `kcm.push(appsPage)` from “See Allowed Applications…”.

### Dependencies
- Qt modules: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
- KDE UI/framework modules:
  - `org.kde.kirigami`
  - `org.kde.kcmutils`
  - `org.kde.kquickcontrols`
- KWin settings plugin import: `org.kde.kwin.kwinxwaylandsettings` (provides `kcm.settings` surface used here).

### Integration Role
- Serves as the presentation/configuration layer for XWayland security policy inside KWin System Settings.
- Persists user-selected policy through `kcm.settings` bindings.
- Exposes a subpage workflow for managing per-application exceptions in allowlist mode.

### Risks / Edge Cases
- Security-critical toggles are one-click and high impact; warnings are present but no extra confirmation step.
- App identity trust limitation is explicitly acknowledged in text: allowlist can be spoofed by XWayland apps claiming listed identities.
- Allowlist removal uses equality on `modelData`; duplicate names would all be removed.
- No inline validation visible for malformed/empty app identifiers in list model (depends on backend hygiene).

### Study Notes
- UI intentionally frames settings as graded security tiers with contextual subtitles and warning `InlineMessage`s.
- Logic coupling worth tracking:
  - `mouseButtonSnooping.enabled = !prohibited.checked`
  - “See Allowed Applications…” button gated by `allowedApps.checked`
  - Warning visibility tied to `always.checked` and `totalControl.checked`
- For deeper tracing, follow backend definition and persistence of `xwaylandEavesdrops*` and `xwaylandEis*` in the KWin XWayland settings plugin.

