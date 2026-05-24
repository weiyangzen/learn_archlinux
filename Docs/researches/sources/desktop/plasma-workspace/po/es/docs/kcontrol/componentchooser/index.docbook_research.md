# Research: sources/desktop/plasma-workspace/po/es/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012779-7675d9904506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/es/docs/kcontrol/componentchooser/index.docbook`

### Purpose
Spanish DocBook user documentation for KDE Plasma’s **Default Applications** (Component Chooser) System Settings module. It explains what “components” are (browser, file manager, mail client, terminal, map, dialer) and how users select defaults.

### Important symbols / configuration
- DocBook root: `<article id="default-components" lang="&language;">`
- DTD/entity setup:
  - KDE DocBook variant DTD: `dtd/kdedbx45.dtd`
  - Language toggle entity block includes `% Spanish "INCLUDE"` (comment indicates language switch point).
- Metadata:
  - `<date>2022-01-12</date>`
  - `<releaseinfo>Plasma 5.24</releaseinfo>`
  - Keywords for KDE/System Settings/component.
- UI terms documented:
  - Left-side configurable component list.
  - Dropdown selection flow.
  - `Otro...` opens `Escoger aplicación` dialog for manual app selection.

### Dependencies
- KDE DocBook toolchain and entity catalog (e.g., `&kde;`, author/mail entities like `&Burkhard.Lueck;`).
- Translation/PO-docs packaging conventions in `plasma-workspace` documentation tree.
- Matching UI strings in the actual Component Chooser module (for terminology consistency).

### Integration role
- Serves as localized help content surfaced in KDE Help/System Settings docs for Spanish users.
- Non-executable source, but tightly coupled to UI behavior and component taxonomy in Plasma settings.

### Risks
- **Terminology drift**: UI labels may change while docs retain old wording (`Otro...`, component names).
- **Feature drift**: Component types or chooser behavior could change across Plasma versions beyond 5.24.
- **Entity/build fragility**: Incorrect entity/DTD references break doc generation.

### Study notes
- Treat as **localization + user guidance**, not implementation logic.
- For repo-wide research, cross-check against:
  - English canonical doc for semantic parity.
  - Current component chooser UI/options in newer Plasma versions.
- If auditing quality, prioritize consistency of translated GUI labels with live strings.

