# Research: sources/desktop/qtbase/util/unicode/data/Scripts.txt

Source group: `group-017498-38fd95ad04ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/unicode/data/Scripts.txt`

### Purpose
- Canonical Unicode Script property table (UCD, Unicode 17.0.0) mapping code point ranges to `Script` values.
- Input data for Qt’s Unicode table generator, not runtime source code.

### Important symbols / configuration
- Header metadata pins version/date (`Scripts-17.0.0.txt`, 2025-07-24).
- `# @missing: 0000..10FFFF; Unknown` defines default script for unspecified code points.
- Record format is range + script name:
  - `XXXX..YYYY ; ScriptName # ...`
  - Singletons use `XXXX ; ScriptName`.
- Includes large “umbrella” scripts (`Common`, `Inherited`) and many script-specific blocks (up to new Unicode 17 scripts like `Sidetic`, `Tai_Yo`, `Tolong_Siki`, `Beria_Erfe`).

### Dependencies
- Parsed by [`main.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/util/unicode/main.cpp) in `readScripts()` (`readUnicodeFile("Scripts.txt", ...)` + `parseHexRange`).
- Script names must match `scriptMap` from `initScriptMap()` in the same file.
- Update workflow and cross-component requirements documented in [`README`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/util/unicode/README).

### Integration role
- Drives assignment of `UnicodeData::p.script` per code point during table generation.
- Indirectly affects text segmentation/shaping/script classification across Qt text stack via generated Unicode tables.
- Legacy helper [`writingSystems.sh`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/util/unicode/writingSystems.sh) also scrapes this file (with old Unicode-4-era assumptions).

### Risks
- Hard failure on unknown script names: parser aborts with `Unhandled script property value` if file introduces a script absent from `scriptMap`.
- Unicode version bumps require synchronized updates beyond this file (at least `QChar::Script`, HarfBuzz script mapping, fontconfig language/script handling per README).
- `writingSystems.sh` is historically stale and may misrepresent modern script sets if reused without modernization.

### Study notes
- For upgrades, verify all script identifiers in `Scripts.txt` are represented in `initScriptMap()` and downstream script consumers noted in README.
- Treat `@missing` semantics as critical for default behavior; avoid assuming explicit enumeration of all code points.
- This file is data-authoritative; logic bugs are usually in parser/mapping layers, not in the UCD data itself.

