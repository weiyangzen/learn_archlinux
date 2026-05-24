# Research: sources/gaming/wine/tools/sfnt2fon/Makefile.in

Source group: `group-020490-cab9b2b4aa4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/sfnt2fon/Makefile.in`

- **Purpose**: Build config for the `sfnt2fon` tool (TTF bitmap -> Windows `.fnt`/`.fon` converter).
- **Important configuration**
  - `PROGRAMS = sfnt2fon`: declares one executable target.
  - `SOURCES = sfnt2fon.c`: single-source tool.
  - `UNIX_LIBS = $(FREETYPE_LIBS)` and `UNIX_CFLAGS = $(FREETYPE_CFLAGS)`: hard dependency on FreeType compile/link flags.
- **Dependencies**
  - Build-time dependency on FreeType being discovered by the parent build system (`FREETYPE_*` vars).
- **Integration role**
  - Sits under Wine `tools/`; this is an auxiliary generator utility, not runtime Wine DLL code.
- **Risks**
  - If FreeType detection is missing/misconfigured, build can succeed only in stub mode (handled in C file), reducing functionality.
- **Study notes**
  - Minimal Makefile logic; real behavior and format-writing details are entirely in `sfnt2fon.c`.

---

## `sources/gaming/wine/tools/sfnt2fon/sfnt2fon.c`

- **Purpose**
  - Converts bitmap-capable SFNT/TTF fonts into legacy Windows font resources:
    - single `.fnt` (`-s`)
    - multi-font NE `.fon` with `FONTDIR` + `FONT` resources.
  - Explicitly “bitmap-only” path; uses pixel-size glyph loading and writes monochrome font bitmaps.

- **Important symbols / configuration**
  - Compile gate: `#ifdef SONAME_LIBFREETYPE`; otherwise builds a stub `main()` that errors out.
  - CLI options via `parse_options` + `option_callback`:
    - `-d` default char, `-o` output path, `-q` quiet, `-r` DPI (default 96), `-s` `.fnt` mode.
  - Core data structs:
    - `FONTINFO16`, `FNT_HEADER`, `CHAR_TABLE_ENTRY` for Windows FNT layout.
    - `eblcHeader_t`, `bitmapSizeTable_t` for parsing FreeType-loaded EBLC table metadata.
    - `struct fontinfo` aggregates header, char table, payload bytes.
  - Encoding support:
    - Static cp tables for 874/1250–1257; default to 1252.
    - `lookup_charset()` maps codepage -> Windows charset constants.
    - `get_char_table()` builds 0x00–0xFF Unicode mapping per codepage.

- **Dependencies**
  - FreeType APIs: face loading, pixel sizing, SFNT name/OS2/EBLC table access, glyph metrics/bitmaps.
  - Wine tool helpers from `../tools.h`: output serialization (`put_word`, `put_dword`, `put_data`, `align_output`, buffer flush), option parsing, alloc/string helpers, signal setup.
  - Wine/Windows type headers (`windef.h`, `wingdi.h`, etc.) for binary-compatible types/constants.

- **Integration role**
  - Produces Windows-compatible font resource binaries likely used in compatibility/testing/tooling flows requiring old FNT/FON assets.
  - For `.fon`, emits:
    - DOS stub (`MZ_hdr`)
    - NE header/resource tables
    - `FONTDIR` and per-size `FONT` resources aligned to 16-byte boundaries.

- **Risks / sharp edges**
  - **Assumptions on glyph availability**: missing glyphs only warn (unless load fails hard), so output may be incomplete.
  - **Heuristic ascender fallback**: if EBLC ascender table is unusable, uses `Aring` (`0xC5`) metrics; may fail or skew non-Latin fonts.
  - **Legacy format constraints**: fixed char range (`first_char..0xff`), 1-color output flag (`DFF_1COLOR`), charset mapping is manual/incomplete.
  - **Potential null assumptions**: code assumes OS/2 table exists (`os2->...`) and uses family-name hacks (`Courier`, `Fixedsys`, `System`) for leading values.
  - **Global output state** and `atexit` unlink behavior mean interrupted/failed runs intentionally remove partial output.

- **Study notes**
  - `fill_fontinfo()` is the main pipeline: load face -> compute metrics -> map chars -> build char table -> pack bitmap bytes -> append face name.
  - `put_fontdir()` writes reduced fontdir entry shape; `put_font()` writes full FNT payload.
  - `main()` handles multi-size argument tuples `ppem,enc,avg_width` and constructs resource/name tables for `.fon` packaging.

