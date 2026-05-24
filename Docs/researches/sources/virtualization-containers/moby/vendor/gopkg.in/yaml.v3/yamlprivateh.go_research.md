# Research: sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/yamlprivateh.go

Source group: `group-034528-832780f116c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/scannerc.go`
- **Purpose:** Implements the YAML scanner (tokenizer) for go-yaml v3, converting buffered bytes into `yaml_token_t` stream with YAML 1.2-ish rules plus project-specific comment handling.
- **Important symbols/config:**
  - Core entrypoints: `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`.
  - Cursor helpers: `cache`, `skip`, `skip_line`, `read`, `read_line`.
  - State machinery: simple keys (`yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`), indentation (`yaml_parser_roll_indent`, `yaml_parser_unroll_indent`), flow nesting (`yaml_parser_increase_flow_level`, `yaml_parser_decrease_flow_level`).
  - Limits: `max_flow_level = 10000`, `max_indents = 10000`, simple-key lookahead limit `1024`, directive number length `max_number_length = 2`.
  - Scalar/tag scanners: block/flow/plain scalar scanners, tag/anchor/directive parsing, URI escape decoding.
- **Dependencies:** Relies heavily on parser/token structs and enums from `yamlh.go`, character predicates from `yamlprivateh.go`, plus other scanner/parser helpers in package (`yaml_parser_update_buffer`, `yaml_insert_token`, etc.).
- **Integration role:** Front-end lexical stage feeding parser tokens; also attaches and reclassifies comments (`head/line/foot`) so higher layers can preserve comment placement in `Node`/emission flows.
- **Risks/edge cases:**
  - High-complexity control flow around simple-key disambiguation and comment reattachment is regression-prone.
  - Multiple manual lookaheads/indexing on byte slices assume buffer refill correctness.
  - Known TODOs indicate intentionally restrictive or “less reasonable” logic for plain scalars/tag URI char set.
  - `trace` debug printer writes to stdout if used.
- **Study notes:** Follow call chain `yaml_parser_scan -> fetch_more_tokens -> fetch_next_token`; then deep-dive `fetch_value` (simple-key insertion), `scan_block_scalar`, and comment paths (`scan_comments`, `scan_line_comment`) since those are the most behavior-dense parts.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/sorter.go`
- **Purpose:** Deterministic ordering for map keys during YAML marshaling via `sort.Interface` (`keyList`).
- **Important symbols/config:**
  - `keyList.Less` handles dereferencing interfaces/pointers, numeric-vs-string ordering, and natural-like string comparison with digit runs.
  - `keyFloat` normalizes ints/uints/floats/bools to numeric sort domain.
  - `numLess` compares same-kind numeric/bool values exactly.
- **Dependencies:** `reflect` for dynamic key typing; `unicode` for rune-level letter/digit checks.
- **Integration role:** Supports stable map emission ordering in encoder paths (not shown here), reducing output nondeterminism.
- **Risks/edge cases:**
  - Cross-kind numeric comparison via `float64` can lose precision for large integers.
  - Mixed-type key ordering is implementation-defined (`Kind()` ordering), stable but not semantic YAML ordering.
  - String comparator has specialized digit/leading-zero rules that may surprise callers expecting plain lexicographic sort.
- **Study notes:** Verify intended ordering with tests covering large uint64 keys, mixed numeric kinds, and strings like `a2`, `a10`, `a02`.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/writerc.go`
- **Purpose:** Minimal emitter write backend: set writer errors and flush buffered output.
- **Important symbols/config:**
  - `yaml_emitter_set_writer_error` sets `yaml_WRITER_ERROR` and message.
  - `yaml_emitter_flush` validates `write_handler`, writes `emitter.buffer[:buffer_pos]`, then resets `buffer_pos`.
- **Dependencies:** `yaml_emitter_t` and `yaml_write_handler_t` from `yamlh.go`.
- **Integration role:** Final I/O boundary for emission pipeline; all serialized bytes pass through this flush path.
- **Risks/edge cases:**
  - Panics if `write_handler` is unset.
  - Write failures are wrapped as emitter writer error; partial-write semantics depend entirely on handler contract.
