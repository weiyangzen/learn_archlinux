# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/paths/index.docbook

Source group: `group-012274-6edd88d4d447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/paths/index.docbook`

### Purpose
Slovenian DocBook help page for Plasma System Settings module **“Lokacije”** (Paths). It explains configurable user directories (Desktop, Documents, Downloads, Videos, Pictures, Music), expected behavior when changing them, and a limitation around auto-mounted drives.

### Important symbols / configuration
- DocBook + KDE DTD setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entities: `% Slovenian "INCLUDE"` and `lang="&language;"` for locale binding.
- Document metadata:
  - `date`: `09.05.2021`
  - `releaseinfo`: `Plasma 5.22`
  - Slovenian translator credit (`othercredit role="translator"`).
- UI semantics captured via DocBook tags:
  - `<guilabel>` labels for each configurable path field.
  - `<guibutton>Potrdi</guibutton>` describing apply/confirm flow.
- Screenshot reference:
  - `imagedata fileref="paths.png"` (must exist in doc asset set).

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
- Shared entity definitions providing `&language;`, `&plasma;`, `&kde;`.
- Referenced image asset `paths.png`.
- Plasma KCM behavior for user folder path handling (described, not implemented here).

### Integration role
This file is part of localized end-user documentation (`po/sl/...`) for Plasma Desktop’s Paths KCM. It maps UI controls to Slovenian explanatory text and preserves workflow guidance (path change + optional file move prompt).

### Risks / maintenance concerns
- **Behavior drift risk:** text states auto-mounted login drives cannot be used and reset on Plasma restart; if KCM behavior changes, doc becomes inaccurate.
- **Localization consistency risk:** terminology (`namizje`, `prenosi`, etc.) must stay aligned with actual Slovenian UI strings.
- **Asset/link risk:** missing or moved `paths.png` breaks rendered documentation quality.
- **Version staleness:** release tagged `Plasma 5.22`; may not reflect later UI/logic.

### Study notes
- This is a **translation/doc artifact**, not executable logic.
- Useful anchors for cross-checking implementation/docs parity:
  - Auto-mount limitation note.
  - Post-`Potrdi` dialog offering move-vs-no-move behavior.
  - Exact set of default directory categories documented.

