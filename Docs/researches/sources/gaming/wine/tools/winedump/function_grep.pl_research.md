# Research: sources/gaming/wine/tools/winedump/function_grep.pl

Source group: `group-020502-9a5572124483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/winedump/Makefile.in`
- **Purpose:** Build manifest for `winedump` and helper script installation.
- **Important symbols/config:** `PROGRAMS = winedump`, `SCRIPTS = function_grep.pl`, `SOURCES = ...` (module list), `INSTALL_DEV` installs both binary and script.
- **Dependencies:** Autotools-style `Makefile.in` conventions and Wine build system variables.
- **Integration role:** Defines compilation unit membership for all dump/spec-mode features; missing file here means feature not built.
- **Risks/study notes:** Source list is authoritative for linkage; check this file first when adding/removing parsers.

## `sources/gaming/wine/tools/winedump/README`
- **Purpose:** User/developer guide for `winedump`, especially `.spec` generation and forwarding DLL workflows.
- **Important symbols/config:** Modes (`dump`, `spec`), advanced flags (`-c`, `-t`, `-f`, `-I`, `-v`), and generated artifacts (`.spec`, `_dll.h`, `_main.c`, `Makefile.in`, install script).
- **Dependencies:** Relies on Wine toolchain (`winebuild`, `autoconf`, `configure`) and external prototype extraction (`grep`, `function_grep.pl`).
- **Integration role:** Explains why `winedump` exists in Wine reimplementation pipeline and Winelib/native-DLL bridging.
- **Risks/study notes:** Documentation is historically rich but old in places (tooling/version assumptions). Treat as conceptual reference, then verify behavior in current code paths (`main.c`, symbol search/output modules).

## `sources/gaming/wine/tools/winedump/debug.c`
- **Purpose:** Dump debug-related formats: CodeView (.DBG sections), COFF symbol tables, FPO, and STABS.
- **Important symbols/config:** `cv_base`, `dump_codeview_headers()`, `dump_codeview_all_modules()`, `dump_coff_symbol_table()`, `dump_frame_pointer_omission()`, `dump_stabs()`.
- **Dependencies:** Uses core memory readers `PRD()`/`Offset()`, CodeView/STABS structures from Wine headers, and helper printers like `get_time_str()`, `get_guid_str()`, `codeview_dump_symbols()`.
- **Integration role:** Backend for PE/DBG debug stream introspection used by dump mode.
- **Risks/study notes:** Multiple subsections are `NOT YET IMPLEMENTED`; several `FIXME` pointer-validity comments indicate fragile parsing on malformed input. Prioritize bounds-hardening before feature expansion.

## `sources/gaming/wine/tools/winedump/dos.c`
- **Purpose:** Print DOS MZ header fields from input image.
- **Important symbols/config:** `dos_dump()` reads `IMAGE_DOS_HEADER` via `PRD(0, sizeof(...))`.
- **Dependencies:** `PRD()` from dump core and Win32 header definitions.
- **Integration role:** First-level dumper for `SIG_DOS` and also useful context for NE/LE/PE offset chaining.
- **Risks/study notes:** Minimal validation beyond header presence; assumes structure is readable and coherent.

## `sources/gaming/wine/tools/winedump/dump.c`
- **Purpose:** Central dump framework: file loading, signature detection, dumper dispatch, shared print/format helpers.
- **Important symbols/config:** Global buffer state `dump_base`/`dump_total_len`; safe accessor `PRD()`; dispatcher table `dumpers[]`; entry `dump_analysis()` and `dump_file()`.
- **Dependencies:** Wine utility helpers (`read_file`, `fatal`, `demangle`, `strmake`), POSIX file ops, and all format-specific `get_kind_*`/`*_dump` handlers.
- **Integration role:** Core runtime used by every dump-mode parser; also provides reusable string/time/GUID formatting.
- **Risks/study notes:** Global mutable state makes code non-reentrant/thread-unsafe. Parser correctness depends heavily on callers using `PRD()` consistently for bounds checks.

