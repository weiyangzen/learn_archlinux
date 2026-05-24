# Research: sources/desktop/kwin/src/plugins/login/package/contents/ui/config.ui

Source group: `group-011348-48f052aaeb57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/login/package/contents/ui/config.ui`

### Purpose
Qt Designer `.ui` form for the KWin login effect configuration panel. It defines a minimal settings UI with one user-facing toggle.

### Important symbols / configuration
- `class="KWin::LoginEffectConfigForm"` and root widget name match: identifies the config form type used by the plugin’s config module.
- `QCheckBox` named `kcfg_FadeToBlack`:
  - Label: “Fade to black (fullscreen splash screens only)”.
  - `kcfg_` prefix strongly indicates KConfigXT-style automatic binding to a config key named `FadeToBlack`.
- `QVBoxLayout` + `verticalSpacer`: keeps the checkbox at the top and leaves flexible empty space below.

### Dependencies
- Qt Widgets UI system (`QWidget`, `QVBoxLayout`, `QCheckBox`, `QSpacerItem`).
- Likely consumed by KDE/KWin config plumbing that loads `.ui` and maps `kcfg_*` fields to persistent settings.

### Integration role
Acts as the presentation layer for one login-effect option. Runtime behavior is implemented elsewhere; this file only captures control structure and text for the settings dialog/module.

### Risks / caveats
- If backend config schema/key differs from `FadeToBlack`, the checkbox may not persist/apply.
- Text scope limitation (“fullscreen splash screens only”) may become stale if effect behavior changes.
- No inline validation or conditional UI logic; all semantics rely on backend handling.

### Study notes
- Pair with the plugin’s config schema (`.kcfg`) and config module loader code to confirm exact key mapping and defaults.
- Verify where `FadeToBlack` is read during effect initialization/execution to understand functional impact.

