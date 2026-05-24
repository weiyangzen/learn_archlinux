# Research: sources/desktop/plasma-workspace/po/sv/docs/kcontrol/cursortheme/index.docbook

Source group: `group-013036-f7dc09981e60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sv/docs/kcontrol/cursortheme/index.docbook`

### Purpose
Swedish localized DocBook help page for KDE System Settings’ **mouse cursor theme** module (`cursortheme`). It explains theme selection, size selection, install/remove flows, and downloading new cursor themes.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD dependency.
- Internal entities:
  - `addindex` set to `IGNORE`
  - `Swedish` set to `INCLUDE` (language toggle marker)
- `<article id="cursortheme" lang="&language;">`: ties document identity and language indirection.
- Metadata:
  - `<date>2021-04-07</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- UI-facing labels documented in Swedish:
  - `Storlek`
  - `Installera från fil...`
  - `Hämta nya pekare...`
  - `Ladda ner nya pekare`
- External reference:
  - KDE UserBase link for creating custom cursor themes.

### Dependencies
- KDE documentation toolchain resolving:
  - `kdedbx45.dtd`
  - shared entities such as `&language;`, author entities (`&Mike.McBride;`, etc.)
- Runtime feature expectations from Plasma cursor theme subsystem (install/remove/download support), though this file only documents behavior.

### Integration role
- Lives under `po/sv/docs/...`, so it functions as Swedish end-user help content packaged with `plasma-workspace` docs.
- Supports KHelpCenter/System Settings documentation surfaces rather than executable logic.
- Mirrors product UX and terminology for cursor-theme management in Plasma.

### Risks
- **Version drift**: tagged `Plasma 5.20`; UI or behavior may differ in newer Plasma versions.
- **Translation drift**: Swedish labels may stop matching current UI strings if upstream text changed.
- **Link rot**: external UserBase URL may move or change content.
- **Feature mismatch**: text notes some features may be unavailable on some systems; this can become inaccurate across distros/session stacks.

### Study notes
- Compare against current upstream English `cursortheme` doc to detect semantic/UX drift.
- Verify Swedish terms against current UI in Plasma 6+ (especially button captions).
- Check whether “remove theme” behavior and “default themes cannot be removed” still holds in current implementation.
- Validate that `&language;` and author entities are resolved from the expected shared entity set in this repo’s doc build flow.

