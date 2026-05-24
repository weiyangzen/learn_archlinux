# Research: sources/gaming/wine/programs/reg/Makefile.in

Source group: `group-020396-328684c10106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/reg/Makefile.in`
- Purpose: Build definition for Wine’s `reg.exe` command-line registry tool.
- Key config: `MODULE=reg.exe`, `EXTRADLLFLAGS=-mconsole -municode` (Unicode console app), source list maps 1 file per subcommand plus shared core/resource files.
- Dependencies: `IMPORTS=advapi32` (registry APIs), `DELAYIMPORTS=user32` (loaded lazily if needed by UI-related calls).
- Integration role: Ties all command handlers (`add/copy/delete/export/import/query`) into one executable.
- Risks: Build-time dependency drift if new command file is added but not listed; delayed import can hide missing runtime symbols until execution.
- Study notes: This file is the module boundary; use it to understand which `.c` units are part of `reg.exe`.

## `sources/gaming/wine/programs/reg/add.c`
- Purpose: Implements `REG ADD` argument parsing, type parsing, data conversion, and `RegSetValueExW` write path.
- Important symbols: `wchar_get_type()`, `get_regdata()`, `run_add()`, `reg_add()`.
- Data handling: Supports `REG_SZ`, `REG_EXPAND_SZ`, `REG_DWORD`, `REG_DWORD_BIG_ENDIAN`, `REG_QWORD`, `REG_BINARY`, `REG_MULTI_SZ`; default type is `REG_SZ`.
- Dependencies: Shared helpers from `reg.h` (`parse_registry_key`, `ask_confirm`, `output_message`) and Advapi32 registry functions.
- Integration role: Subcommand handler called by `wmain()` in `reg.c`.
- Risks: Many allocations are unchecked; `errno`-based range checks depend on prior CRT state; odd-length binary input handling is permissive and subtle; `value_empty` is parsed but functionally only used for syntax checks.
- Study notes: Good reference for how CLI `/reg:32` and `/reg:64` flags are enforced and normalized.

## `sources/gaming/wine/programs/reg/copy.c`
- Purpose: Implements `REG COPY`, optionally recursive, with interactive overwrite behavior.
- Important symbols: `struct key`, `enum operation`, `ask_overwrite_value()`, `run_copy()`, `reg_copy()`.
- Behavior: Opens source key read-only, creates/opens destination key, copies values, optionally descends subkeys with `/s`.
- Dependencies: Registry APIs (`RegOpenKeyExW`, `RegCreateKeyExW`, `RegEnumValueW`, `RegEnumKeyExW`, `RegSetValueExW`) + shared output/parsing helpers.
- Integration role: `reg_copy()` is dispatched from `reg.c`.
- Risks: Recursive copy can be expensive on large trees; allocation failure paths rely on `ERROR_NOT_ENOUGH_MEMORY`; interactive console reads loop forever on unexpected input.
- Study notes: Shows Wine’s attempt to mirror Windows `REG COPY` prompt semantics (`Yes/No/All`).

## `sources/gaming/wine/programs/reg/delete.c`
- Purpose: Implements `REG DELETE` for key deletion, single value deletion, or delete-all-values mode.
- Important symbols: `run_delete()`, `reg_delete()`, static `op_delete_key` (affects error wording).
- Behavior: Confirms unless `/f`; key deletion uses `RegDeleteTreeW` then `RegDeleteKeyW("")`; value-all mode repeatedly deletes enumerated index `0`.
- Dependencies: Advapi32 deletion/query APIs and shared messaging/parsing helpers.
- Integration role: Called by dispatcher in `reg.c`.
- Risks: Global `op_delete_key` is mutable process state; realloc return values are not checked before reuse; value-all deletes until enum stops, so partial failure handling is coarse.
- Study notes: Option conflict checks are strict (`/v`, `/ve`, `/va` mutually exclusive).

## `sources/gaming/wine/programs/reg/export.c`
- Purpose: Implements `REG EXPORT` and emits `.reg` content (Unicode with BOM) recursively.
- Important symbols: `escape_string()`, `export_data()`, `export_registry_data()`, `export_file_header()`, `reg_export()`.
- Formatting: Writes `Windows Registry Editor Version 5.00`; string escaping for CR/LF, backslash, quotes; non-`REG_SZ` types mostly emitted as `hex(...)` or `dword:`.
- Dependencies: File APIs (`CreateFileW`, `WriteFile`), registry enumeration APIs, shared prompt/output helpers.
- Integration role: Exports from a root key into a portable registry script format.
- Risks: `WriteFile` success/byte-count largely unchecked; recursion depth depends on registry tree; buffer growth via `realloc` without null-check in some places.
- Study notes: `MAX_HEX_CHARS` line-wrap logic mirrors `.reg` multi-line hex continuation conventions.

