# Research: sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/yamlprivateh.go

Source group: `group-035789-71ca3b08f5de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/scannerc.go`

- **Purpose**
  - Implements YAML scanner/lexer: converts byte stream in `yaml_parser_t` into `yaml_token_t` queue for the parser stage.
  - Handles YAML 1.2 tokenization complexity: indentation-driven block tokens, flow tokens, directives, scalars, anchors/tags, and comment attachment metadata.

- **Important symbols/configuration**
  - Core entry points: `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`.
  - Buffer primitives: `cache`, `skip`, `skip_line`, `read`, `read_line`.
  - Simple-key machinery: `yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`; 1024-char lookahead rule enforced.
  - Depth guards: `max_flow_level = 10000`, `max_indents = 10000`.
  - Scalar scanners: `yaml_parser_scan_block_scalar`, `yaml_parser_scan_flow_scalar`, `yaml_parser_scan_plain_scalar`.
  - Comment model: `yaml_parser_scan_line_comment`, `yaml_parser_scan_comments` populating `parser.comments` with head/line/foot placement.
  - Error path: `yaml_parser_set_scanner_error`, `yaml_parser_set_scanner_tag_error`.

- **Dependencies**
  - Strongly depends on parser state/data structs from `yamlh.go` (`yaml_parser_t`, token types, marks).
  - Uses character helpers from `yamlprivateh.go` (`is_blankz`, `is_break`, `width`, etc.).
  - Calls other scanner helpers defined elsewhere in package (e.g., `yaml_insert_token`, `yaml_parser_update_buffer`).

- **Integration role**
  - First semantic stage after reader decoding; its emitted tokens determine parser state transitions and final AST/node construction.
  - Comment placement logic feeds higher-level comment-preservation behavior in emitted/round-tripped YAML.

- **Risks**
  - High complexity and many edge-condition branches (indentation + flow + simple-key timing) are regression-prone.
  - Manual UTF-8/escape handling and byte indexing can mis-handle malformed multi-byte sequences if guards are bypassed.
  - Large hardcoded limits (10k depth) prevent runaway nesting but can still be abused for resource pressure.
  - Several TODOs acknowledge non-ideal YAML compatibility choices (plain-scalar start rules, URI logic).

- **Study notes**
  - Read in this order: token dispatch (`yaml_parser_fetch_next_token`) → key/indent helpers → scalar scanners.
  - To debug parse oddities, trace `parser.mark`, `flow_level`, `indent`, and `simple_keys_by_tok`.
  - Comment reclassification around block entries is nontrivial and central to preserving user-facing comments.

---

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/sorter.go`

- **Purpose**
  - Defines deterministic ordering for map keys during marshaling via `keyList` implementing `sort.Interface`.

- **Important symbols/configuration**
  - `type keyList []reflect.Value` with `Len/Swap/Less`.
  - `Less` normalizes interface/pointer wrappers, compares numerics via `keyFloat`/`numLess`, and applies “natural-ish” string ordering (digit-aware rune comparison).
  - `keyFloat` treats bool as numeric (`false=0`, `true=1`) for cross-kind numeric ordering.

- **Dependencies**
  - Uses `reflect` for runtime kind/value inspection.
  - Uses `unicode` (`IsDigit`, `IsLetter`) for mixed alnum string comparison.

- **Integration role**
  - Stabilizes YAML output ordering, improving reproducibility and diff readability.

- **Risks**
  - Ordering semantics may surprise users (bool mixed with numbers, rune/number heuristics).
  - Reflect-heavy comparator can be expensive for large key sets.
  - Numeric parsing in strings uses `int64` accumulation; very long digit runs may overflow comparison intent.

- **Study notes**
  - Test with heterogeneous key types and keys like `a2`, `a10`, `a02`, symbols, and mixed letters/digits to verify expected stability.

---

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/writerc.go`

- **Purpose**
  - Minimal writer backend for emitter buffering and flush/error handling.

- **Important symbols/configuration**
  - `yaml_emitter_set_writer_error`: sets `yaml_WRITER_ERROR` + message.
  - `yaml_emitter_flush`: no-op if buffer empty; otherwise calls `write_handler` and resets `buffer_pos`.

- **Dependencies**
  - Relies on `yaml_emitter_t` from `yamlh.go` and externally configured `write_handler`.

- **Integration role**
  - Final output boundary from emitter internals to actual `io.Writer`/byte sink.

- **Risks**
  - Panics if `write_handler` is unset (programmer error path).
  - Write errors are surfaced as emitter errors; callers must check and propagate.

- **Study notes**
  - Good checkpoint when debugging truncated output or missing final bytes: verify `finish/close` paths trigger `yaml_emitter_flush`.

