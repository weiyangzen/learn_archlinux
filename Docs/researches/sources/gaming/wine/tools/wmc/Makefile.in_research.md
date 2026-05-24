# Research: sources/gaming/wine/tools/wmc/Makefile.in

Source group: `group-020508-1555fbdd23ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/wmc/Makefile.in`
- **Purpose:** Build script fragment for the `wmc` tool in Wine’s `tools/wmc` subtree.
- **Important symbols/config:** `PROGRAMS = wmc`; `SOURCES` includes lexer/parser/output/PO modules and manpage template; `wmc_EXTRADEFS` injects `BINDIR`/`DATADIR`; `UNIX_LIBS = $(GETTEXTPO_LIBS)` enables gettext PO support when available.
- **Dependencies:** Build-system macros from Wine; optional gettext-po library linkage.
- **Integration role:** Defines compilation unit boundaries and install target (`INSTALL_DEV`).
- **Risks:** Feature behavior differs by build flags/libs (notably PO support), so runtime capabilities depend on configure results.
- **Study notes:** `mcy.y` is grammar source (generates parser artifacts); `wmc.man.in` is packaged with the binary.

## `sources/gaming/wine/tools/wmc/lang.c`
- **Purpose:** Static language/codepage registry plus lookup/diagnostic display utilities.
- **Important symbols/config:** `languages[]` sorted by language ID; `show_languages()` prints table; `find_language()` uses `bsearch`; `langcmp()` comparator.
- **Dependencies:** `struct language` from `lang.h`, `ARRAY_SIZE` macro, C stdlib `bsearch`.
- **Integration role:** Supplies default DOS codepage mapping used by parser/scanner when language-specific codepage is not explicitly defined.
- **Risks:** Correctness depends on `languages[]` remaining sorted; entries are static/historical and may not match modern locale naming expectations.
- **Study notes:** Includes neutral and specific LCIDs; parser falls back to this table when no custom `Codepages` mapping exists.

## `sources/gaming/wine/tools/wmc/lang.h`
- **Purpose:** Public interface for language metadata in `wmc`.
- **Important symbols/config:** `struct language { id, doscp, name, country }`; `show_languages()`, `find_language()`.
- **Dependencies:** `winnls.h` for locale-related types/macros.
- **Integration role:** Shared contract used by parser, scanner, and CLI display logic.
- **Risks:** Minimal; ABI changes to `struct language` would ripple through modules.
- **Study notes:** `doscp` is central to legacy message source decoding behavior.

## `sources/gaming/wine/tools/wmc/mcl.c`
- **Purpose:** Lexical scanner for `.mc` files (tokenization, input decoding, scanner state).
- **Important symbols/config:** token keyword WCHAR constants; `char_table` character-class map; input mode auto-detection (`ASCII/UTF8/UNICODE`); `set_codepage`; `mcy_lex`; token table APIs (`add_token`, `lookup_token`).
- **Dependencies:** parser token defs (`mcy.tab.h`), global parser/scanner flags (`want_nl`, `want_line`, `want_file`), conversion helpers (`codepage_to_unicode`, `utf8_to_unicode`), globals `yyin`, line/char counters.
- **Integration role:** Feeds parser with grammar tokens, supports language-triggered codepage switching for message bodies, and initializes built-in keywords/severity/facility/language tokens.
- **Risks:** 
  - Mixed byte/unicode pushback stack uses `char *ungetstack` but stores `WCHAR` casts, potentially truncating non-ASCII code units.
  - Large static/manual scanner logic is sensitive to subtle state bugs.
  - Encoding autodetection heuristics can misclassify edge-case inputs.
- **Study notes:** Message text mode (`want_line`) collects full lines until `.` terminator line; codepage resets to default after each message block.