## `sources/gaming/wine/programs/reg/import.c`
- Purpose: Implements `REG IMPORT` via a state-machine parser for REGEDIT 3.1/4/5 formats (ASCII or UTF-16LE BOM).
- Important symbols: `struct parser`, `enum parser_state`, `parser_funcs[]`, `parse_data_type()`, `convert_hex_*()`, `reg_import()`.
- Parsing model: Line-oriented lexer + explicit states for key headers, value names, delete ops, string/dword/hex payloads, multiline hex continuation.
- Dependencies: CRT file I/O (`_wfopen`, `fread`), conversion (`MultiByteToWideChar`), registry create/set/delete APIs, Wine debug channel.
- Integration role: Ingests `.reg` files and applies operations live to registry keys.
- Risks: Complex state transitions are brittle; many operations ignore return codes (e.g., `RegSetValueExW` in `SET_VALUE`); static line-buffer functions are non-reentrant; realloc checks are minimal.
- Study notes: Best file to understand Windows-compat quirks (fuzzy `REGEDIT...` header acceptance, escape handling, hex multiline semantics).

## `sources/gaming/wine/programs/reg/query.c`
- Purpose: Implements `REG QUERY` for listing values/subkeys or querying a specific value, optionally recursive.
- Important symbols: `reg_type_to_wchar()`, `reg_data_to_wchar()`, `query_value()`, `query_all()`, `run_query()`, static globals `num_values_found`/`sam`.
- Output behavior: Formats value rows as name/type/data, prints default value label for unnamed value, reports recursive match count.
- Dependencies: Registry query/enumeration APIs plus shared formatting/path helpers.
- Integration role: Read-only introspection command in the `reg.exe` suite.
- Risks: Global counters/settings can leak state if reused in-process; conversion for `REG_MULTI_SZ` and binary is custom and may not match every Windows edge case; dynamic buffer growth has limited failure checks.
- Study notes: Useful for understanding how textual output is normalized across registry types.

## `sources/gaming/wine/programs/reg/reg.c`
- Purpose: Core runtime for `reg.exe`: command dispatch, shared helpers, key parsing, messaging, and console output behavior.
- Important symbols: `root_rels[]`, `type_rels[]`, `output_message()`, `ask_confirm()`, `parse_registry_key()`, `get_operation()`, `wmain()`.
- Shared infrastructure: Maps short/long root key names; centralizes resource-string formatting; handles redirected console output by falling back from `WriteConsoleW` to OEM `WriteFile`.
- Dependencies: Resource strings (`resource.h`/`reg.rc`), Win32 console and registry APIs, Wine debug logging.
- Integration role: Entry point that routes to `reg_add/copy/delete/export/import/query`.
- Risks: `parse_registry_key()` mutates input string to trim trailing slash; command handling relies on many manual option checks in subcommands; error text correctness depends on resource IDs.
- Study notes: Start here to trace top-level CLI flow and shared semantics before diving into each subcommand file.

## `sources/gaming/wine/programs/reg/reg.h`
- Purpose: Public internal header for this module; defines shared constants, types, and cross-file function prototypes.
- Important symbols: `MAX_SUBKEY_LEN`, `struct reg_type_rels`, extern `type_rels[9]`, prototypes for all subcommands and utility functions.
- Dependencies: `<windows.h>`, module resources via `resource.h`.
- Integration role: Contract surface among `reg.c` and subcommand implementation files.
- Risks: Fixed `MAX_SUBKEY_LEN` can become a hidden assumption; function contracts are informal (no ownership annotations).
- Study notes: Use as quick index of shared helpers and where responsibilities are split.

## `sources/gaming/wine/programs/reg/reg.rc`
- Purpose: English string table for usage/help, prompts, and runtime error/success messages.
- Important symbols/config: `STRING_*` resources for all operations and prompts (`YES/NO/ALL`, usage for each subcommand, `/reg:32`/`/reg:64` help).
- Dependencies: `resource.h` IDs, loaded at runtime via `LoadStringW`.
- Integration role: Decouples user-facing text from code paths; command modules call `output_message(id, ...)`.
- Risks: Message-content drift from actual behavior (e.g., if parser behavior changes but help text is not updated); localization-sensitive hotkeys (`Y/N/A`) are embedded here.
- Study notes: Essential for validating intended CLI UX and confirming error-path intent without tracing every branch.

## `sources/gaming/wine/programs/reg/resource.h`
- Purpose: Central numeric ID mapping for all resource strings used by `reg.exe`.
- Important symbols: Grouped `STRING_*` ranges per source unit (`reg.c`, `add.c`, `copy.c`, etc.).
- Dependencies: Included by both C sources and `reg.rc`.
- Integration role: Stable contract between code (`output_message(STRING_...)`) and resource table definitions.
- Risks: ID collisions or reordering errors can silently misroute messages.
- Study notes: Useful for quickly locating which file “owns” a given runtime message.

