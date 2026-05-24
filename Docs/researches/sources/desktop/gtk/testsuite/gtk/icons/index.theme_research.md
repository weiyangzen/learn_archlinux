# Research: sources/desktop/gtk/testsuite/gtk/icons/index.theme

Source group: `group-010767-7d65f5557cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/gtk/icons/index.theme`

### Purpose
Defines a **test icon theme** used by GTK tests to exercise icon theme lookup/selection behavior across multiple directory types and size-matching rules.

### Important symbols / configuration
- `[Icon Theme]`
  - `Name=Icons`, `Comment=Testing of the Icon theme code`
  - `Example=16x16/simple.png` (sample icon path for theme metadata)
  - `Inherits=icons2` (fallback theme chain)
  - `Directories=16x16,16x16s,32x32,32x32s,scalable,15,16-22,25+,35+` (searchable subtheme entries)
- Directory sections model all key matching modes:
  - `Type=Fixed`: exact-size directories (`16x16`, `32x32`, `15`)
  - `Type=Scalable`: ranged scaling (`16x16s`, `32x32s`, `scalable`, `25+`, `35+`)
  - `Type=Threshold`: tolerance around nominal size (`16-22` with `Size=19`, `Threshold=3`)
- Range controls:
  - `MinSize`/`MaxSize` govern scalable acceptance windows.
  - Threshold section implicitly covers `16..22` via `19 ± 3`.

### Dependencies
- Relies on GTK icon theme parser/loader and freedesktop-style `index.theme` semantics.
- Depends on actual icon files/directories matching listed names and sizes.
- Uses inherited theme `icons2` for fallback resolution.

### Integration role
- Acts as a fixture in `testsuite/gtk/icons` to validate:
  - directory selection by requested icon size,
  - behavior differences between `Fixed`, `Scalable`, and `Threshold`,
  - fallback via `Inherits`.

### Risks / edge cases
- If listed directories or expected files are missing, tests may fail for fixture reasons rather than logic regressions.
- Overlapping scalable ranges (`25+`, `35+`) can create ambiguous candidate ordering; tests must assert deterministic selection policy.
- Very large `MaxSize=1000` in `35+` may mask fallback paths if selection prefers this range too broadly.

### Study notes
- Good minimal specimen for understanding GTK size matching:
  - exact match (`Fixed`),
  - bounded interpolation (`Scalable`),
  - tolerance band (`Threshold`),
  - inherited fallback.
- When tracing test failures, first map requested size to eligible sections, then verify resolution priority and inheritance behavior.

