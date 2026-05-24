# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/autostart/index.docbook

Source group: `group-012977-f6420e5a0965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/autostart/index.docbook`

### Purpose
Russian DocBook user documentation for KDE Plasma System Settings module “Autostart” (`kcm_autostart`). It explains how users manage startup/shutdown apps and scripts, where autostart artifacts live, and how to disable platform-provided autostart entries safely.

### Important symbols and configuration
- Doc metadata:
  - `article id="autostart"` and Russian localization via entities (`% Russian "INCLUDE"`).
  - Release target: `&plasma; 5.20`, date `2021-04-05`.
- Core paths described:
  - `$HOME/.config/autostart/` (apps + login script `.desktop` launchers)
  - `$HOME/.config/plasma-workspace/env` (pre-start env scripts)
  - `$HOME/.config/plasma-workspace/shutdown` (logout scripts)
- Key `.desktop` semantics:
  - `X-KDE-AutostartScript=true` identifies login scripts represented as `.desktop`.
  - `Exec`, `Name`, `Icon` are referenced for UI display/edit behavior.
  - `Hidden=true` is documented as the correct override to disable distro/platform autostart entries when copied into user autostart dir.
- Behavior notes:
  - Changes in the KCM apply immediately.
  - Per-user file with same name overrides system package entry.

### Dependencies
- KDE DocBook toolchain and KDE entities (`kdedbx45.dtd`, placeholders like `&plasma;`, `&systemsettings;`, `&kde;`).
- Tied conceptually to Plasma components:
  - System Settings KCM (`kcm_autostart`)
  - Session/service docs linked via `help:/kcontrol/kcmsmserver` and `help:/kcontrol/kded`.
- Uses KDE UI vocabulary and action model (Add app/script dialogs, properties, removal actions).

### Integration role
- This is localization-layer documentation, not runtime code.
- It bridges UI behavior of the Autostart KCM with underlying filesystem conventions and XDG/KDE `.desktop` override mechanisms.
- Also preserves migration guidance from KDE4 (`$HOME/.kde/Autostart` to modern per-folder split), important for legacy users.

### Risks / maintenance concerns
- Version drift risk: text is anchored to Plasma 5.20 and may become stale if KCM UI, paths, or behavior changed in Plasma 6+.
- Mixed directory naming in prose (`Autostart` vs localized “Автозапуск” vs explicit `$HOME/.config/autostart`) can confuse if not kept consistent.
- “Immediate effect” and deletion semantics (“without extra confirmation”) are high-impact claims; incorrect docs here can cause user data-loss surprises.
- Legacy migration section may no longer be relevant for many users but still imposes upkeep burden.

### Study notes
- This file is a good reference for:
  - precedence/override model for autostart `.desktop` files,
  - separation of pre-start env scripts vs login scripts vs shutdown scripts,
  - expected KCM affordances (properties/editability differences by item type).
- If auditing current behavior, verify each documented path/action against actual Plasma version and KCM implementation before reusing these instructions in newer docs.