## `sources/gaming/wine/tools/winedump/emf.c`
- **Purpose:** Parse and print Enhanced Metafile (EMF) records, including embedded EMF+ data.
- **Important symbols/config:** `dump_emfrecord()`, `get_kind_emf()`, `emf_dump()`; macros `EMRCASE`/`EMRPLUSCASE`; EMF+ parsing triggered via `EMR_GDICOMMENT` and `"EMF+"`.
- **Dependencies:** GDI and GDI+ enums/struct headers, `PRD()`, `dump_data` primitives.
- **Integration role:** Format module for `SIG_EMF`; reused by EMF spool dumper for nested record decoding.
- **Risks/study notes:** Many record types only header-dumped; some nested offset dereferences rely on trusted lengths. Good target for fuzz testing around variable-size fields (`offBmiSrc`, `offDx`, EMF+ `Size`).

## `sources/gaming/wine/tools/winedump/emfspool.c`
- **Purpose:** Parse EMF spool files and decode contained spool records and optional nested EMF streams.
- **Important symbols/config:** `EMFSPOOL_VERSION`, record `ulID` enum, `dump_emfspool_record()`, `read_wstr()`, `get_kind_emfspool()`.
- **Dependencies:** `PRD()`, `dump_emfrecord()` from `emf.c`, `dump_data()`, Unicode formatter `get_unicode_str()`.
- **Integration role:** Dedicated dumper for print spool captures (`SIG_EMFSPOOL`), bridging spool envelope with EMF payload decode.
- **Risks/study notes:** Corruption paths call `fatal()` (hard exit). Offset-heavy format; verify arithmetic and trust boundaries when extending record-specific decoders.

## `sources/gaming/wine/tools/winedump/font.c`
- **Purpose:** Dump legacy Windows `.fnt` bitmap font headers.
- **Important symbols/config:** Packed `WINFNT`/`FONTINFO16`; `get_kind_fnt()` accepts versions `0x200`/`0x300`; `fnt_dump()` prints key metrics.
- **Dependencies:** WinNT types plus `PRD()` access.
- **Integration role:** `SIG_FNT` parser for standalone font resources.
- **Risks/study notes:** Explicit FIXME notes missing support for NE/PE-wrapped fonts; current detection is only raw `.fnt` layout.

## `sources/gaming/wine/tools/winedump/function_grep.pl`
- **Purpose:** Extract C/C++ function prototypes from source/header files for spec-mode symbol matching.
- **Important symbols/config:** CLI `-v` invert mode; regex-driven parser tracks nesting/comments/preprocessor/`extern "C"`; outputs normalized signatures.
- **Dependencies:** Perl runtime; called by winedump prototype-search flow documented in README.
- **Integration role:** External helper script installed with tool; critical for `spec -I ... -c/-t/-f` quality.
- **Risks/study notes:** Heuristic regex parsing can fail on complex modern C++ constructs/macros; errors `die` on argument syntax edge cases. Valuable to test against current SDK headers.

## `sources/gaming/wine/tools/winedump/le.c`
- **Purpose:** Dump LE/LX/VxD executable metadata (header, object table, names).
- **Important symbols/config:** `dump_le_header()`, `dump_le_objects()`, `dump_le_names()`, `le_dump()`; custom structs for object/page maps.
- **Dependencies:** DOS header for `e_lfanew`, `IMAGE_VXD_HEADER`, `PRD()`.
- **Integration role:** Legacy executable format support (`SIG_LE`) in unified dump mode.
- **Risks/study notes:** Multiple major areas are placeholders (“Not Implemented”): resources, modules, entries, fixups, VxD descriptor. Good for incremental completion if LE/VxD analysis matters.

## `sources/gaming/wine/tools/winedump/lib.c`
- **Purpose:** Dump COFF archive (`.lib`) structure, import-object members, linker members, and sectioned object content.
- **Important symbols/config:** `get_kind_lib()`, `lib_dump()`, `dump_import_object()`, `dump_long_import()`; handles first/second linker member endian differences.
- **Dependencies:** Archive/COFF structs from WinNT, global dump flags (`do_dumpheader`, `do_dump_rawdata`, `do_debug`), CodeView symbol dumper for `.debug$S`.
- **Integration role:** Static/import library inspection path (`SIG_COFFLIB`) in dump mode.
- **Risks/study notes:** Relies on header-declared sizes and partial heuristics for import naming (`FIXME` for missing name resolution path). Validate on malformed archives.

