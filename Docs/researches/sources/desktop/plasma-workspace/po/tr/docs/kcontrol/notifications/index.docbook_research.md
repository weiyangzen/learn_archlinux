# Research: sources/desktop/plasma-workspace/po/tr/docs/kcontrol/notifications/index.docbook

Source group: `group-013069-17f7430e1187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/tr/docs/kcontrol/notifications/index.docbook`

**Purpose**
- Turkish DocBook documentation page for Plasma “System Notifications” settings module (`kcmnotify`).
- Explains user-facing behavior and configuration areas: global notification behavior, Do Not Disturb, filters, popup behavior, progress/badges, and per-application settings.

**Important Symbols / Configuration**
- `article id="kcmnotify"`: ties doc to Notifications KCM topic.
- DocBook localization entities:
  - `<!ENTITY % Turkish "INCLUDE">` and `lang="&language;"` indicate language-specific build inclusion.
- Metadata:
  - `<date>2021‒04‒16</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- Key setting groups documented:
  - Do Not Disturb auto-activation triggers (screen mirroring, screen sharing, fullscreen app focus), critical notification override, global shortcut.
  - Filters by priority (critical/normal/low) and topmost/history/popup behavior.
  - Popup position and timeout (`1–120` seconds).
  - App progress exposure (task manager, popup persistence).
  - Badge visibility (task manager).
  - Per-app controls (`Açılır pencereleri göster`, DND override, history, badges, per-event configuration).

**Dependencies**
- Depends on KDE DocBook toolchain/DTD: `"-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN"` and `dtd/kdedbx45.dtd`.
- Uses KDE documentation entities (`&plasma;`, `&kde;`, author entities like `&Mike.McBride;`) resolved by the broader docs build system.
- Lives under `po/tr`, so it depends on translation pipeline and source English structure stability.

**Integration Role**
- Acts as localized end-user documentation for Plasma System Settings Notifications KCM.
- Bridges UI labels/options in Turkish to actual KCM capabilities, helping discover global vs per-application controls.
- Part of release documentation coherence for Plasma 5.x settings UX.

**Risks**
- UI drift risk: labels/options may change after Plasma 5.21 while this text remains static.
- Localization mismatch risk if upstream English docs or UI strings evolve and translation is not updated.
- Some behavior descriptions are policy-level; if implementation changes (e.g., DND exceptions), doc may become partially inaccurate.

**Study Notes**
- This file is descriptive only (no executable logic), but it encodes expected product behavior and terminology.
- Good candidate for cross-checking against:
  - current Notifications KCM UI labels in Turkish,
  - upstream English doc version,
  - any recent Plasma changes to DND/filter/progress/badge behavior.

