# Research: sources/desktop/kwin/po/it/docs/kcontrol/kwinvirtualkeyboard/index.docbook

Source group: `group-011056-8f47a52f593d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/it/docs/kcontrol/kwinvirtualkeyboard/index.docbook`

### Purpose
Italian DocBook page for the KWin System Settings module “Tastiera virtuale” (virtual keyboard), explaining:
- automatic activation when no hardware keyboard is detected,
- how to choose a virtual keyboard or `Nessuna`,
- recommendation to install relevant input-method engines first.

### Important symbols / configuration
- Document type and KDE DocBook variant:
  - `<!DOCTYPE article PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" "dtd/kdedbx45.dtd">`
- Entity toggles:
  - `% addindex "IGNORE"`
  - `% Italian "INCLUDE"` (comment indicates language switch point)
- Root metadata:
  - `<article id="kwinvirtualkeyboard" lang="&language;">`
  - `<date>27/04/2021</date>`
  - `<releaseinfo>Plasma 5.22</releaseinfo>`
- Translator/authorship metadata included in `<authorgroup>`.
- External reference:
  - `<ulink url="https://it.wikipedia.org/wiki/Tastiera_virtuale">...`

### Dependencies
- KDE documentation toolchain expecting `kdedbx45.dtd`.
- Localization/entity resolution for `&language;`.
- Upstream/original module documentation content for translation sync.
- External web link availability (Wikipedia URL).

### Integration role
- Lives under `po/it/...`, so it is part of Italian localized docs, not runtime KWin logic.
- Supports KDE System Settings help for the virtual keyboard KCM (`kcontrol/kwinvirtualkeyboard`).
- Contributes user-facing guidance for accessibility/input setup workflows.

### Risks
- Version staleness: explicitly tied to `Plasma 5.22`; behavior/UI may differ in newer Plasma.
- Translation drift risk if upstream source changed after 2021-04-27.
- External-link fragility (URL changes/unavailability).
- Metadata privacy/maintenance concern: translator email embedded in source.

### Study notes
- Verify against current upstream English DocBook to detect missing/new options.
- Check how `&language;` is defined in this localization pipeline (not visible in this snippet).
- Confirm whether “input method engines” terminology matches current KDE/IM framework wording in Italian UX.

