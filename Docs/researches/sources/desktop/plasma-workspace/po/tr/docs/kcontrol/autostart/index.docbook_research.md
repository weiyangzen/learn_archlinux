# Research: sources/desktop/plasma-workspace/po/tr/docs/kcontrol/autostart/index.docbook

Source group: `group-013059-bde453bb242e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-workspace/po/tr/docs/kcontrol/autostart/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/tr/docs/kcontrol/autostart/index.docbook)

- **Purpose**: Turkish DocBook help page for KDE Plasma “Autostart” KCM (`kcm_autostart`), explaining how users manage startup/login/shutdown programs and scripts from System Settings.
- **Important symbols/configuration**:
  - Doc identity: `<article id="autostart" lang="&language;">`, release marked as `&plasma; 5.20`, date `2021-04-05`.
  - Startup paths documented:
    - `$HOME/.config/autostart/`
    - `$HOME/.config/plasma-workspace/env`
    - `$HOME/.config/plasma-workspace/shutdown`
  - Key autostart metadata:
    - `.desktop` key `X-KDE-AutostartScript=true` for login scripts
    - `.desktop` keys `Name`, `Icon`, `Exec` used by UI
    - `Hidden=true` override pattern to disable distro-provided autostart entries.
- **Dependencies**:
  - KDE DocBook toolchain and entities (`kdedbx45.dtd`, entity refs like `&plasma;`, `&systemsettings;`, `&kalarm;`).
  - KCM/help integration via `help:/kcontrol/kcmsmserver` and `help:/kcontrol/kded`.
  - Plasma autostart directory conventions and `.desktop` semantics.
- **Integration role**:
  - User-facing localized documentation connected to Plasma System Settings Autostart module.
  - Serves as behavioral contract/explanation for UI actions (`Ekle…`, remove, properties) and migration guidance from KDE 4 paths.
- **Risks / quality concerns**:
  - Version staleness risk: references Plasma 5.20-era behavior; may diverge from Plasma 6+ implementation.
  - Localization quality risk: visible typos/wording issues (for example `otorum`, `başiangıç`, `sonta`) can reduce clarity.
  - Operational-risk note is correctly emphasized: “changes apply immediately,” but users may still treat UI as staged settings.
- **Study notes**:
  - Good source for mapping UI affordances to filesystem effects (copy/symlink/remove of `.desktop` and scripts).
  - Useful for understanding precedence model (`$HOME/.config/autostart` overriding package defaults).
  - If validating current behavior, cross-check this doc against current KCM code and modern Plasma docs before relying on migration or path details.

