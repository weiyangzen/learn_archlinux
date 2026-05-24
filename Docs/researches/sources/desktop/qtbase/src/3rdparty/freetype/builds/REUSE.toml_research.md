# Research: sources/desktop/qtbase/src/3rdparty/freetype/builds/REUSE.toml

Source group: `group-013897-0a6dc9f5ad89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/builds/REUSE.toml`

### Purpose
Defines REUSE compliance metadata overrides for specific FreeType build files whose in-file copyright continuation lines are not automatically parsed by `reuse`.

### Important symbols / configuration
- `version = 1`: REUSE TOML schema version.
- `[[annotations]]`: one annotation block applied to multiple files:
  - `path = ["unix/ftconfig.h", "unix/ftsystem.c", "windows/ftdebug.c"]`
  - `comment`: explains why override exists (parser limitation: missing leading `Copyright` token).
  - `precedence = "override"`: explicit metadata here takes priority over detected file metadata.
  - `SPDX-FileCopyrightText = "... David Turner, Robert Wilhelm, and Werner Lemberg"`
  - `SPDX-License-Identifier = "FTL OR GPL-2.0-only"`

### Dependencies
- REUSE tooling (e.g., `reuse lint`) consuming `REUSE.toml`.
- SPDX license expression support (`FTL OR GPL-2.0-only`).
- Relative paths must match repository layout under this FreeType subtree.

### Integration role
Acts as licensing normalization glue in Qt’s vendored FreeType third-party code, ensuring these files pass automated license/compliance checks even when headers are imperfectly machine-readable.

### Risks
- Path drift: if files move/rename, override silently stops applying.
- License drift: if upstream file licensing changes, stale override could misreport compliance.
- Broad override precedence may mask parser improvements or genuine metadata mismatches if not periodically reviewed.

### Study notes
- Treat this as compliance infrastructure, not build/runtime config.
- For audits, verify:
  1. listed files still exist at these paths,
  2. file headers still correspond to declared copyright/license,
  3. override is still needed with current REUSE tool version.

