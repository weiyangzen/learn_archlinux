# Research: sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/yamlprivateh.go

Source group: `group-037784-d686f604c803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/scannerc.go`

- **Purpose**: Core YAML scanner/lexer for `yaml.v3`; converts buffered input into `yaml_token_t` stream, including YAML 1.2-ish rules, indentation handling, simple-key disambiguation, scalar parsing, directives/tags/anchors, and comment capture/association.
- **Important symbols/config**:
  - Token pipeline: `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`.
  - Cursor helpers: `cache`, `skip`, `skip_line`, `read`, `read_line`.
  - State mechanics: `yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`.
  - Structure control: `yaml_parser_roll_indent`, `yaml_parser_unroll_indent`, `max_flow_level=10000`, `max_indents=10000`.
  - Scalar scanners: `yaml_parser_scan_block_scalar`, `yaml_parser_scan_flow_scalar`, `yaml_parser_scan_plain_scalar`.
  - Directive/tag scanners: `yaml_parser_scan_directive`, `yaml_parser_scan_tag*`, `yaml_parser_scan_uri_escapes`.
  - Comment logic: `yaml_parser_scan_line_comment`, `yaml_parser_scan_comments` (head/line/foot transformations).
- **Dependencies**:
  - Heavy use of parser internals from `yamlh.go` (`yaml_parser_t`, `yaml_token_t`, marks, comment structs).
  - Character predicates from `yamlprivateh.go` (`is_blankz`, `is_break`, `width`, etc.).
  - External/internal helpers not shown here: `yaml_parser_update_buffer`, `yaml_insert_token`.
- **Integration role**: Feeds parser state machine with precise token stream; this is the semantic front door for all `Unmarshal`/`Decoder` behavior and for preserving comment placement in `Node`.
- **Risks**:
  - High complexity and many context-sensitive branches (flow vs block, implicit keys, comment reassignment).
  - UTF-8 width/escape handling is correctness-critical; malformed sequences can panic (`read` width check) or scanner-error.
  - Hard limits (`max_flow_level`, `max_indents`, version-number length) can reject extreme inputs.
  - Several TODO-style notes indicate intentionally conservative/non-ideal spec behavior.
- **Study notes**:
  - Read in order: token dispatcher -> simple-key logic -> indent stack -> scalar scanners.
  - For bug triage, track `mark/index/column/line` plus `simple_key_allowed` and `flow_level`; most scanner errors hinge on these.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/sorter.go`

- **Purpose**: Deterministic ordering for map keys during YAML emission using `sort.Interface` over `[]reflect.Value`.
- **Important symbols/config**:
  - `type keyList []reflect.Value` with `Less` implementing cross-kind ordering.
  - `keyFloat` normalizes numeric/bool kinds into sortable float64 key.
  - `numLess` preserves native-kind comparison after float tie.
  - String comparison includes rune-wise mixed alnum logic and numeric chunk comparison.
- **Dependencies**: `reflect`, `unicode`; used by encoder-side map serialization.
- **Integration role**: Ensures stable YAML output ordering across runs/types, important for reproducibility and diff friendliness.
- **Risks**:
  - Reflection-heavy path has edge-case behavior for nil interface/pointers.
  - Numeric chunk parsing in strings is nuanced; ordering may surprise users in mixed `a2`/`a02`/letters cases.
  - `panic("not a number")` in `numLess` assumes guarded call path stays correct.
- **Study notes**:
  - Validate behavior with mixed key kinds and string keys containing embedded digits.
  - Keep in mind this is ordering policy, not YAML spec requirement.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/writerc.go`

- **Purpose**: Minimal emitter write/flush layer.
- **Important symbols/config**:
  - `yaml_emitter_set_writer_error`: sets `yaml_WRITER_ERROR` and message.
  - `yaml_emitter_flush`: writes pending bytes via `write_handler`, resets `buffer_pos`.
- **Dependencies**: `yaml_emitter_t` and `yaml_write_handler_t` from `yamlh.go`.
- **Integration role**: Final output boundary for `Marshal`/`Encoder`; converts buffered emission into sink writes.
- **Risks**:
  - Panics if `write_handler` unset.
  - Any downstream I/O error is mapped to emitter writer error; caller must surface it correctly.
