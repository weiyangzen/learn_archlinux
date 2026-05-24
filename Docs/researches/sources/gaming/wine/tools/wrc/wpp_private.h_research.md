# Research: sources/gaming/wine/tools/wrc/wpp_private.h

Source group: `group-020510-d2128127de7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/wrc/ppy.y`
- **Purpose:** Yacc grammar for WRC’s built-in preprocessor parser (`#include`, `#if*`, `#define`/macros, `#line`, diagnostics).
- **Important symbols/configuration:**  
  `UNARY_OP`/`BIN_OP*` macros for typed constant-expression evaluation; `cval_t` numeric typing (`cv_sint/cv_uint/...`); grammar nonterminals `preprocessor`, `pp_expr`, `mtext*`; macro parse state globals `macro_args`, `nmacro_args`, `macro_variadic`.
- **Dependencies:** `wpp_private.h` APIs (`pp_add_define`, `pp_add_macro`, `pp_next_if_state`, `pplookup`, include/if-state globals), `utils.h`, `tools.h`.
- **Integration role:** Core semantic bridge from lexer tokens to preprocessor state mutations and macro representation (`mtext_t` chains) consumed by expansion logic elsewhere.
- **Risks:** Manual integer promotion/casts may diverge from exact C preprocessor corner cases; FIXME in token-concat whitespace trimming indicates known incompleteness; division and shifts rely on host C behavior for edge cases.
- **Study notes:** Track `pp_expr -> promote_equal_size -> BIN_OP` flow for conditional correctness; review `tIFNDEF` include-guard state machine interactions with `pp_incl_state`.

### `sources/gaming/wine/tools/wrc/utils.c`
- **Purpose:** Shared utility layer for diagnostics, case-insensitive comparisons, locale/codepage mapping, and string encoding conversion.
- **Important symbols/configuration:**  
  `parser_error/warning`, `error/warning/chat`; `compare_striA/W/AW`, `compare_name_id`; `_WIN32` vs non-Windows codepage backends (`is_valid_codepage`, `get_language_codepage`, `get_language_from_name`); UTF-8 codecs (`utf8_to_unicode`, `unicode_to_utf8`); `check_utf8` global-driven heuristic in `check_valid_utf8`.
- **Dependencies:** Globals from parser/wrc (`input_name`, `line_number`, `char_number`, `parser_text`, `debuglevel`, `check_utf8`, `nlsdirs`), NLS structs from `winternl.h`, memory/helpers from `tools.h`.
- **Integration role:** Normalizes text and locale behavior for parser/resource generation; central failure path (`parser_error`) affects compilation abort semantics.
- **Risks:** Returns heap pointers via APIs like `get_nameid_str` (caller-lifetime discipline required); non-Windows NLS loading assumes table formats and caches in static arrays; UTF-8 validity heuristic can disable itself globally after one non-UTF8 hit.
- **Study notes:** Validate ownership expectations around `convert_string_*` and `get_nameid_str`; inspect callers for frees/leaks and codepage error handling consistency.

### `sources/gaming/wine/tools/wrc/utils.h`
- **Purpose:** Public prototypes for utility/diagnostic/string-conversion services.
- **Important symbols/configuration:** `__attribute__((format))` on variadic diagnostics; conversion/comparison APIs; language/codepage query entry points.
- **Dependencies:** `wrctypes.h` type surface (`string_t`, `name_id_t`, `language_t`, `WCHAR`).
- **Integration role:** Contract used across parser, compiler front-end, and writers.
- **Risks:** API ownership/lifetime is not encoded in signatures (notably returned `char*`/`const char*` from conversion/name formatting helpers).
- **Study notes:** Pair with `utils.c` to document memory ownership conventions explicitly.

### `sources/gaming/wine/tools/wrc/wpp.c`
- **Purpose:** Main implementation of WRC preprocessor runtime: define table, include path lookup, `#if` stack, command-line define handling, parse entrypoint.
- **Important symbols/configuration:**  
  `pp_status`; hash table `pp_defines[HASHKEY]`; if-stack (`MAXIFSTACK`, `pp_push_if/pop_if`); include search in `wpp_lookup`; define/macro insertion (`pp_add_define`, `pp_add_macro`); built-ins (`__DATE__`, `__TIME__`, `__FILE__`, `__LINE__`); `wpp_parse`.
- **Dependencies:** `wpp_private.h` types/prototypes, Wine list/strarray/tool helpers, lexer/parser symbols (`ppy_parse`, `ppy_out`, `ppy_text`).
- **Integration role:** Orchestrates preprocessing stage before RC parser; exposes CLI-facing functions used by `wrc.c`.
- **Risks:** Simple additive hash may degrade on adversarial define sets; global mutable state limits reentrancy/thread-safety; include open/read path uses filesystem probes with potential platform/path edge cases.
- **Study notes:** Understand lifecycle: `pp_init_define_state -> add_cmdline_defines/special -> ppy_parse -> cleanup`; inspect define redefinition behavior and pedantic warnings for compatibility.

