# Research: sources/desktop/glib/glib/glib-mirroring-tab/gen-mirroring-tab.c

Source group: `group-009858-91590fa9a0e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/glib/glib-mirroring-tab/gen-mirroring-tab.c`

- **Purpose**: Standalone generator that reads Unicode `BidiMirroring.txt` and emits `gmirroringtable.h`, including compressed lookup tables/macros for mirroring code points.
- **Important symbols/config**:
  - `UNICODE_CHARS` = `0x110000` (full Unicode scalar space).
  - Global `table[UNICODE_CHARS]` stores signed delta `mirror - codepoint`.
  - `max_dist` tracks max absolute delta to choose delta storage width (`gint8`/`gint16`/`gint32`).
  - `table_name` = `"Mir"`, `macro_name` = `"GLIB_GET_MIRRORING"`.
  - CLI: `gen-mirroring-tab max-lookups /path/to/BidiMirroring.txt`.
- **Dependencies**:
  - GLib (`glib.h`, `glib/gstdio.h`, `g_fopen`).
  - Local compressor API `pack_table()` from `packtab.h`.
  - Standard C stdio/stdlib.
- **Integration role**:
  - Build-time codegen utility (not runtime library code).
  - Converts Unicode data file into a generated header consumed elsewhere in GLib Unicode handling.
- **Risks/edge cases**:
  - Large static memory footprint (~4.4MB table of `signed int`).
  - Input parsing is strict; malformed lines abort generation.
  - `max_depth < 2` rejected; too-high depth may increase generation time.
  - Uses `"rte"` mode with `g_fopen`; portability depends on GLib/C runtime behavior.
- **Study notes**:
  - Mirroring values are encoded as **delta**, then reconstructed via `GLIB_GET_MIRRORING(x) ((x) + DELTA(x))`.
  - Generator is data-driven and currently hardwired to `BidiMirroring.txt`.

---

## FILE: `sources/desktop/glib/glib/glib-mirroring-tab/meson.build`

- **Purpose**: Meson target definition for the generator executable.
- **Important symbols/config**:
  - `executable('gen-mirroring-tab', ['gen-mirroring-tab.c', 'packtab.c'], ...)`.
  - `install: false` (tool is build helper only).
- **Dependencies**:
  - `libglib_dep`, `app_profile_dep`.
- **Integration role**:
  - Ensures codegen tool is compiled during build pipeline where mirroring header generation is needed.
- **Risks/edge cases**:
  - If dependent Meson variables are missing/misconfigured, generator build fails.
- **Study notes**:
  - `packtab.c` is directly linked into tool; no separate library boundary here.

---

## FILE: `sources/desktop/glib/glib/glib-mirroring-tab/packtab.c`

- **Purpose**: Generic table-packing engine that compresses large integer lookup tables into multi-level indexed arrays plus accessor macro.
- **Important symbols/config**:
  - `pack_table(...)` public entry point.
  - `solve()` + backtracking `bt()` search partition strategy up to `max_depth`.
  - `most_binary()` trims effective table size `N` toward power-of-two-friendly shape.
  - `write_out()`/`write_source()`/`write_array()` emit C code and macro.
  - `packtab_version` metadata used in generated comments.
- **Dependencies**:
  - Standard C (`qsort`, `malloc`, `memmove`, stdio).
  - Interface contract from `packtab.h`.
- **Integration role**:
  - Core compression primitive reused by generator to reduce generated lookup table memory and lookup depth.
  - Produces compile-time C arrays/macros, not runtime dynamic structures.
- **Risks/edge cases**:
  - Heavy global mutable state; not thread-safe/reentrant.
  - Static arrays sized for up to `2^21` entries; assumptions must hold.
  - Search complexity can grow with `max_depth` and data shape.
  - `malloc` only checks `tab` pointer; algorithm otherwise assumes internal buffers are sufficient.
- **Study notes**:
  - Algorithm clusters blocks, deduplicates equal clusters via sorting/permutation, and recursively builds levels.
  - Chooses intermediate key width (`PACKTAB_UINT8/16/32`) by level cardinality to minimize output size.
  - Access macro composes shifts/masks per chosen partition.

---

## FILE: `sources/desktop/glib/glib/glib-mirroring-tab/packtab.h`

- **Purpose**: C API declaration for the PackTab compressor.
- **Important symbols/config**:
  - `#define packtab_version 3`.
  - `int pack_table(...)` signature with output `FILE *out` and naming/type parameters for emitted code.
  - `extern "C"` guards for C++ compatibility.
- **Dependencies**:
  - Requires `FILE` type availability from including translation unit (header itself does not include `<stdio.h>`).
- **Integration role**:
  - Contract between generator (`gen-mirroring-tab.c`) and implementation (`packtab.c`).
- **Risks/edge cases**:
  - Implicit dependency on prior `stdio.h` include can cause compile issues if included in isolation.
- **Study notes**:
  - API is intentionally generic: caller controls default key, max depth, formatting width, symbol names, and key type labels for emitted source.

