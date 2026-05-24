# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/screenlocker/index.docbook

Source group: `group-013015-b301f9ce8448`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/screenlocker/index.docbook`

### Purpose
Slovenian DocBook user documentation for KDE Plasma’s **Screen Locking** settings module (`kcontrol/screenlocker`). It explains available UI options and expected behavior (auto-lock delay, lock on wake, passwordless grace period, shortcut, and lock-screen appearance).

### Important symbols / configuration
- `<!DOCTYPE article ... kdedbx45.dtd>`: KDE DocBook 4.5-based DTD dependency.
- Entities:
  - `% Slovenian "INCLUDE"`: enables Slovenian localization context.
  - `% addindex "IGNORE"`: index-generation control.
- `<article id="screenlocker" lang="&language;">`: document identity and language wiring.
- Metadata:
  - `<date>02.07.2020</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Notable maintenance marker:
  - `<!--FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace -->`
- User-facing settings described:
  - Auto-lock after inactivity (`zaslon samodejno zaklene`)
  - Lock after wake (`Po zbujanju iz spanja`)
  - Passwordless unlock grace window (`Omogoči odklepanje brez gesla za`)
  - Keyboard shortcut (`Bližnjica na tipkovnici`), default `Ctrl+Alt+L`
  - Appearance/background configuration (`Videz`, `Konfiguriraj`)

### Dependencies
- KDE documentation toolchain that consumes KDE DocBook variant and entities.
- Shared KDE author entities (`&Mike.McBride;`, mail entity) defined externally.
- Tight semantic dependency on actual Plasma screen-locker UI strings/behavior.

### Integration role
- Part of localized end-user help under `po/sl/docs/...`, likely shown in KDE Help/system docs for Slovenian users.
- Bridges System Settings UI and user guidance for secure lock behavior and customization.

### Risks
- **Doc-code drift** risk is explicit via FIXME (implementation in `plasma/kscreenlocker`, docs here).
- Version staleness: release tagged Plasma 5.20; behavior/labels may differ in newer Plasma.
- Localization drift: translated labels must match current UI text exactly to remain discoverable.

### Study notes
- Treat as localization/documentation artifact, not runtime logic.
- For validation, compare this text against current `kscreenlocker` UI options and shortcut defaults.
- If updating, keep Slovenian terminology consistent across other `kcontrol` docs and preserve DocBook entity conventions.

