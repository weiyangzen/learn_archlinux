# Research: sources/gaming/wine/dlls/icuin/Makefile.in

Source group: `group-018895-f90bdf618914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/icuin/Makefile.in`
- **Purpose:** Defines Wine build metadata for `icuin.dll`.
- **Important symbols/configuration:**
  - `MODULE = icuin.dll` sets output DLL name.
  - `EXTRADLLFLAGS = -Wb,--data-only` marks this as a data-only DLL (no normal code sections expected).
  - `SOURCES = icuin.spec` means exports are driven entirely by the spec file.
- **Dependencies:** Wine’s DLL/spec build tooling (`winebuild`) and whatever `icu.*` import target is resolved at link/load time.
- **Integration role:** This file wires the module as a thin export-forwarding shim rather than an implemented ICU engine.
- **Risks:** If forwarding expectations change (new exports, calling convention changes), this minimal build file will not catch semantic issues; failures surface at runtime.

### `sources/gaming/wine/dlls/icuin/icuin.spec`
- **Purpose:** Export table for `icuin.dll` that forwards a large ICU API surface to `icu.<symbol>` implementations.
- **Important symbols/configuration:**
  - Export declaration pattern: `@ <calling-convention> <export>(<signature>) icu.<target>`.
  - Mixed `cdecl` and `varargs` exports, which is ABI-critical.
  - Major API families covered by prefix: `ucal_`, `ucol_`, `udat_`, `unum_`, `uregex_`, `uspoof_`, `utrans_`, etc. (calendar, collation, date/number formatting, regex, spoof checks, transliteration, locale/region data).
- **Dependencies:** External ICU runtime providing matching symbols and compatible ABI/signatures for all forwarded entries.
- **Integration role:** Compatibility bridge so Windows software expecting `icuin.dll` can call ICU services through Wine without Wine reimplementing those functions.
- **Risks:**
  - ABI mismatch risk is high: wrong calling convention, varargs handling, or type-width assumptions (`long`/pointer sizes) can crash.
  - ICU version skew can cause missing entry points or behavior drift.
  - Maintenance burden: long manual export list can silently diverge from consumer expectations.
- **Study notes:**
  - Treat this as a contract file; verify changes with symbol-diff tooling against target ICU versions.
  - When debugging “entry point not found” or locale/formatting regressions, inspect this spec first, then host ICU symbol availability.

