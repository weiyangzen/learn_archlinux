# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/paths/index.docbook

Source group: `group-012371-6c617587d3e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/paths/index.docbook`

- **Purpose**: Ukrainian DocBook page for KDE Plasma System Settings module **“Paths”** (`kcontrol/paths`), explaining user-directory path settings (Desktop, Documents, Downloads, Videos, Pictures, Music).
- **Important symbols/configuration**:
  - Doc type: KDE DocBook XML v4.5 variant (`dtd/kdedbx45.dtd`).
  - Language gating via entities (`% Ukrainian "INCLUDE"`) and `lang="&language;"`.
  - Document metadata: date `5 вересня 2021 року`, release `Плазма 5.22`.
  - UI terms mapped with `<guilabel>` and behavior note for `<guibutton>Застосувати</guibutton>`.
  - Screenshot link: `<imagedata fileref="paths.png" format="PNG"/>`.
- **Dependencies**:
  - KDE DocBook DTD/entities (`&language;`, `&kde;`).
  - Local image asset `paths.png`.
  - KDE documentation build/translation toolchain consuming `po/uk/docs/...`.
- **Integration role**:
  - Locale-specific end-user help integrated into Plasma Desktop docs for Ukrainian users.
  - Defines expected UX behavior, including migration prompt when changing directories.
- **Risks**:
  - Version drift: text targets Plasma 5.22 and may mismatch newer UI/workflows.
  - Operational caveat: auto-mounted login disks reset to defaults after Plasma restart; high support-impact if misunderstood.
  - Potential ambiguity in translated labels if upstream UI strings change.
- **Study notes**:
  - This is descriptive documentation only, not runtime configuration code.
  - Key semantic point is directory role defaults plus optional file move on path change.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/paths/paths.png`

- **Purpose**: Screenshot asset referenced by the above DocBook page to illustrate the Paths settings UI.
- **Important symbols/configuration**:
  - PNG file with `IHDR` + `PLTE` present; appears to be indexed-color (`bit depth 8`, `color type 3`).
  - Encoded dimensions in header are approximately `772x415` (from IHDR bytes).
- **Dependencies**:
  - Consumed by `index.docbook` via `fileref="paths.png"`.
  - Requires image handling in KDE docs rendering pipeline.
- **Integration role**:
  - Visual companion to textual instructions, improving discoverability of path fields in System Settings.
- **Risks**:
  - Screenshot staleness if UI layout/labels changed after Plasma 5.22.
  - Binary asset is opaque to text diff/review; localization-sensitive text in image (if present) is harder to maintain.
- **Study notes**:
  - Provided chunk is raw binary; visual content cannot be reliably audited from text dump alone.
  - Any doc accuracy review should pair this file with rendered output, not binary inspection only.