## `sources/gaming/wine/tools/winedump/lnk.c`
- **Purpose:** Parse Windows shortcut (`.lnk`) format including link info, optional strings, and extra data blocks.
- **Important symbols/config:** `SLDF_*` flags, `LINK_HEADER`, offset-driven readers `fetch_block()`/`fetch_string()`, block decoders (`dump_darwin_id`, `dump_property_storage`, etc.).
- **Dependencies:** `PRD()`, GUID/string helpers, binary table for Darwin base85 GUID decoding.
- **Integration role:** `SIG_LNK` dumper for shell-link forensic/debug usage.
- **Risks/study notes:** Stateful global `offset` parser with many variable-length structures; corruption can desync parse sequence. Property storage parsing is partially opaque (`unknown*` fields).

## `sources/gaming/wine/tools/winedump/main.c`
- **Purpose:** CLI option parsing, mode selection (`dump/spec/sym`), and top-level execution flow.
- **Important symbols/config:** Global `_globals globals`; `option_table`; mode handlers (`do_spec`, `do_dump`, `do_demangle`); section filters (`globals_dump_sect*`); symbol filtering (`symbol_searched`, `symbol_finish`).
- **Dependencies:** All core modules via `winedump.h`, symbol extraction/generation pipeline (`dll_open`, `symbol_search`, `output_*`), dumper entrypoints.
- **Integration role:** Control plane for entire tool; enforces mode exclusivity and option semantics.
- **Risks/study notes:** Some option parsing is permissive/legacy (string splitting, manual arg handling). `-t`/`-f` meanings depend on mode, so regression tests should cover both dump/spec parsing branches.

## `sources/gaming/wine/tools/winedump/mf.c`
- **Purpose:** Dump classic Windows Metafile (WMF) records.
- **Important symbols/config:** `dump_mfrecord()` dual-handles `METAHEADER` at offset 0 and `METARECORD` afterward; `get_kind_mf()` checks `mtType`, `mtHeaderSize`, `mtVersion`; `mf_dump()` loops until parse failure.
- **Dependencies:** `wingdi.h` metafile constants/structs, `PRD()`.
- **Integration role:** `SIG_MF` format backend complementing EMF/EMFSPOOL paths.
- **Risks/study notes:** Prints many record types generically by opcode/size; limited semantic decode for record payload fields.

## `sources/gaming/wine/tools/winedump/minidump.c`
- **Purpose:** Comprehensive minidump stream decoder (`MDMP`) for threads, modules, memory, exceptions, handles, system info, token/thread-name streams, and more.
- **Important symbols/config:** `get_kind_mdmp()`, `mdmp_dump()`, `get_mdmp_str()`, `dump_mdmp_data()`, `globals_dump_sect()` gating for selective output.
- **Dependencies:** `dbghelp.h` minidump structures, `winver.h` constants, many shared formatters from `dump.c`.
- **Integration role:** High-value diagnostics backend (`SIG_MDMP`) with fine-grained section filtering tied to `-j` options in `main.c`.
- **Risks/study notes:** Very large switch with evolving stream revisions; prone to structure-size/version drift. Contains at least one visible typo (`wMonth` printed twice in `dump_system_time`), suggesting need for targeted output-validation tests.

## `sources/gaming/wine/tools/winedump/misc.c`
- **Purpose:** Generic helper utilities for string manipulation, file open, and fatal error handling.
- **Important symbols/config:** `str_substring`, `str_replace`, `str_match`, `str_find_set`, `str_toupper`, `open_file`, `fatal`.
- **Dependencies:** Global verbosity macros/state (`VERBOSE`), allocator/helpers from broader Wine utility layer.
- **Integration role:** Shared plumbing used by spec-generation/output code paths.
- **Risks/study notes:** `str_replace()` performs in-place memmove and returns next position, so caller buffer sizing/iteration correctness is critical. `fatal()` exits process immediately, affecting error-recovery strategy across modules.

