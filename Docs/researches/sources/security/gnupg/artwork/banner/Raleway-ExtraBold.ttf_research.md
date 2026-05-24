# Research: sources/security/gnupg/artwork/banner/Raleway-ExtraBold.ttf

Source group: `group-026421-15c3730617c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/artwork/banner/Raleway-ExtraBold.ttf`

- **Purpose**: Binary TrueType font asset (Raleway ExtraBold) used for banner/artwork rendering, not executable source code.
- **Important symbols/configuration**:
  - Standard OpenType/TrueType tables are present: `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `OS/2`, `post`, plus layout tables `GSUB` and `GPOS`.
  - Name metadata identifies:
    - Family/style: **Raleway ExtraBold / Regular**
    - PostScript name: **Raleway-ExtraBold**
    - Version: **3.000**
    - Autohint provenance string includes `ttfautohint (v1.5)` with Latin/Cyrillic hinting options.
  - Embedded license/notice text indicates **SIL Open Font License 1.1** and Reserved Font Name “Raleway”.
- **Dependencies**: Consumed by font/rendering stacks (e.g., FreeType/Pango/Qt/Cairo/browser engines) wherever banner generation occurs; no direct runtime code dependency inside repo logic.
- **Integration role**: Serves as a pinned visual asset for reproducible typography in `security/gnupg/artwork/banner` outputs.
- **Risks**:
  - **License compliance**: redistribution/modification must preserve OFL terms and Reserved Font Name constraints.
  - **Binary-change opacity**: diffs are hard to review; accidental replacement/tampering is easy to miss.
  - **Rendering variance**: output can differ across platforms if fallback fonts are used or shaping engines differ.
- **Study notes**:
  - Treat as immutable asset unless typography update is intentional.
  - If changed, verify metadata/tables with `fonttools/ttx` and document source + license continuity.
  - Keep deterministic banner pipelines pinned to this file to avoid layout drift.