### `sources/gaming/wine/tools/wrc/wpp_private.h`
- **Purpose:** Internal preprocessor interface/types shared between lexer, parser, and runtime.
- **Important symbols/configuration:**  
  `pp_entry_t`, `mtext_t`, `def_type_t`, `def_exp_t`; include-guard tracker `include_state_t`; conditional states `pp_if_state_t`; constant-value typing (`ctype_t`, `cval_t`, size/sign flags).
- **Dependencies:** `wine/list.h`, stdio/string; external globals (`pp_status`, `pp_incl_state`, `pedantic`, lexer/parser handles).
- **Integration role:** Central ABI for preprocessor submodules (`ppl.l`, `ppy.y`, `wpp.c`).
- **Risks:** Heavy reliance on globals/shared mutable structs; tight coupling means small enum/layout changes can break parser/lexer assumptions.
- **Study notes:** This header is the map for preprocessor architecture; use it first when tracing token-to-expansion behavior.

### `sources/gaming/wine/tools/wrc/wrc.c`
- **Purpose:** CLI front-end and execution driver for resource compilation pipeline (preprocess, parse, emit `.res`/`.po`/`.pot`).
- **Important symbols/configuration:**  
  Global mode flags (`win32`, `extensions`, `pedantic`, `preprocess_only`, `no_preprocess`, `utf8_input`, `check_utf8`); option parsing tables; default include/NLS paths; `set_version_defines`; `load_file`; `main` orchestration and cleanup.
- **Dependencies:** `tools.h` helpers (options/tempfiles/paths/signals), parser (`parser_parse`, lexer destroy), preprocessor API (`wpp_*`), output writers (`write_resfile`, translation writers).
- **Integration role:** Entry point that wires configuration into preprocessor/parser subsystems and output backends.
- **Risks:** Many global flags create implicit coupling; behavior differs across modes (`-E`, `--preprocessor=cat`, PO modes) and can be hard to reason about; temp-file and output cleanup depend on orderly exit paths.
- **Study notes:** Build a mode matrix (normal/`-E`/PO/no-preprocess) to verify control flow and side effects (`output_name`, temp files, translation injection).

### `sources/gaming/wine/tools/wrc/wrc.doc`
- **Purpose:** Developer-facing grammar sketch for Win32 RC syntax and control/resource forms.
- **Important symbols/configuration:** Enumerates top-level resource statements, dialog controls, VERSIONINFO structure, and custom/raw resource forms.
- **Dependencies:** Documentation only; reflects parser expectations conceptually.
- **Integration role:** Historical/spec reference likely used while maintaining parser grammar.
- **Risks:** Informal and may drift from implemented parser behavior; includes explicit FIXME about unsupported `PUSHBOX`.
- **Study notes:** Treat as guidance, not authoritative truth; validate against actual parser grammar for discrepancies.

### `sources/gaming/wine/tools/wrc/wrc.h`
- **Purpose:** Core shared declarations for wrc runtime globals, debug flags, and output entry points.
- **Important symbols/configuration:** `DEBUGLEVEL_*` bitmask, extern globals (`debuglevel`, `win32`, `pedantic`, `resource_top`, etc.), inline location helpers `set_location`/`print_location`.
- **Dependencies:** `wrctypes.h` and stdio usage in inline printer.
- **Integration role:** Global state contract across parser/util/output modules.
- **Risks:** Global mutable state encourages hidden dependencies and order-sensitive behavior.
- **Study notes:** Useful checklist for which globals influence parser/util behavior during debugging.

### `sources/gaming/wine/tools/wrc/wrc.man.in`
- **Purpose:** User manual source for `wrc` CLI behavior, preprocessor features, language support, and known bugs.
- **Important symbols/configuration:** Documents options (`-D/-U/-I/-E/-O/...`), predefined macros, mode semantics, and limitations.
- **Dependencies:** Packaged into manpage via build-time substitution (`@PACKAGE_STRING@`).
- **Integration role:** External contract for users; should track `wrc.c` option handling and real feature support.
- **Risks:** Potential drift from implementation (e.g., options marked compatible/ignored, mode details); bug list indicates known gaps (varargs macro expansion, diagnostics precision).
- **Study notes:** Compare with `usage` text in `wrc.c` and actual behavior for doc/implementation mismatches.

### `sources/gaming/wine/tools/wrc/wrctypes.h`
- **Purpose:** Master type system for resource compiler AST/data model and binary resource metadata.
- **Important symbols/configuration:**  
  Resource ID constants (`WRC_RT_*`), enums (`res_e`, string/name kinds), core structs (`string_t`, `name_id_t`, `resource_t`, dialog/menu/icon/cursor/versioninfo/etc.), location tracking, style/memory flags.
- **Dependencies:** Windows headers (`windef.h`, `winbase.h`, `winnls.h`, `winver.h`).
- **Integration role:** Shared schema between parser construction and output generation; defines layout assumptions and semantic categories.
- **Risks:** Large, tightly-coupled union-heavy model can hide ownership/lifetime complexity; `res_e` ordering must align with RT constants (explicitly required).
- **Study notes:** Start here for any parser/output investigation; map `resource_t.type` to corresponding union field and writer logic to avoid type mismatches.

