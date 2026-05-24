# Research: sources/gaming/wine/tools/wrc/Makefile.in

Source group: `group-020509-07197a7f9493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/wrc/CHANGES`
- **Purpose:** Historical change log for `wrc` (1998–2000), documenting feature additions, parser/preprocessor rewrites, endian handling, and many crash/overflow fixes.
- **Important signals:** Recurring themes are byte-order correctness (`-B`), parser/lexer edge cases (byacc/flex workarounds), resource-type expansion (MESSAGETABLE, TOOLBAR, animated icons/cursors, DLGINIT), and duplicate/language handling fixes.
- **Integration role:** Serves as behavior provenance for current code paths in `parser.l/.y`, `newstruc.c`, and `genres.c`.
- **Risks highlighted by history:** Fragile areas include macro expansion buffers, misaligned/byte-swapped reads, language propagation, and parser lookahead/state interactions.
- **Study notes:** Use this file to explain “why” for odd grammar/scanner hacks and conservative binary-writing logic.

## `sources/gaming/wine/tools/wrc/Makefile.in`
- **Purpose:** Build manifest for the `wrc` program.
- **Important symbols/config:** `PROGRAMS=wrc`, `UNIX_LIBS=$(GETTEXTPO_LIBS)`, `SOURCES` list (lexer/parser + writer + PO support), `wrc_EXTRADEFS` embeds install paths (`BINDIR`, `DATADIR`, `INCLUDEDIR`), `INSTALL_DEV=$(PROGRAMS)`.
- **Dependencies:** Optional gettext PO support is linked via `GETTEXTPO_LIBS`.
- **Integration role:** Defines compile unit composition and install-time path constants used by runtime code.
- **Risks:** Build/runtime feature mismatch if gettext-po headers/libs are absent; path macros can affect include/resource lookup behavior.

## `sources/gaming/wine/tools/wrc/genres.c`
- **Purpose:** Serializes parsed resource AST (`resource_t` tree) into binary `.res` output.
- **Important symbols/config:** Global output buffer (`output_buffer`, `_pos`, `_size`), low-level writers (`set_word`, `set_dword`, `set_res_size`), per-resource emitters (`dialog2res`, `menu2res`, `versioninfo2res`, etc.), `write_resfile()`.
- **Dependencies:** Heavy reliance on `wrc.h` types, `utils.h` output primitives (`put_*`, `align_output`, `flush_output_buffer`), Windows constants (`winuser.h`, `wingdi.h`), language/codepage conversion helpers.
- **Integration role:** Final backend stage after parsing/AST construction; encodes win16/win32 layout differences, headers, alignment, and per-type payloads.
- **Risks:** Manual binary layout and alignment logic is error-prone; many format-specific `FIXME` notes indicate compatibility ambiguity; mutating helpers like uppercase conversion can have side effects.
- **Study notes:** Trace `write_resfile()` switch dispatch with resource constructors in `parser.y/newstruc.c` to understand end-to-end type flow.

## `sources/gaming/wine/tools/wrc/newstruc.c`
- **Purpose:** Factory/helpers for constructing AST/resource structs and transforming raw binary assets (icons/cursors/bitmaps/message tables).
- **Important symbols/config:** `new_*` allocators, `new_resource()`, icon/cursor ID allocators per language, `split_icons/split_cursors`, `convert_bitmap`, `copy_raw_data`, stringtable/toolbar/style constructors.
- **Dependencies:** `wrc.h`/`newstruc.h` type model, parser diagnostics (`parser_error/warning`), bitmap headers, endian macros (`GET_WORD/GET_DWORD`).
- **Integration role:** Middle layer between grammar actions and serializer; normalizes embedded file data into per-resource structures consumed by `genres.c`.
- **Risks:** Extensive manual memory ownership transfers; linked-list building order is nontrivial; binary offset/size checks exist but remain a high-risk boundary.
- **Study notes:** Follow icon/cursor split path carefully (`new_*_group` frees source raw buffer after decomposition).

## `sources/gaming/wine/tools/wrc/newstruc.h`
- **Purpose:** Public constructor/helper API for AST/resource object creation.
- **Important symbols/config:** Declarations for all `new_*` builders and `copy_raw_data`; includes `wrctypes.h`.
- **Dependencies:** Shared by parser and transformation code (`parser.y`, `po.c`, `genres.c` indirectly).
- **Integration role:** Central contract for allocation defaults and object initialization.
- **Risks:** API correctness depends on callers honoring ownership semantics (many functions consume `memopt` pointers and free them).
- **Study notes:** Compare declarations with implementation to detect signature drift (e.g., toolbar parameter naming typo is cosmetic but worth noting).

