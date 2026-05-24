# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/mouse/index.docbook

Source group: `group-012033-b8fac944e70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/mouse/index.docbook`

### Purpose
Spanish DocBook documentation page for the KDE Plasma mouse/pointer settings module in System Settings. It explains user-facing behavior for pointer buttons, speed/acceleration, and scroll direction.

### Important symbols / configuration
- Document metadata:
  - `<article id="mouse" lang="&language;">`
  - `<date>2021-04-06</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`
- DocBook/KDE entity setup:
  - DTD: `dtd/kdedbx45.dtd`
  - Language gating via `% Spanish "INCLUDE"`
  - Uses shared entities like `&systemsettings;`, `&plasma;`, `&MMB;`
- Main UI option labels documented:
  - `Ratón para zurdos`
  - `Pulsar los botones izquierdo y derecho para clic central`
  - `Velocidad del puntero` (has anchor `id="peripherals-mouse-acceleration"`)
  - `Aceleración del puntero` (`Estándar` vs `Ninguna`)
  - `Desplazamiento: Invertir la dirección de desplazamiento`
- Cross-module note:
  - Single/double-click behavior moved to Workspace module via `help:/kcontrol/workspaceoptions/index.html`

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD/entity resolution.
- Shared translation/entity catalogs that define author/email and product macros.
- Help system resolving `help:/...` internal links.

### Integration role
- Part of localized (`po/es`) end-user documentation for Plasma Desktop.
- Contributes to generated help pages in KDE Help Center/System Settings docs.
- Keeps Spanish UX guidance aligned with settings available in Plasma releases.

### Risks
- Version drift: text references Plasma 5.21 and a note about Plasma 5.13; UI may differ in newer Plasma versions.
- Translation drift: Spanish labels can desync from actual UI strings.
- Build/link fragility: unresolved entities or invalid `help:/` targets can break doc generation/navigation.
- Anchor stability: external/internal references may rely on `peripherals-mouse-acceleration` id.

### Study notes
- Compare against the canonical English source for semantic parity before updating wording.
- Validate internal help link and entity expansion in current doc build.
- If updating for newer Plasma, prioritize checking renamed settings and moved module locations.

