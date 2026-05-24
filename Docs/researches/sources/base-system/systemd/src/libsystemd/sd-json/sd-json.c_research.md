# Research: sources/base-system/systemd/src/libsystemd/sd-json/sd-json.c

Source group: `group-008710-72dbc2736bf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-json/sd-json.c`

### Purpose
Core implementation of `libsystemd` JSON variant handling (`sd_json_variant`): creation, ownership/refcounting, parsing/tokenizing, formatting/printing, mutation/merge helpers, normalization/sorting, builder DSL (`sd_json_build*`), and schema-like dispatch (`sd_json_dispatch*`).

### Important symbols and configuration
- `struct sd_json_variant`: compact tagged container with inline/simple values, embedded child entries for arrays/objects, reference-surrogate mode, source location metadata, and sensitivity/sort/normalize flags.
- Pointer classes:
  - magic pointers (`JSON_VARIANT_MAGIC_*`) for common constants (`null`, booleans, zero numbers, empty string/array/object),
  - tagged const-string pointers (LSB set),
  - regular heap objects.
- `DEPTH_MAX` (`2*1024`): hard nesting limit for parse/build safety.
- `JsonSource`: shared filename + max line/column tracking for diagnostics.
- Key internal normalizers:
  - `json_variant_dereference()`
  - `json_variant_formalize()` / `json_variant_conservative_formalize()`
- Parse pipeline:
  - `json_tokenize()` + `json_parse_string()` + `json_parse_number()`
  - `json_parse_internal()` state machine using `JsonStack`/`JsonExpect`.
- Builder pipeline:
  - `sd_json_buildv()` command-driven varargs machine (`_SD_JSON_BUILD_*`, `_JSON_BUILD_*`).
- Dispatch pipeline:
  - `sd_json_dispatch_full()` + typed helpers (`sd_json_dispatch_uint64`, `..._string`, `..._strv`, etc.).
- Formatting:
  - `json_format()` / `sd_json_variant_dump()` / `sd_json_variant_format()`
  - supports pretty/color/SSE/JSON-seq/source-location/censor-sensitive modes.

### Dependencies
- Heavy use of systemd utility layers: allocation/realloc macros, UTF-8/UTF-16 helpers, parse/safe-conversion helpers, fd/file I/O, logging, ANSI/TTY detection, time/rate/pid/address helpers, string/set/strv utilities.
- Integrates with `sd-json.h` public API and `json-internal.h` internal build-token definitions/macros.

### Integration role
- This file is effectively the behavioral center of systemd JSON handling.
- Other modules feed domain data into JSON via `sd_json_build*`, parse external JSON via `sd_json_parse*`, and validate/extract fields via `sd_json_dispatch*`.
- Source-location propagation plus `json_log_internal()` ties JSON errors to configuration diagnostics.

### Risks and sharp edges
- Pointer-tagging model is efficient but subtle; misuse of “regular vs magic vs const-string” checks can cause invalid dereference paths.
- In-place mutation paths (`append_array` with realloc, source patching with single-ref optimization) depend on strict refcount/embedding invariants.
- Numeric coercion intentionally returns fallback values (`0`/`0.0`) with debug logs on mismatch/lossy conversion; callers must not treat these as hard-parse failures.
- Normalization semantics exclude non-losslessly-integer real numbers; equality/normalization expectations can surprise users.
- Duplicate object keys are tolerated in raw objects but break sorting/normalization guarantees (`-ENOTUNIQ` paths).
- Parser enforces strict JSON UTF-8 and escape handling; extension tolerance is mainly in dispatch (`ALLOW_EXTENSIONS`) rather than parser syntax.
- Sensitive-data behavior is one-way and recursive-on-free; const-string/magic variants are never scrubbed.

### Study notes
- Best reading order:
  1. Variant representation + pointer classification (`json_variant_is_*`, struct layout).
  2. Constructors/accessors/refcount and sensitive handling.
  3. Parser/tokenizer state machine.
  4. Builder vararg command machine.
  5. Dispatch framework and typed callbacks.
- Pay special attention to `is_embedded` vs `is_reference`; many ownership and lifetime rules hinge on this distinction.
- When auditing behavior changes, verify three planes separately: parse acceptance, in-memory normalization/equality, and dispatch-time validation.