## `sources/gaming/wine/tools/wmc/mcy.y`
- **Purpose:** Yacc grammar and semantic actions for parsing message compiler sources into internal message/language structures.
- **Important symbols/config:** global parse state (`nodehead`, `lanblockhead`, `last_*`, `have_*`); grammar for `SeverityNames`, `FacilityNames`, `LanguageNames`, `Codepages`, message definitions; helper builders (`complete_msg`, `block_messages`, `add_cpxlat`).
- **Dependencies:** scanner tokens (`mcy_lex`), symbol table functions from lexer, language lookup (`find_language`), utility diagnostics, codepage validation/conversion policy from `utils`.
- **Integration role:** Central normalization stage: validates semantic constraints, builds per-message structures, then transposes into per-language block layout consumed by writers.
- **Risks:**
  - `tBASE` action switches on `base` instead of `$3` (appears to validate old value, not newly parsed one).
  - `check_languages()` index comparison logic may have boundary/ordering fragility.
  - Hard exits on many parse/semantic errors reduce recovery.
- **Study notes:** Real message ID packing: `id | (sev<<30) | (fac<<16)` plus optional custom bit (29). Language consistency across messages is enforced before output staging.

## `sources/gaming/wine/tools/wmc/po.c`
- **Purpose:** PO/POT and MO translation support for message resources.
- **Important symbols/config:** `write_pot_file`; `add_translations`; GNU MO binary reader (`struct mo_file`, byteswap, binary search); context encoding convention `#msgctxt#...#`.
- **Dependencies:** optional `libgettextpo` (`HAVE_LIBGETTEXTPO`); parser output `lanblockhead`; encoding helpers (`unicode_to_utf8`, `utf8_to_unicode`); locale mapping via `get_language_from_name`.
- **Integration role:** 
  - POT mode extracts English source strings for translators.
  - RES mode can prepend auto-translated language blocks from `.mo` files listed by `LINGUAS`.
- **Risks:** 
  - MO parsing uses manual offset checks; malformed files are partially validated but still sensitive area.
  - `convert_msgid_ascii` rejects non-ASCII msgids for translation lookup.
  - Locale name conversion (`unix_to_win_locale`) handles known modifiers only; unknowns are ignored.
- **Study notes:** If `po_dir` is absent, translation path still runs to strip embedded context markers from English strings.

## `sources/gaming/wine/tools/wmc/utils.c`
- **Purpose:** Shared diagnostics, Unicode/string helpers, UTF-8 conversion, codepage conversion, locale lookup, and output-buffer globals.
- **Important symbols/config:** `xyyerror`/`mcy_warning`/`error`; `utf8_to_unicode`; `unicode_to_utf8`; platform split for codepage conversion (`_WIN32` vs Wine NLS file loading on non-Windows); `get_language_from_name`.
- **Dependencies:** Wine NLS headers/types (`winternl.h`, `winnls.h`), global state (`input_name`, line/char), filesystem loader `read_file`, `nlsdirs`.
- **Integration role:** Infrastructure layer used by scanner/parser/PO/output code; non-Windows path emulates Windows codepage + locale behavior from NLS data files.
- **Risks:** 
  - Some conversion failures return `NULL`; callers must handle robustly.
  - Non-ASCII `unistricmp` case-folding is limited and warns.
  - NLS data presence in `nlsdirs` is a runtime dependency for non-UTF8 codepages/locales.
- **Study notes:** `output_buffer*` globals are defined here for write-path functions in other modules.

## `sources/gaming/wine/tools/wmc/utils.h`
- **Purpose:** Public declarations for utility module.
- **Important symbols/config:** diagnostics prototypes (with `printf` format attributes), Unicode/conversion helpers, codepage and locale APIs.
- **Dependencies:** `wmctypes.h`.
- **Integration role:** Common include for scanner/parser/output/PO modules.
- **Risks:** Header/API drift with `utils.c` can break compile/link quickly.
- **Study notes:** Format attributes help catch printf-style misuse at compile time.

## `sources/gaming/wine/tools/wmc/wmc.c`
- **Purpose:** CLI entry point and orchestration for parsing and output generation.
- **Important symbols/config:** options (`-c -d -D -H -i --nls-dir -o -O -P -u -v -V -W`); globals controlling behavior (`custombit`, `unicodein`, `rcinline`, `pedantic`); output format enum (`rc/res/pot`).
- **Dependencies:** parser (`mcy_parse`), writers (`write_*`), translation integration (`add_translations`), option/signal/path helpers from shared Wine tool infra.
- **Integration role:** Initializes environment (NLS dirs, command line string), parses input, dispatches to selected output pipeline.
- **Risks:** 
  - `-O` error text says “rc or res” though `pot` is supported (message inconsistency).
  - Cleanup unlinks outputs on failure via `atexit`; abrupt exits may remove partial artifacts unexpectedly (intentional but operationally relevant).