---

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/yaml.go`

- **Purpose**
  - Public API layer for YAML encode/decode, `Node` model, tag/style handling, struct field metadata caching, and zero-value logic.

- **Important symbols/configuration**
  - Public interfaces: `Unmarshaler`, `Marshaler`, `IsZeroer`.
  - Entry APIs: `Unmarshal`, `Marshal`, `NewDecoder`/`Decode`, `NewEncoder`/`Encode`/`Close`, `Node.Decode`, `Node.Encode`.
  - Decoder strictness toggle: `Decoder.KnownFields(bool)`.
  - Panic-to-error bridge: `handleErr`, `yamlError`, `fail/failf`.
  - AST model: `Node` with `Kind`, `Style`, `Tag`, `Value`, `Anchor`, comments, `Line/Column`.
  - Tag helpers: `Node.ShortTag`, `LongTag`, `indicatedString`, `SetString`.
  - Struct reflection cache: `getStructInfo`, global `structMap` + `fieldMapMutex`, inline map/struct processing, duplicate-key checks, unsupported-tag-flag errors.
  - Omit-empty logic: `isZero` with custom `IsZeroer` support.

- **Dependencies**
  - Uses internal parser/encoder constructors (`newParser`, `newParserFromReader`, `newDecoder`, `newEncoder`, etc.) from other package files.
  - Uses `reflect`, `sync`, `io`, `strings`, `utf8`, `errors`, `fmt`.

- **Integration role**
  - Main facade consumed by Podman vendored code and users; coordinates parser/scanner/emitter internals with Go values and reflection metadata.

- **Risks**
  - Uses panic/recover for control flow; unexpected non-`yamlError` panics propagate.
  - Global struct cache grows with unique reflected types for process lifetime.
  - `inline` processing has strict constraints (map key type string, duplicate key conflicts) that fail at runtime.
  - `isZero` recursion over structs may be expensive on large nested values.

- **Study notes**
  - For behavior questions, start from API methods, then follow to parser/decoder or encoder paths.
  - Inline-tag and duplicate-field behavior is enforced in `getStructInfo`, not during low-level scan.

---

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/yamlh.go`

- **Purpose**
  - Core internal type/constant definitions for the whole YAML engine (scanner, parser, composer, emitter, writer).

- **Important symbols/configuration**
  - Protocol enums: `yaml_encoding_t`, `yaml_break_t`, `yaml_error_type_t`.
  - Position tracking: `yaml_mark_t`.
  - Token/event/node enums and structs: `yaml_token_type_t`, `yaml_token_t`, `yaml_event_type_t`, `yaml_event_t`, `yaml_node_t`, `yaml_document_t`.
  - Parser state machine enum: `yaml_parser_state_t` with full block/flow states.
  - Parser runtime struct: `yaml_parser_t` includes buffers, token queue, simple-key stacks, indent state, comments, parser states, directives.
  - Emitter runtime struct: `yaml_emitter_t` includes formatting prefs (indent/width/break/unicode/canonical), event queue, context flags, comment fields, anchor tracking.

- **Dependencies**
  - Imports only `fmt` and `io`; used broadly by all other package files.

- **Integration role**
  - Shared contract layer: all scanner/parser/emitter files read/write these fields directly.
  - Centralizes error and token vocabulary that higher-level `yaml.go` logic depends on.

- **Risks**
  - Large mutable structs with many coupled fields increase maintenance and invariants complexity.
  - Internal fields are not encapsulated; correctness depends on disciplined updates across many files.

- **Study notes**
  - Keep this file open while reading scanner/parser/emitter code; it is the schema for runtime state transitions.
  - `String()` methods for token/parser/event enums are useful for debugging instrumentation.

---

## `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v3/yamlprivateh.go`

- **Purpose**
  - Private low-level constants and byte-classification helpers used by scanner/emitter hot paths.

- **Important symbols/configuration**
  - Buffer sizing constants: `input_raw_buffer_size`, `input_buffer_size`, `output_buffer_size`, `output_raw_buffer_size`, and initial stack/queue/string sizes.
  - Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_ascii`, `is_printable`, `is_blankz`, `is_breakz`, etc.
  - Converters: `as_digit`, `as_hex`.
  - UTF-8 width helper: `width(byte)`.

- **Dependencies**
  - No imports; pure helper layer.

- **Integration role**
  - Performance-critical utility surface used per-character throughout `scannerc.go` and emitter internals.

- **Risks**
  - Functions assume caller ensured sufficient lookahead (`b[i+1]`, `b[i+2]` access); misuse causes out-of-bounds panic.
  - Readability tradeoff from inlined boolean expressions and duplicated logic in `*_z` helpers.
  - `is_bom` ignores index argument and checks `b[0..2]` directly, so caller expectations must match this behavior.

- **Study notes**
  - When auditing scanner safety, verify every helper call site has preceding `yaml_parser_update_buffer` with enough bytes.
  - These helpers encode YAML lexical rules compactly; changes here ripple widely across tokenization behavior.

