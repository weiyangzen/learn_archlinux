# Research: sources/input/libxkbcommon/src/compose/constants.h

Source group: `group-022741-50bc059bb0b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/input/libxkbcommon/src/compose/constants.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/constants.h)
- **Purpose:** Central limits for compose parsing/output.
- **Important symbols/configuration:** `COMPOSE_MAX_LHS_LEN` (max sequence length), `COMPOSE_MAX_INCLUDE_DEPTH` (include recursion cap), `XKB_COMPOSE_MAX_STRING_SIZE` (max composed UTF-8 output buffer contract).
- **Dependencies:** Consumed by parser, iterator allocation, and state/string APIs.
- **Integration role:** Defines hard bounds that shape parser acceptance and runtime buffer sizing.
- **Risks:** Tightening values can reject valid files or truncate behavior; increasing values affects memory/perf assumptions.
- **Study notes:** Track all call sites before changing limits; these are behavior-defining constants, not cosmetic.

## [sources/input/libxkbcommon/src/compose/dump.c](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/dump.c)
- **Purpose:** Serialize compose table entries back to Compose-like text.
- **Important symbols/configuration:** `print_compose_table_entry()`, `xkb_compose_table_dump()`, use of `XKB_KEYSYM_NAME_MAX_SIZE`, `XKB_KEY_NoSymbol`.
- **Dependencies:** Iterator API from table layer, keysym naming (`xkb_keysym_get_name`), escaping helper (`escape_utf8_string_literal`).
- **Integration role:** Debugging/export path for compiled compose tables.
- **Risks:** Escaping alloc failure aborts dump; output depends on iterator correctness and escaping semantics.
- **Study notes:** Good reference for canonical textual formatting of an internal entry.

## [sources/input/libxkbcommon/src/compose/dump.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/dump.h)
- **Purpose:** Public-internal declarations for compose dump helpers.
- **Important symbols/configuration:** Function prototypes for entry/table dump.
- **Dependencies:** `table.h` types; `FILE*` use implies stdio-bound output.
- **Integration role:** Bridges compose core and any tooling/tests needing textual dump.
- **Risks:** API is minimal; misuse mostly around passing invalid table/entry pointers.
- **Study notes:** Thin header; behavior is entirely in `dump.c`.

## [sources/input/libxkbcommon/src/compose/escape.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/escape.h)
- **Purpose:** Inline UTF-8 string literal escaper for Compose output compatibility.
- **Important symbols/configuration:** `escape_utf8_string_literal()`, hex escaping policy, special handling after `\x..` to avoid ambiguity.
- **Dependencies:** `snprintf_safe`, libc allocation/string ops, character classification.
- **Integration role:** Ensures dumped strings can be reparsed as valid Compose string literals.
- **Risks:** Assumes input is valid UTF-8; multi-byte branch copies by lead-byte class without validating continuation bytes.
- **Study notes:** Conservative escaping is intentional; output is validity-focused, not prettiness-focused.

## [sources/input/libxkbcommon/src/compose/parser.c](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/parser.c)
- **Purpose:** Full Compose grammar lexer/parser, include resolution, and insertion into ternary search tree.
- **Important symbols/configuration:** token enum, `lex()`, `lex_include_string()`, `struct production`, `add_production()`, `parse()`, `parse_file()`, `parse_string_literal()`, `ALL_MODS_MASK`, `MAX_ERRORS`.
- **Dependencies:** scanner utilities, UTF-8 validation, keysym resolution/deprecation checks, file mapping, path expansion (`%H/%L/%S`), darray-backed table storage.
- **Integration role:** Core compile step from Compose text into `xkb_compose_table` trie + UTF-8 blob.
- **Risks:** Known potential O(n²) parse-time from insertion order (commented TODO), include-depth loop protection only by fixed cap, overwrite path may waste UTF-8 storage, permissive error recovery can skip many invalid lines.
- **Study notes:** Modifier semantics are encoded in `production.mods/modmask` but matching usage should be verified in lookup/execution code; parser is resilient-by-warning rather than fail-fast.

## [sources/input/libxkbcommon/src/compose/parser.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/parser.h)
- **Purpose:** Parser interface for compose table construction.
- **Important symbols/configuration:** `parse_string_literal()` (export-private test/helper), `parse_string()`, `parse_file()`.
- **Dependencies:** compose table/context headers and stdio.
- **Integration role:** Entry points used by table constructors.
- **Risks:** Caller must provide valid table lifecycle and file/buffer ownership expectations.
- **Study notes:** API surface is intentionally small; most policy is hidden in `parser.c`.

## [sources/input/libxkbcommon/src/compose/paths.c](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/paths.c)
- **Purpose:** Resolve Compose-related filesystem paths and locale mappings.
- **Important symbols/configuration:** `get_xlocaledir_path()`, `resolve_name()`, `resolve_locale()`, `get_*xcompose*_path()`, `get_locale_compose_file_path()`, C-locale fallback to `en_US.UTF-8`.
- **Dependencies:** environment via context, file mapping/parsing helpers, locale APIs (`newlocale`/`freelocale` when available), path helpers.
- **Integration role:** Supplies parser/table layer with concrete Compose file candidates and locale indirection handling.
- **Risks:** fixed `path[512]` can reject very long roots, behavior differs with `HAVE_NEWLOCALE`, fallback can hide missing locale-specific Compose registrations.
- **Study notes:** `resolve_name` parses `LEFT[: ]RIGHT` style registries and is reused for alias and compose registry lookup.

## [sources/input/libxkbcommon/src/compose/paths.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/paths.h)
- **Purpose:** Declarations for locale/path resolution helpers.
- **Important symbols/configuration:** locale resolver plus env-based Compose path getters.
- **Dependencies:** `xkb_context`.
- **Integration role:** Shared contract used by compose table construction and include expansion.
- **Risks:** Returned strings have mixed ownership patterns (`const char*` vs heap `char*`), so call-site discipline matters.
- **Study notes:** Ownership conventions should be reviewed before refactors to avoid leaks/double-frees.

## [sources/input/libxkbcommon/src/compose/state.c](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/state.c)
- **Purpose:** Runtime compose state machine over a compiled compose table.
- **Important symbols/configuration:** `struct xkb_compose_state` (`prev_context`/`context`), `xkb_compose_state_feed/reset/get_status/get_utf8/get_one_sym`, flag validation.
- **Dependencies:** table trie layout (`compose_node`), keysym utilities (modifier test, keysym->UTF-8), context logging/refcounting.
- **Integration role:** Consumes keysyms incrementally and reports compose progression/cancellation/completion outputs.
- **Risks:** Modifier detection is approximate without keymap (explicit comment), status logic depends on correct maintenance of `prev_context`, no explicit synchronization for concurrent use.
- **Study notes:** `get_utf8()` gracefully synthesizes UTF-8 from keysym when leaf has no explicit string.

## [sources/input/libxkbcommon/src/compose/table.c](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/table.c)
- **Purpose:** Compose table lifecycle, constructors, lookup entry accessors, and table iteration implementation.
- **Important symbols/configuration:** `xkb_compose_table_new*` constructors, locale-based file search order (`XCOMPOSEFILE` -> `XDG_CONFIG_HOME` -> `~/.XCompose` -> locale file), iterator structs/DFS-like traversal.
- **Dependencies:** parser APIs, path resolver APIs, darray storage, context logging, constants (`COMPOSE_MAX_LHS_LEN`, `MAX_COMPOSE_NODES_LOG2` checks).
- **Integration role:** Central orchestrator from configuration/environment to parsed immutable runtime table and iteration APIs.
- **Risks:** Constructor failure paths must maintain strict ownership; iterator uses fixed sequence buffer sized by max LHS (safe only if parser invariants hold); bitfield size tied to `MAX_COMPOSE_NODES_LOG2`.
- **Study notes:** Node index `0` is dummy/sentinel; real root starts at `1` when non-empty.

## [sources/input/libxkbcommon/src/compose/table.h](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/src/compose/table.h)
- **Purpose:** Core data model for compose table/trie nodes and emitted entries.
- **Important symbols/configuration:** `MAX_COMPOSE_NODES_LOG2`, `MAX_COMPOSE_NODES`, `struct compose_node` union/bitfields, `struct xkb_compose_table`, `struct xkb_compose_table_entry`.
- **Dependencies:** xkb compose/key symbol types, darray utilities, context type.
- **Integration role:** Shared structural contract across parser (build), state (consume), dump/iterator (enumerate).
- **Risks:** Bitfield packing/layout assumptions can be compiler-sensitive; `utf8` offset field limited to 31 bits; structural invariants (leaf vs internal) are critical and easy to violate in low-level edits.
- **Study notes:** Header comments provide the intended trie invariants and are effectively part of the spec for parser/state/iterator correctness.