- **Study notes:** Auto-detects format by output extension when `-O` omitted; defaults to `.rc/.h` naming derived from input basename.

## `sources/gaming/wine/tools/wmc/wmc.h`
- **Purpose:** Core shared globals/prototypes for `wmc` components.
- **Important symbols/config:** `WMC_DEFAULT_CODEPAGE 28591`; external parser/scanner state flags/globals; token table APIs.
- **Dependencies:** `../tools.h`, `wmctypes.h`.
- **Integration role:** Couples lexer/parser/output modules through shared state and interfaces.
- **Risks:** Heavy global-state coupling increases side-effect sensitivity and testing complexity.
- **Study notes:** Default codepage is explicitly for non-message syntax parsing assumptions (ASCII-like grammar).

## `sources/gaming/wine/tools/wmc/wmc.man.in`
- **Purpose:** Manpage template documenting `wmc` usage, options, extensions, and limitations.
- **Important symbols/config:** documents `Codepages` extension syntax and translation options (`-P`, `-O` formats).
- **Dependencies:** package substitution token `@PACKAGE_STRING@`.
- **Integration role:** User-facing contract; useful for understanding intended behavior vs current code.
- **Risks:** Docs include known legacy caveats (e.g., decimal output marked non-functional); may diverge from implementation over time.
- **Study notes:** Explicitly states single-input-file limitation and newline/encoding behavior context.

## `sources/gaming/wine/tools/wmc/wmctypes.h`
- **Purpose:** Data model definitions for tokens, messages, language blocks, and parse tree nodes.
- **Important symbols/config:** `struct token`, `lan_cp`, `cp_xlat`, `lanmsg`, `msg`, `node`, `block`, `lan_blk`; `enum tok_enum`, `enum node_type`.
- **Dependencies:** Wine base types (`windef.h`, `winbase.h`).
- **Integration role:** Canonical in-memory schema shared across scanner/parser/translation/output phases.
- **Risks:** Manual memory ownership across linked structures is non-trivial; mismatched lifecycle assumptions can leak or dangle.
- **Study notes:** `lan_blk` is post-parse transposed representation optimized for resource emission by language.

## `sources/gaming/wine/tools/wmc/write.c`
- **Purpose:** Generates `.h`, `.rc`, `.bin`, and `.res` outputs from parsed/transposed message data.
- **Important symbols/config:** `write_h_file`, `write_rc_file`, `write_bin_files`, `write_res_file`; binary message-table serialization (`output_bin_data`); inline RC string emitter (`make_string`).
- **Dependencies:** parser results (`nodehead`, `lanblockhead`), token table lookup, shared output-buffer primitives (`put_*`, `align_output`, `flush_output_buffer`).
- **Integration role:** Final backend translating semantic model into Windows message-table resource formats and C header constants.
- **Risks:** 
  - Header comments use lossy Unicode-to-ASCII conversion (`dup_u2c`), potentially obscuring non-ASCII messages.
  - Internal assumptions (e.g., language alias filename exists) trigger internal error if violated.
  - Resource sizing/alignment logic is critical; regressions here corrupt outputs.
- **Study notes:** `.res` path embeds `lan_blk->version` (used by translation flow where translated blocks can get version markers).

## `sources/gaming/wine/tools/wmc/write.h`
- **Purpose:** Public writer/translation entry-point declarations.
- **Important symbols/config:** prototypes for `write_h_file`, `write_rc_file`, `write_bin_files`, `write_res_file`, `write_pot_file`, `add_translations`.
- **Dependencies:** none beyond standard include chain.
- **Integration role:** Boundary between orchestration (`wmc.c`) and output/translation implementation.
- **Risks:** Low; straightforward API surface.
- **Study notes:** Reflects that PO translation injection is part of write pipeline, not parser core.

