# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/mouse/index.docbook

Source group: `group-012315-20f3e9ebf970`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/mouse/index.docbook`

**Purpose**
- Swedish DocBook manual page for Plasma System Settings “Mouse” module.
- Explains user-facing behavior for mouse/pointing-device options (left-handed mode, middle-click emulation, pointer speed, acceleration profile, reverse scrolling).
- Acts as localized help content, not executable logic.

**Important symbols / configuration**
- Document type and entities:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Language toggle via entity include: `<!ENTITY % Swedish "INCLUDE">` and `lang="&language;"`
- Metadata:
  - `<article id="mouse">`
  - `<date>2021-04-06</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
- UI-label mapping is embedded in `<guilabel>` entries (e.g., `Allmänt`, `Vänsterhänt läge`, `Pekarhastighet`, `Accelerationsprofil`).
- Cross-module reference:
  - `<ulink url="help:/kcontrol/workspaceoptions/index.html">Arbetsyta</ulink>` in note about single/double click location.

**Dependencies**
- KDE DocBook toolchain (`kdedbx45.dtd`) and entity set (`&language;`, `&plasma;`, author entities like `&Mike.McBride;`).
- KDE Help URL scheme (`help:/...`) for intra-documentation linking.
- Localization pipeline for `po/sv` docs.

**Integration role**
- Provides Swedish localized help integrated into KDE/Plasma help viewer for the Mouse KCM.
- Keeps terminology aligned with UI strings so users can map settings in docs to settings in System Settings.
- Connects Mouse docs to related workspace behavior docs through help links.

**Risks**
- Version drift risk: content references Plasma `5.21` and note references behavior in `5.13`; settings placement may change in later Plasma versions.
- Localization consistency risk if translated labels diverge from current Swedish UI text.
- Link rot risk if `help:/kcontrol/workspaceoptions/index.html` path changes.

**Study notes**
- Useful as a localization/reference specimen for KDE DocBook structure (`articleinfo`, `variablelist`, `varlistentry`, `guilabel` usage).
- Good checkpoint file for comparing source-language doc changes vs. translated Swedish updates.
- Any research on behavior correctness should be validated against current Plasma KCM implementation; this file itself only documents intended UX.

