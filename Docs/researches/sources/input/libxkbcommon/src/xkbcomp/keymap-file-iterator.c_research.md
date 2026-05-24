# Research: sources/input/libxkbcommon/src/xkbcomp/keymap-file-iterator.c

Source group: `group-022745-5509ca196f1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/src/xkbcomp/keymap-file-iterator.c`

- **Purpose**: Implements section-level parsing/iteration for XKB files, include discovery, and file resolution across XKB search paths.
- **Important symbols/config**:
  - `xkb_file_type_name`, `xkb_merge_mode_name`, `xkb_map_flags_string_iter`: enum-to-string helpers used in logging/introspection.
  - `xkb_resolve_file`: resolves path+map with exact vs weak/default-map matching, supports absolute paths and XKB include paths.
  - `xkb_file_section_*`: lifecycle and metadata/include extraction into compact string-backed buffers (`darray_char buffer` with index references).
  - `xkb_file_iterator_*`: streaming parser over sections/components, including keymap decomposition into component sections.
  - Flags: `XKB_FILE_ITERATOR_FAIL_ON_INCLUDE_ERROR`, `XKB_FILE_ITERATOR_NO_INCLUDES`.
- **Dependencies**: parser/scanner (`XkbParseFile`, `XkbParseStringInit/Next`), include loader (`ProcessIncludeFile`, `FindFileInXkbPath`), AST types (`XkbFile`, `IncludeStmt`), dynamic arrays, logging/error codes.
- **Integration role**: Bridge between raw parse AST and higher-level tooling that needs section metadata/includes without full compilation.
- **Risks**:
  - Complex ownership flow (`file`, `candidate`, `pending_xkb_file`, `pending_section`) is leak/double-close sensitive.
  - Buffer-index string store assumes indices remain valid across resets; reset logic must preserve sentinel correctly.
  - Iterator filtering behavior differs for standalone file vs component-inside-keymap; easy to misread.
- **Study notes**:
  - Follow `xkb_file_iterator_next` control flow first (`pending_xkb_file`/`pending_section` state machine).
  - Then trace include flattening in `xkb_file_section_append_includes` to understand grouped include semantics.

## `sources/input/libxkbcommon/src/xkbcomp/keymap-file-iterator.h`

- **Purpose**: Public-private interface for file-section parsing and iteration APIs.
- **Important symbols/config**:
  - Data structs: `xkb_file_include`, `xkb_file_include_group`, `xkb_file_section`, `xkb_file_iterator`.
  - String indirection model: fields store `darray_size_t` offsets into `section->buffer`, accessed via `xkb_file_section_get_string`.
  - Parse/iteration entry points: `xkb_file_section_parse`, `xkb_file_iterator_new_from_buffer`, `xkb_file_iterator_next`.
- **Dependencies**: `xkbcommon` enums, scanner utils, AST definitions, `darray`.
- **Integration role**: Defines stable contract consumed by compilation/import pipelines that need include-aware section traversal.
- **Risks**:
  - Bitfields in `xkb_file_include` may be ABI/compiler-layout sensitive if assumptions leak.
  - Callers must honor init/free discipline for `xkb_file_section`.
- **Study notes**:
  - Understand buffer-offset API first; many later functions rely on this compact representation.

## `sources/input/libxkbcommon/src/xkbcomp/keymap.c`

- **Purpose**: Core keymap compilation finalization. It compiles component files, resolves deferred expressions, binds interprets/actions, and computes derived modifier/type/LED state.
- **Important symbols/config**:
  - `CompileKeymap`: orchestrates per-section compile (`CompileKeycodes/Types/Compat/Symbols`) and post-pass derivations.
  - `UpdateDerivedKeymapFields`: major normalization pass:
    - key alias packing/reuse of key-name LUT memory,
    - interpret application (`FindInterpForKey`, `ApplyInterpsToKey`),
    - virtual->real mod mapping and canonical masks,
    - pending computation resolution for group/action/LED fields,
    - type entry effective mask computation and deactivation of unbound-vmod entries.
  - `CheckMultipleActionsCategories`: policy guard against multiple conflicting actions in one level.
  - Format/strictness controls via `keymap->format` and compile flags (`PARSER_V1_*`, `PARSER_V2_*`).
- **Dependencies**: AST-compiled component outputs, expr resolvers (`ExprResolveGroup*`), action/type/mod helpers, logging, darray utilities.
- **Integration role**: Final gate from parsed/partially compiled AST to coherent runtime `xkb_keymap`.
- **Risks**:
  - High complexity and many cross-field invariants; regressions can be semantic, not just crashes.
  - Memory layout optimization for aliases is subtle (alignment/overwrite/realloc branches).
  - Pending computation resolution order matters; wrong order can silently corrupt behavior.
- **Study notes**:
  - Read in this order: `CompileKeymap` -> `UpdateDerivedKeymapFields` -> helper routines.
  - Track when fields are explicit vs inferred (`EXPLICIT_*`, `pending_*`) to understand precedence.

## `sources/input/libxkbcommon/src/xkbcomp/keywords.c`

- **Purpose**: Generated perfect-hash keyword lexer helper mapping keyword strings to parser tokens.
- **Important symbols/config**:
  - `keyword_gperf_lookup`: case-insensitive lookup with fixed hash (`keyword_gperf_hash`) and static tables.
  - `keyword_to_token`: thin wrapper returning token or `-1`.
  - Contains aliases mapping multiple spellings to same token (e.g., compat variants, `mod_map`/`modmap`).
