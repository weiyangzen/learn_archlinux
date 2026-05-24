# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/tools/ftrandom/ftrandom.c

Source group: `group-013948-552449898c2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/tools/ftrandom/README`

**Purpose**
- Defines `ftrandom` as a font-fuzzing harness for FreeType: pick valid fonts, inject random byte errors, then run parse/load/optional outline and raster tests to catch crashes/hangs.

**Important configuration / behavior**
- Core switches: `--dir`, `--ext`, `--all`, `--error-count`, `--error-fraction`, `--check-outlines`, `--rasterize`, `--nohints`, `--test`.
- Defaults documented:
  - Font root via `GOOD_FONTS_DIR` (default `/usr/local/share/fonts`).
  - Result directory `results`.
  - Built-in extensions list (`ttf/otf/ttc/cid/pfb/...`).
- Timeout policy: if a test exceeds 20s, keep testcase; otherwise remove it.

**Dependencies**
- Requires FreeType test binary plus a local corpus of “good” fonts.
- Recommends running under sanitizers or Valgrind for stronger bug surfacing.

**Integration role**
- Developer QA/fuzz utility in FreeType’s tools; not part of production font rendering path in Qt/qtbase runtime.

**Risks / caveats**
- README option spelling mismatch with code: docs use `--result`, implementation uses `--results`.
- No recursive font directory traversal; easy to miss corpus files.
- Random mutation only (single-byte style), so coverage is broad but shallow versus structured fuzzing.

**Study notes**
- Treat this as a legacy random fault injector and crash reproducer workflow, useful for quick robustness checks and generating minimized “bad font” artifacts in `results/`.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/tools/ftrandom/ftrandom.c`

**Purpose**
- Implements continuous random mutation + execution loop:
  1. discover candidate font files,
  2. copy and corrupt bytes,
  3. fork child tester using FreeType APIs,
  4. kill on timeout,
  5. keep failing/hanging testcases, delete passing ones.

**Important symbols / configuration**
- Global toggles:
  - `check_outlines`, `nohints`, `rasterize`, `results_dir`.
  - Mutation parameters: `error_count`, `error_fraction`.
  - `font_size` (`FT_F26Dot6`, default `12*64`).
- Corpus defaults:
  - `GOOD_FONTS_DIR` and `default_dir_list`.
  - `default_ext_list`.
- Key functions:
  - `FindFonts`: non-recursive directory scan + extension filtering.
  - `figurefiletype`: crude magic-byte detection (`isbinary/isascii/ishex`) affecting mutation character set.
  - `copyfont`: clones font and injects random mutations.
  - `ExecuteTest` / `TestFace`: initialize FreeType, open face(s), iterate all glyphs, optional `FT_Outline_Decompose` and `FT_Render_Glyph`.
  - `do_test`: fork/timeout orchestration and result retention.
- CLI parsing in `main` supports `--results` (plural), `--size`, `--test`, etc.

**Dependencies**
- POSIX/process APIs: `fork`, `waitpid`, `alarm`, `signal`, `kill`, `opendir/readdir`, `stat`, `unlink`.
- FreeType APIs: `FT_Init_FreeType`, `FT_New_Face`, `FT_Load_Glyph`, `FT_Outline_Decompose`, `FT_Render_Glyph`, cleanup calls.
- Uses `_XOPEN_SOURCE 600` for required libc symbols.

**Integration role**
- Standalone FreeType robustness/fuzz test tool vendored under Qt’s 3rdparty FreeType sources; primarily for maintainers and CI/tooling experimentation.

**Risks / potential defects**
- `getRandom` condition uses `if ( low - high < 0x10000L )`, likely intended `high - low`; current form is almost always true for valid ranges.
- Timeout kill signal is `SIGFPE` (unusual choice); behavior depends on platform/signal handling.
- `copyfont` uses text modes `"r"` / `"w+"` instead of binary modes, which is non-portable on Windows-like CRT behavior.
- Minimal validation around `argv[++i]` could read past args for malformed input.
- `FT_Render_Glyph` called regardless of prior `FT_Load_Glyph` success in some paths; may rely on FreeType state guarantees.

**Study notes**
- This is not coverage-guided fuzzing; it is deterministic stress over random byte corruption.
- The outline callbacks intentionally no-op; the value is exercising decomposition traversal, not geometry processing.
- `--test` path is critical for debugger workflows (runs in current process, no fork loop).

