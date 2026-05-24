# Research: sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/yamlprivateh.go

Source group: `group-036035-eed5a9469790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `scannerc.go`
**Purpose**  
Implements the YAML scanner (lexer) for `gopkg.in/yaml.v3`: converts a byte stream into YAML tokens, including complex YAML 1.2 behaviors (indentation blocks, simple keys, scalar styles, directives, tags, anchors, and comments).

**Important symbols / configuration**  
- Core entry points: `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`.
- Cursor/buffer primitives: `cache`, `skip`, `skip_line`, `read`, `read_line`.
- Simple-key machinery: `yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`.
- Structural depth guards: `max_flow_level = 10000`, `max_indents = 10000`.
- Token producers: `yaml_parser_fetch_*` for stream/doc/flow/block/key/value/scalars/tags/anchors.
- Scalar scanners: `yaml_parser_scan_block_scalar`, `yaml_parser_scan_flow_scalar`, `yaml_parser_scan_plain_scalar`.
- Comment handling extensions: `yaml_parser_scan_line_comment`, `yaml_parser_scan_comments` (head/line/foot comment association).
- Error path: `yaml_parser_set_scanner_error`, `yaml_parser_set_scanner_tag_error`.

**Dependencies**  
- Uses parser/token/mark/comment structs from `yamlh.go`.
- Uses byte classifiers from `yamlprivateh.go` (`is_blankz`, `is_break`, `width`, etc.).
- Relies on helper functions implemented elsewhere in package (`yaml_parser_update_buffer`, `yaml_insert_token`, parser lifecycle).

**Integration role**  
Scanner is the first semantic stage after input decoding; parser state machine consumes emitted tokens. Its comment-association logic directly affects `Node` comment fields later exposed via public API.

**Risks**  
- High complexity in YAML edge cases (simple key validity window, folding/chomping, block indent unroll).
- Many manual buffer/index operations; correctness depends on strict lookahead/update invariants.
- Hard-coded limits (`10000`) prevent runaway nesting but may reject extreme inputs.
- Several TODO comments indicate known strictness/heuristic compromises vs YAML spec.

**Study notes**  
- Read this file alongside `parserc.go` to track token-to-event transitions.
- Focus first on `yaml_parser_fetch_next_token` dispatch and simple-key lifecycle; most bugs cluster there.
- Comment reassignment around indentation/sequence entries is a Go-specific enhancement worth tracing end-to-end.

---

## `sorter.go`
**Purpose**  
Defines deterministic ordering for map keys during marshaling via `sort.Interface` on `[]reflect.Value`.

**Important symbols / configuration**  
- `type keyList []reflect.Value` with `Len`, `Swap`, `Less`.
- `Less` behavior:
  - Dereferences interfaces/pointers.
  - Numeric/bool keys compared numerically via `keyFloat` + `numLess`.
  - Non-string non-numeric ordered by `reflect.Kind`.
  - String keys use rune-wise comparison with digit-aware “natural-ish” ordering.
- Helpers: `keyFloat`, `numLess`.

**Dependencies**  
- `reflect` for runtime type handling.
- `unicode` for rune class checks and digit logic.

**Integration role**  
Used by encoder/map marshaling path to produce stable YAML output ordering across runs and mixed key types.

**Risks**  
- Numeric comparison coerces to `float64`; large `uint64` precision loss can affect ordering.
- Mixed-type ordering by `reflect.Kind` is deterministic but not domain-semantic.
- Natural sort logic is nuanced; edge cases with leading zeros and mixed alnum strings may surprise users.

**Study notes**  
- Validate expected ordering with representative map-key tests (ints, uint64 extremes, `"a2"` vs `"a10"`, mixed punctuation).

---

## `writerc.go`
**Purpose**  
Minimal emitter-side write/flush layer for buffered output.

**Important symbols / configuration**  
- `yaml_emitter_set_writer_error`: sets `yaml_WRITER_ERROR` and message.
- `yaml_emitter_flush`:
  - Requires `write_handler` (panics if unset).
  - No-op on empty buffer.
  - Writes `buffer[:buffer_pos]`, then resets `buffer_pos`.

**Dependencies**  
- `yaml_emitter_t` and `yaml_error_type_t` from `yamlh.go`.
- Caller-provided `yaml_write_handler_t`.

**Integration role**  
Terminal I/O boundary for emission pipeline; all encoded YAML bytes eventually pass through this function.

**Risks**  
- Panics on misconfigured emitter (`write_handler == nil`) rather than returning error.
- Partial/slow writer behavior delegated entirely to handler contract.

**Study notes**  
- Track where handler is installed (`yaml_emitter_set_output*` path) when diagnosing write failures.

---

## `yaml.go`
**Purpose**  
Public API layer and high-level orchestration for marshal/unmarshal, stream encoder/decoder types, `Node` model, tag/style helpers, and struct-field metadata caching.

**Important symbols / configuration**  
- Public interfaces: `Unmarshaler`, `Marshaler`, `IsZeroer`.
- Core API: `Unmarshal`, `Marshal`, `NewDecoder`/`Decode`, `NewEncoder`/`Encode`/`Close`, `Node.Encode`/`Node.Decode`.
- Panic-to-error boundary: `handleErr`, `yamlError`, `fail`, `failf`.
- Rich data model: `Node` (`Kind`, `Style`, `Tag`, comments, positions, anchors/aliases, content).
- Tag helpers: `ShortTag`, `LongTag`, `SetString`, `indicatedString`.
- Struct reflection cache: `getStructInfo`, `structMap`, `fieldMapMutex`, `fieldInfo`/`structInfo`.
- Strict field option in streams: `Decoder.KnownFields`.

**Dependencies**  
- Internal parser/encoder constructors and logic (`newParser`, `newDecoder`, `newEncoder`, `resolve`, tag helpers).
- Reflection and sync primitives for metadata caching.

**Integration role**  
Main package surface consumed by Podman and all callers; bridges bytes/streams ↔ internal YAML AST/events ↔ Go values.

**Risks**  
- Reflection-heavy paths can hide runtime errors until execution (duplicate keys, bad inline usage).
- Global struct cache grows by encountered types; guarded by RW mutex.
- Error model mixes panic/recover internally with returned errors externally; debugging requires awareness of `fail*` paths.

**Study notes**  
- For behavior questions, follow call chain: API function → parser/decoder or encoder → scanner/parser/emitter internals.
- `getStructInfo` is central for tags (`omitempty`, `flow`, `inline`) and duplicate-key validation.

---

## `yamlh.go`
**Purpose**  
Internal “header” file defining core enums, structs, constants, and state machines for parser/emitter/scanner/document representation.

**Important symbols / configuration**  
- Core enums: `yaml_encoding_t`, `yaml_break_t`, `yaml_error_type_t`, token/event/node/parser/emitter states.
- Token/event/node/document structs: `yaml_token_t`, `yaml_event_t`, `yaml_node_t`, `yaml_document_t`.
- Engine structs: `yaml_parser_t`, `yaml_emitter_t`.
- Comment model: `yaml_comment_t` plus parser/emitter comment fields.
- Tags/constants: YAML core tag URIs (`yaml_STR_TAG`, `yaml_MAP_TAG`, etc.).
- Handler types: `yaml_read_handler_t`, `yaml_write_handler_t`.

**Dependencies**  
- Standard `io` for reader/writer fields.
- Used by nearly all package internals as shared type contract.

**Integration role**  
Defines the package’s internal ABI between reader/scanner/parser/composer/emitter/writer components.

**Risks**  
- Large mutable state structs with many coupled fields increase invariants/maintenance burden.
- Some legacy C-style field patterns remain (manual stacks/queues), so misuse can cause subtle state bugs.

**Study notes**  
- Keep this open as a reference while reading algorithm files (`scannerc.go`, parser/emitter files).
- Parser/emitter state `String()` methods are useful for tracing/debug logs.

---

## `yamlprivateh.go`
**Purpose**  
Low-level constants and byte classification helpers used by scanner/reader/emitter hot paths.

**Important symbols / configuration**  
- Buffer/stack sizing: `input_raw_buffer_size`, `input_buffer_size`, `output_buffer_size`, `initial_*_size`.
- Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_printable`, `is_break`, `is_blankz`, etc.
- Conversion helpers: `as_digit`, `as_hex`.
- UTF-8 width helper: `width`.

**Dependencies**  
- Pure byte-slice utilities, no external dependencies.

**Integration role**  
Foundational utility layer for lexical scanning and encoding safety checks; performance-sensitive and heavily reused.

**Risks**  
- Some helpers assume sufficient lookahead (`b[i+1]`, `b[i+2]`); callers must guarantee buffered bytes.
- `is_bom` ignores `i` parameter and checks `b[0..2]`, so semantics depend on call-site convention.
- Inlined combined predicates (`is_breakz`, `is_blankz`) favor speed but are harder to audit.

**Study notes**  
- Verify caller preconditions (`yaml_parser_update_buffer`) whenever tracing potential index panics.
- Any behavior change here has wide parser/emitter impact; treat as core compatibility surface.

