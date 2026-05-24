# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/mouse/index.docbook

Source group: `group-012004-cdc523969540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/mouse/index.docbook`

### Purpose
German DocBook user documentation for KDE Plasma System Settings’ **Mouse/Pointer Devices** module. It explains end-user options for button mapping, middle-click emulation, pointer speed, acceleration profile, and reverse scrolling.

### Important symbols / configuration
- Doc type and language wiring:
  - `<!DOCTYPE ... kdedbx45.dtd ...>`
  - Entity toggles: `% German "INCLUDE"` and `lang="&language;"`
- Article metadata:
  - `id="mouse"`, date `2021-04-06`, release `Plasma 5.21`
- UI options documented under variable lists:
  - `Allgemein`:
    - `Linkshändige Bedienung` (swap left/right primary buttons)
    - `Linke und rechte Taste für Mittelklick drücken` (middle-click emulation)
  - `Zeigergeschwindigkeit` (pointer speed; term has anchor `id="peripherals-mouse-acceleration"`)
  - `Beschleunigungsprofil` (`Adaptiv` vs `Flach`)
  - `Bildlauf: Laufrichtung umkehren` (natural/reverse scroll behavior)
- Cross-module note:
  - Single/double-click behavior moved to `help:/kcontrol/workspaceoptions/index.html` in Plasma 5.13.

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
- KDE entity set for author/contact and product tokens (`&systemsettings;`, `&plasma;`, `&etc;`, author entities).
- Internal KDE help URL scheme (`help:/...`) for module linking.

### Integration role
- Lives in `po/de/docs`, so this is localized (German) end-user help content integrated into KDE Help Center/System Settings docs.
- Mirrors UI/feature semantics for the mouse KCM; anchor IDs likely support deep-linking from other docs/help navigation.

### Risks
- **Version drift risk**: text tied to Plasma 5.21; UI labels/locations may have changed in newer Plasma.
- **Localization consistency risk**: German strings must stay aligned with upstream source-language docs and actual UI labels.
- **Entity/link fragility**: unresolved entities or outdated `help:/` paths can break rendering/navigation.
- **Behavior ambiguity**: acceleration/pointer-speed descriptions are user-facing and could be misleading if backend behavior differs by input stack/device.

### Study notes
- Treat this as **documentation source**, not runtime logic.
- If auditing doc accuracy, compare:
  1. current KCM labels/options in Plasma,
  2. referenced module path (`workspaceoptions`),
  3. anchor usage (`peripherals-mouse-acceleration`) across related docs.
- For maintenance, prioritize metadata freshness (release/date) and link/entity validity.