## `sources/gaming/wine/tools/wrc/parser.h`
- **Purpose:** Interface boundary between generated lexer/parser and other modules.
- **Important symbols/config:** Extern parser state flags (`parser_debug`, `want_nl`, `want_id`), lexer globals (`parser_in`, `parser_text`, `yy_flex_debug`), entrypoints (`parser_parse`, `parser_lex`, `parser_lex_destroy`).
- **Dependencies:** Used by parser/lexer users and support files.
- **Integration role:** Minimal but critical coupling layer for scanner/parser state-driven behavior.
- **Risks:** Global mutable state (`want_nl/want_id`) makes control flow brittle across grammar/scanner interactions.
- **Study notes:** Keep in mind this API reflects generated symbol names via `%define api.prefix`.

## `sources/gaming/wine/tools/wrc/parser.l`
- **Purpose:** Main resource lexer (post-preprocessor), tokenizing RC syntax, strings/raw data, directives, keywords, and location tracking.
- **Important symbols/config:** Start states (`tkstr`, `tklstr`, `tkrcd`, `pp_line`, etc.), keyword table + binary search, `current_codepage` and `#pragma code_page` handling, UTF-8/codepage warnings, `YY_USER_ACTION` location updates.
- **Dependencies:** `parser.tab.h` token contract, `newstruc.h` string/raw constructors, conversion utilities (`convert_string_unicode`, `check_valid_utf8`), global flags (`win32`, `extensions`, `pedantic`).
- **Integration role:** Produces semantic token values consumed by `parser.y`; also handles gcc-style line directives and partial preprocessing artifacts.
- **Risks:** Large stateful lexer with many edge-case escapes/continuations; codepage/path/comment handling can desync diagnostics or token intent.
- **Study notes:** Understand `want_id`/`wanted_id` logic and special keyword exceptions (`alwayskw`) for context-sensitive identifiers.

## `sources/gaming/wine/tools/wrc/parser.y`
- **Purpose:** Resource grammar and semantic actions building the full `resource_t` tree.
- **Important symbols/config:** Grammar for all major resource types; expression evaluator; duplicate checks; stringtable packing (`build_stt_resources`); fontdir post-pass; numeric type remap (`rsrcid_to_token`); style/control defaulting logic.
- **Dependencies:** `newstruc` constructors, scanner tokens/values, utility conversion/loading (`wpp_find_include`, raw data mergers), Windows style/type constants.
- **Integration role:** Core orchestrator from tokens to typed resource graph; attaches language/version/characteristics and per-resource metadata.
- **Risks:** Complex legacy grammar with documented byacc conflicts/workarounds, heavy global state (`currentlanguage`, `resource_top`, `want_*`), and manual linked-list manipulation.
- **Study notes:** Start from top rule `resource_file` and then follow helper passes (`build_stt_resources`, `build_fontdirs`) before serialization.

## `sources/gaming/wine/tools/wrc/po.c`
- **Purpose:** Translation extraction/application for resources via PO/POT/MO workflows.
- **Important symbols/config:** `HAVE_LIBGETTEXTPO` feature gate; resource duplication/translation functions (`dup_resource`, `translate_*`), language helpers (`is_english`, RTL/font adjustments), PO emission (`write_pot_file`, `write_po_files`), MO binary loader with endianness handling.
- **Dependencies:** `gettext-po.h` (optional), resource model (`wrc.h`), list utilities (`wine/list.h`), string/codepage conversion helpers.
- **Integration role:** Extends resource pipeline for localization by generating PO artifacts and injecting translated resource variants into `resource_top`.
- **Risks:** Many shallow-copy patterns that require careful ownership assumptions; translation matching depends on English baseline and structural parity; partial support (`res_msg` marked FIXME).
- **Study notes:** Separate two flows mentally: extraction (`write_pot/po`) vs runtime-style resource duplication (`add_translations` + `.mo` lookup).

## `sources/gaming/wine/tools/wrc/ppl.l`
- **Purpose:** Preprocessor lexer for RC input (`#include`, `#define`, conditionals, macro expansion, include suppression logic).
- **Important symbols/config:** Many exclusive states (`pp_*`), macro/buffer stacks (`MAXBUFFERSTACK`, `MAXMACEXPSTACK`), include-state tracking (`pp_incl_state`), numeric literal typing (`make_number`), special macros (`__FILE__`, `__LINE__`).
- **Dependencies:** `wpp_private.h` preprocessor symbol table/include APIs, generated `ppy.tab.h`, flex scanner stack APIs.
- **Integration role:** Front-end preprocessing stage that emits normalized text/tokens consumed by resource lexer/parser.
- **Risks:** High-complexity state machine with nested include/macro expansion and manual buffering; stack limits and continuation handling are potential failure points.
- **Study notes:** For debugging preprocessing bugs, inspect push/pop buffer transitions and macro argument prescan/expansion paths first.