- **Study notes**:
  - Small but critical for data integrity; inspect alongside emitter buffering/finish paths.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/yaml.go`

- **Purpose**: Public API and high-level orchestration for marshal/unmarshal, streaming `Decoder`/`Encoder`, `Node` model, struct-tag metadata caching, and zero-value logic.
- **Important symbols/config**:
  - API: `Unmarshal`, `Marshal`, `NewDecoder`, `Decoder.Decode`, `NewEncoder`, `Encoder.Encode`, `Encoder.SetIndent`, `Encoder.Close`.
  - Extensibility interfaces: `Unmarshaler`, `Marshaler`, `IsZeroer`.
  - Error funnel: `handleErr`, `yamlError`, `TypeError`.
  - AST model: `Node`, `Kind`, `Style`, `ShortTag`/`LongTag`, `SetString`, `IsZero`.
  - Reflection metadata cache: `getStructInfo`, `structMap`, `fieldMapMutex`, inline/omitempty/flow parsing.
- **Dependencies**:
  - Internal parser/encoder constructors (`newParser*`, `newDecoder`, `newEncoder*`) and resolver/tag helpers.
  - `reflect`, `io`, `sync`, `strings`, `utf8`.
- **Integration role**: Main package façade consumed by Skopeo (and others) for YAML decode/encode; bridges user types <-> internal token/event/node machinery.
- **Risks**:
  - Panic-based internal error flow requires disciplined `defer handleErr`.
  - `getStructInfo` is recursive for inlined structs; duplicate-key and invalid-tag errors are runtime.
  - `isZero` recursively reflects structs and may have cost on large object graphs.
- **Study notes**:
  - For behavior changes, inspect both this file’s policy (tags/omitempty/inline/known fields) and decoder/encoder internals.
  - `Node` comment/position fields are advisory; re-encoding is not text-preserving.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/yamlh.go`

- **Purpose**: Internal type/constant “header” for parser/emitter/token/event/document machinery.
- **Important symbols/config**:
  - Core enums: encodings, breaks, error types, token/event/node/parser/emitter states.
  - Structural types: `yaml_token_t`, `yaml_event_t`, `yaml_node_t`, `yaml_document_t`.
  - Parser internals: `yaml_parser_t` (buffers, marks, scanner state, comment stores, token queues, simple keys, parser stacks).
  - Emitter internals: `yaml_emitter_t` (output buffers, style flags, state stacks, scalar/tag/anchor analysis, comment fields).
  - Tag constants: YAML core tags plus binary/merge/defaults.
- **Dependencies**: `fmt`, `io`; used package-wide as foundational contracts.
- **Integration role**: Shared ABI-like schema for all other `*.go` implementation files in this vendored lib.
- **Risks**:
  - Very stateful structs; small invariant breaks can cascade (scanner/parser/emitter failures).
  - Comment-related fields add extra synchronization burden between scanning and event emission.
- **Study notes**:
  - Treat as canonical field/state reference while reading scanner/parser/emitter code.
  - Stringers for token/state/event are useful for instrumentation and debugging traces.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/yamlprivateh.go`

- **Purpose**: Low-level constants and byte-classification helpers used across reader/scanner/emitter.
- **Important symbols/config**:
  - Buffer sizing constants: `input_raw_buffer_size=512`, `input_buffer_size=1536`, `output_buffer_size=128`, `output_raw_buffer_size=258`, initial stack/queue/string sizes.
  - Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_printable`, `is_break`, `is_blankz`, etc.
  - UTF-8 width: `width(byte)`.
- **Dependencies**: None external; consumed heavily by scanner/reader/emitter internals.
- **Integration role**: Performance-critical primitives; defines lexical classes and buffer strategy assumptions for the entire YAML pipeline.
- **Risks**:
  - Many helpers assume sufficient lookahead (`b[i+1]`, `b[i+2]`); callers must guarantee buffer fill.
  - Small predicate changes can silently alter YAML compliance and tokenization behavior.
  - `is_bom` ignores `i` parameter and checks `b[0..2]`, so correctness depends on call-site discipline.
- **Study notes**:
  - When debugging scanner oddities, verify predicate behavior first.
  - Buffer-size constants affect throughput and update frequency, not just memory usage.

