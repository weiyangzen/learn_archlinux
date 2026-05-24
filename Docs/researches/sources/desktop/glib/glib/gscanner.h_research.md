# Research: sources/desktop/glib/glib/gscanner.h

Source group: `group-009842-2de3bc158bea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/glib/gscanner.c`

**Purpose**
- Implements GLib’s configurable lexical scanner engine (`GScanner`) for tokenizing text/file input into `GTokenType` + `GTokenValue`.
- Handles scanning lifecycle: creation/destruction, input source switching, token read/peek, symbol table scoping, and diagnostics.

**Important symbols/configuration**
- `g_scanner_config_template`: default behavior (identifier/symbol scanning on, octal/hex/float on, binary off, comments usually skipped, `char_2_token` on, `store_int64` off).
- Core internals:
  - `g_scanner_get_token_ll()`: low-level tokenizer state machine (comments, strings, numeric forms, identifiers, chars).
  - `g_scanner_get_token_i()`: post-processing/filter layer (skip chars/comments, token remapping like `numbers_2_int`, `int_2_float`, `symbol_2_token`).
  - `g_scanner_char_2_num()`: radix digit conversion helper.
- Symbol scoping:
  - `GScannerKey { scope_id, symbol, value }`, hash/equality helpers, and lookup/add/remove/foreach APIs.
  - Optional `scope_0_fallback` in lookups.
- Diagnostics:
  - `g_scanner_error()`, `g_scanner_warn()`, default `g_scanner_msg_handler()`, and rich formatter `g_scanner_unexp_token()`.

**Dependencies**
- GLib core utilities: memory (`g_new`, `g_free`), strings (`GString`, `g_strdup_vprintf`, `g_strtod`, `g_ascii_strtoull`), hash tables, datalist, assertions/macros.
- Platform I/O: `read()`, `lseek()` (`unistd.h`/`io.h` via `G_OS_UNIX`/`G_OS_WIN32`), `errno`.

**Integration role**
- Runtime backend for public API declared in `gscanner.h`.
- Used by higher-level parsers needing configurable lexical rules and symbol-to-token/value mapping.
- Supports both in-memory text and FD-based streaming with read-ahead buffer and sync-back (`g_scanner_sync_file_offset`).

**Risks / edge cases**
- `peek` then config/scope mutation can yield surprising behavior (peeked token is cached and not re-evaluated).
- Numeric parsing is permissive/legacy-like; malformed mixed-radix/float forms surface as `G_TOKEN_ERROR` with specific `GErrorType`.
- Unterminated strings/comments become EOF-related scanner errors.
- Case-insensitive symbol mode lowercases using Latin-1-oriented macro (`to_lower`), not full Unicode case folding.
- `symbol_2_token` casts symbol values to `GTokenType`; caller must ensure values are valid token-compatible integers.

**Study notes**
- Understand two-stage token flow: low-level lexing (`_ll`) then policy transforms (`_i`).
- Track ownership: string/comment/identifier token payloads are heap-allocated and freed via `g_scanner_free_value()`.
- Input switching (`input_file`/`input_text`) resets token state and may flush/sync buffered file reads.

---

## FILE: `sources/desktop/glib/glib/gscanner.h`

**Purpose**
- Public API/ABI contract for GLib scanner: types, config bitfields, token/error enums, and function prototypes.
- Defines compatibility macros for older symbol APIs and deprecated no-op freeze/thaw macros.

**Important symbols/configuration**
- Character set macros: `G_CSET_*` (ASCII + Latin-1 sets) used to define identifier classes.
- `GErrorType`: scanner error taxonomy (`UNEXP_EOF`, `FLOAT_MALFORMED`, etc.).
- `GTokenType`: token universe, including punctuation-as-token values and scanner-specific tokens (`G_TOKEN_*`).
- `GTokenValue` union: payload carrier (`v_int`, `v_int64`, `v_float`, `v_string`, `v_symbol`, etc.).
- `GScannerConfig` bitfields: fine-grained behavior toggles (`scan_*`, `skip_*`, remaps like `numbers_2_int`, `int_2_float`, `symbol_2_token`, `store_int64`).
- `GScanner` struct: public fields for current/peek token state and message handler; private-ish internals embedded for ABI continuity.

**Dependencies**
- GLib headers: `gdataset.h`, `ghash.h`; standard GLib macros (`G_BEGIN_DECLS`, availability/deprecation annotations).
- Expects inclusion via `<glib.h>` (`__GLIB_H_INSIDE__` / `GLIB_COMPILATION` guard).

**Integration role**
- Serves as the interface consumed by applications/libraries; implementation resides in `gscanner.c`.
- Exposes scope-based symbol table operations used to map identifiers to semantic values/tokens during parse.

**Risks / edge cases**
- Struct includes fields marked private/public but physically exposed; direct external mutation can break invariants.
- Token/value interpretation depends on config (`store_int64`, remap flags), so consumers must branch correctly.
- Deprecated macros still compile but may hide modern scope-based API expectations.

**Study notes**
- Treat `GScannerConfig` as the main behavior dial; most parser behavior changes are config-driven rather than API-driven.
- Prefer scope APIs (`g_scanner_scope_*`) over deprecated default-scope wrappers for clarity and future-proofing.