- **Dependencies**: generated from `keywords.gperf`, token defs from parser headers.
- **Integration role**: Scanner fast-path for reserved words before generic identifier handling.
- **Risks**:
  - Generated file drift if edited manually; should regenerate from `.gperf`.
  - Character-set guard (`ISO-646` assumptions) is compile-time hard fail on incompatible environments.
- **Study notes**:
  - Treat as generated artifact; semantic source of truth is `keywords.gperf`.

## `sources/input/libxkbcommon/src/xkbcomp/keywords.gperf`

- **Purpose**: Declarative source for keyword/token mapping used to generate `keywords.c`.
- **Important symbols/config**:
  - gperf directives: `%ignore-case`, `%compare-lengths`, `%readonly-tables`, custom hash/lookup function names.
  - Keyword table defines language vocabulary and synonyms mapped to parser tokens.
- **Dependencies**: parser token enums (`parser-priv.h`/`parser.h`) and build tooling (gperf).
- **Integration role**: Maintains lexing keyword semantics in a compact, auditable form.
- **Risks**:
  - Token rename/re-number mismatches if parser changes but gperf input not updated.
  - Synonym changes can alter backward compatibility of accepted syntax.
- **Study notes**:
  - Modify this file, not `keywords.c`, then regenerate via build tooling.

## `sources/input/libxkbcommon/src/xkbcomp/meson.build`

- **Purpose**: Build-system logic for parser regeneration (manual and optional auto-generated modes).
- **Important symbols/config**:
  - `yacc_wrapper` selection (`.bat` on Windows).
  - `parser_target_configs` supports:
    - manual update target writing into source tree (`update-parser`),
    - optional auto-generation into build dir (`auto-generate-parser`) when `enable_parser_auto_generation`.
  - Uses relative project-root paths to keep `#line` references stable.
- **Dependencies**: Meson `fs` module, `yacc`, custom `scripts/yacc-wrapper*`.
- **Integration role**: Keeps generated parser artifacts reproducible and cross-platform.
- **Risks**:
  - Divergence between checked-in generated files and source grammar if regeneration paths are inconsistently used.
  - Platform-specific wrapper behavior can impact reproducibility.
- **Study notes**:
  - Verify whether project policy expects committed generated parser outputs or build-time generation.

## `sources/input/libxkbcommon/src/xkbcomp/parser-priv.h`

- **Purpose**: Internal parser/scanner bridge declarations.
- **Important symbols/config**:
  - `_xkbcommon_lex`, `parse`, `parse_next`, `keyword_to_token`.
  - Forward declarations for `parser_param` and `scanner`.
- **Dependencies**: generated parser interface (`parser.h`), scanner utilities.
- **Integration role**: Narrow interface consumed by parser callers without exposing parser implementation internals.
- **Risks**:
  - Tight coupling to generated parser signatures; regeneration can break ABI at compile time.
- **Study notes**:
  - `parse` vs `parse_next` semantics are central for one-shot map selection vs iterative section scanning.

## `sources/input/libxkbcommon/src/xkbcomp/parser.c`

- **Purpose**: Generated Bison parser implementation plus custom tail functions `parse` and `parse_next`.
- **Important symbols/config**:
  - Parser prologue defines `parser_param`, error/warn logging macros, keysym resolution helpers.
  - Generated grammar machinery (tokens, states, reductions, destructors) implements XKB language parsing.
  - Manual tail:
    - `parse`: map-selection logic (specific map, default map, fallback first map).
    - `parse_next`: incremental extraction of next section/map.
- **Dependencies**: generated `parser.h`, AST builders (`XkbFileCreate`, `ExprCreate*`, etc.), scanner, keyword/token system.
- **Integration role**: Converts token stream to AST `XkbFile` trees; primary frontend of xkbcomp syntax.
- **Risks**:
  - Generated file is large and fragile for manual edits; must change `parser.y` instead.
  - Error recovery/destructor paths are complex; ownership mistakes can cause leaks/use-after-free.
  - Behavior-sensitive defaults (e.g., map default selection) can affect include resolution semantics.
- **Study notes**:
  - For semantics, inspect reduction actions and end-of-file `parse`/`parse_next` logic, not table data.
  - If debugging parse issues, enable parser/scanner verbosity rather than hand-auditing parse tables.

## `sources/input/libxkbcommon/src/xkbcomp/parser.h`

- **Purpose**: Generated parser public header (token enums, `YYSTYPE`, parser entry declaration).
- **Important symbols/config**:
  - Token IDs (`XKB_KEYMAP`, `INCLUDE`, punctuation, literals, flags, etc.).
  - `union YYSTYPE` carries AST/value payloads used by grammar actions.
  - Parser entry `int _xkbcommon_parse(struct parser_param *param);`
- **Dependencies**: scanner utils, AST definitions, generated from `parser.y`.
- **Integration role**: Compile-time contract linking scanner/parser/action code.
- **Risks**:
  - Any mismatch with scanner token emission or grammar expectations breaks parsing.
  - Manual edits are non-persistent and unsafe; regenerated from grammar.
- **Study notes**:
  - Use this file to confirm token numbers/types during scanner-parser integration debugging.