- **Study notes:** When debugging output issues, inspect handler implementation first, then confirm flush cadence in emitter state machine.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/yaml.go`
- **Purpose:** Public API surface for marshal/unmarshal/stream encode-decode, `Node` model, tag/style enums, struct-tag metadata caching, and zero-value logic.
- **Important symbols/config:**
  - Public interfaces: `Unmarshaler`, `Marshaler`, `IsZeroer`.
  - APIs: `Unmarshal`, `Marshal`, `NewDecoder`/`Decode`, `NewEncoder`/`Encode`/`Close`, `Node.Encode`/`Node.Decode`.
  - Error model: internal panic/recover via `fail`, `failf`, `handleErr`; external `TypeError` aggregates conversion failures.
  - `Node` helpers: `ShortTag`, `LongTag`, `SetString`, `IsZero`, style/kind constants.
  - Struct metadata cache: `getStructInfo`, global `structMap` + `fieldMapMutex`; tag flags `omitempty`, `flow`, `inline`; duplicate key and invalid-inline validation.
- **Dependencies:** `reflect`, `io`, `strings`, `sync`, `utf8`, `errors`, `fmt`; internal parser/encoder/resolver helpers in same package.
- **Integration role:** Primary boundary consumed by Moby callers; bridges raw parser/emitter internals to idiomatic Go API and reflection-based mapping.
- **Risks/edge cases:**
  - Panic-based internal flow requires recovery wrappers to be consistently used.
  - Global struct cache can grow with many distinct reflected types.
  - `inline` behavior is strict (single inline map, string-key map only), and duplicate keys fail at runtime.
  - `Node` preserves semantic structure/comments, not exact original formatting.
- **Study notes:** For behavior debugging, trace API path (`Decode`/`Unmarshal`) into parser + decoder, and inspect `getStructInfo` outcomes for tag-related surprises.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/yamlh.go`
- **Purpose:** Internal “header” definitions for the C-style port: enums, tokens/events/nodes/doc structs, parser/emitter state machines, and handler types.
- **Important symbols/config:**
  - Core enums: `yaml_error_type_t`, token/event/node types, parser/emitter states, encoding/break/style types.
  - Core structs: `yaml_token_t`, `yaml_event_t`, `yaml_node_t`, `yaml_document_t`, `yaml_parser_t`, `yaml_emitter_t`.
  - Handler signatures: `yaml_read_handler_t`, `yaml_write_handler_t`.
  - YAML tag constants (`yaml_STR_TAG`, `yaml_MAP_TAG`, etc.).
  - Comment transport fields exist at parser/event/emitter levels.
- **Dependencies:** `fmt` and `io`; otherwise foundational types for all other package files.
- **Integration role:** Shared contract layer across scanner/parser/emitter code paths; defines all mutable runtime state for parsing/emitting.
- **Risks/edge cases:**
  - Large mutable structs with many coupled fields increase state-consistency risk.
  - Comment-related fields across multiple layers raise complexity of correct propagation.
  - Extensive internal exposure inside package means subtle invariants are easy to violate.
- **Study notes:** Keep this file open while reading other internals; it is the type/state reference map for nearly every function.

### `sources/virtualization-containers/moby/vendor/gopkg.in/yaml.v3/yamlprivateh.go`
- **Purpose:** Low-level constants and byte-classification helpers used by scanner/emitter hot paths.
- **Important symbols/config:**
  - Buffer sizing constants: `input_raw_buffer_size=512`, `input_buffer_size=1536`, `output_buffer_size=128`, `output_raw_buffer_size=258`, initial stack/queue/string sizes `16`.
  - Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_printable`, `is_blankz`, `is_breakz`, etc.
  - Conversion helpers: `as_digit`, `as_hex`, UTF-8 `width`.
- **Dependencies:** None outside package; pure byte-level helpers.
- **Integration role:** Performance-critical lexical primitives for scanning/parsing; used per-character across tokenization.
- **Risks/edge cases:**
  - Helpers assume enough lookahead bytes (`b[i+1]`, `b[i+2]`); safety depends on callers ensuring buffer fill.
  - `is_bom` ignores its `i` parameter and checks from `b[0]`, which is intentional-by-use but easy to misuse.
  - Byte-level UTF-8 logic is compact but unforgiving if called on malformed/incomplete buffers.
- **Study notes:** Validate caller preconditions (`yaml_parser_update_buffer`) whenever predicates read multi-byte sequences.

