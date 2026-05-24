# Research: sources/input/xkeyboard-config/man/man.xsl

Source group: `group-022812-9b0975175988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/man/man.xsl`

### Purpose
Transforms an `xkbConfigRegistry` XML document into a plaintext roff man page (`XKEYBOARD-CONFIG(7)`), including generated sections for models, layouts/variants, options, and file paths.

### Important symbols / configuration
- Root stylesheet: `xsl:stylesheet version="1.0"` (XSLT 1.0).
- Output config:  
  - `xsl:output method="text" encoding="UTF-8" doctype-system="xkb.dtd"`  
  - Emits troff/groff man macros as plain text.
- Main entry template: `match="/xkbConfigRegistry"`  
  - Writes static man page scaffold and applies:
    - `modelList`
    - `layoutList`
    - `optionList`
- Build-time placeholders embedded in emitted text:
  - `@vendorversion@`
  - `@xkb_base@`
- Table-generation templates:
  - `match="modelList"`: `configItem/name` + `configItem/description`.
  - `match="layoutList"`: layout rows plus `layout(variant)` rows from `variantList/variant`; inserts `_` separators between layout blocks.
  - `match="optionList"`: one `.SS` subsection per `group`, then boxed `.TS` table for each group’s `option` entries.

### Dependencies
- Input XML schema assumptions:
  - Root `xkbConfigRegistry`
  - `modelList/model/configItem`
  - `layoutList/layout/configItem` and optional `variantList/variant/configItem`
  - `optionList/group/configItem` and `group/option/configItem`
- Toolchain expectation: XSLT processor (e.g., `xsltproc`) and man/tbl-compatible roff rendering.

### Integration role
- Documentation generation layer for `xkeyboard-config` data registry.
- Converts registry metadata into user-facing manual content that tracks available models/layouts/options without hand-editing.
- Keeps man page aligned with current XML registry content during packaging/build.

### Risks / edge cases
- Strongly schema-coupled: missing or renamed XML nodes silently produce incomplete sections.
- No escaping/sanitization for roff-sensitive characters in descriptions; unusual text could render badly.
- XSLT 1.0 + plain text output limits richer formatting control.
- Uses relative navigation (`../../configItem/name`) in variant loop; structural XML changes could break variant labeling.

### Study notes
- Useful reference for how xkeyboard-config exposes registry data to users.
- Shows practical roff table patterns (`.TS`, `T{ ... T}`) generated from structured XML.
- Placeholder tokens indicate this file is part of a templated build/install pipeline, not final shipped man text.

