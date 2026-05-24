# Research: sources/virtualization-containers/containerd/vendor/go.yaml.in/yaml/v2/yamlprivateh.go

Source group: `group-029104-b59cdc559407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/go.yaml.in/yaml/v2/yamlh.go`

- **Purpose**: Core internal type/enum header for the vendored YAML v2 engine. It defines the data model and state machines used by scanner/parser/composer/emitter code.
- **Important symbols/configuration**:
  - Encoding/break/error enums: `yaml_encoding_t`, `yaml_break_t`, `yaml_error_type_t`.
  - Syntax layers: token types (`yaml_token_type_t`), event types (`yaml_event_type_t`), node types (`yaml_node_type_t`), style enums.
  - Main runtime structs: `yaml_parser_t`, `yaml_emitter_t`, `yaml_document_t`, `yaml_node_t`, `yaml_token_t`, `yaml_event_t`.
  - YAML tags/constants: `yaml_*_TAG`, default tag constants.
  - Parser/emitter state machines: `yaml_parser_state_t`, `yaml_emitter_state_t` (+ `String()` helpers for diagnostics).
  - I/O hooks: `yaml_read_handler_t`, `yaml_write_handler_t`.
- **Dependencies**: Standard library `fmt` (stringification/errors) and `io` (reader/writer plumbing); otherwise mostly package-internal wiring.
- **Integration role**: Acts as the contract layer between low-level lexical/syntactic processing and higher-level marshal/unmarshal behavior in the same YAML package.
- **Risks**:
  - Many fields are raw `[]byte`, indexes, and pointers; correctness depends on strict lifecycle and bounds discipline in caller code.
  - Large mutable parser/emitter structs are not concurrency-safe by design.
  - Narrow integer types (`int8` enums/version fields) and manual state handling can hide edge-case bugs if invalid states leak in.
- **Study notes**:
  - Trace the pipeline as **token -> event -> node -> document**.
  - Read parser/emitter state transitions first; they explain most behavior and error contexts.
  - Keep an eye on mark/offset fields for debugging malformed YAML cases.

### `sources/virtualization-containers/containerd/vendor/go.yaml.in/yaml/v2/yamlprivateh.go`

- **Purpose**: Private low-level utility header for byte classification, UTF-8 width checks, BOM/break detection, and internal buffer sizing constants.
- **Important symbols/configuration**:
  - Buffer/queue sizing knobs: `input_raw_buffer_size`, `input_buffer_size`, `output_buffer_size`, `output_raw_buffer_size`, `initial_*_size`.
  - Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_ascii`, `is_printable`, `is_break`, `is_breakz`, `is_spacez`, `is_blankz`, etc.
  - Conversion helpers: `as_digit`, `as_hex`.
  - UTF-8 helper: `width(byte)`.
- **Dependencies**: No imports; pure byte-level helpers meant for hot paths.
- **Integration role**: Shared by scanner/reader/emitter internals to keep lexical checks fast and inlinable; effectively defines parser character semantics.
- **Risks**:
  - Functions assume caller has enough lookahead (`b[i+1]`, `b[i+2]`); misuse can panic on short buffers.
  - `is_bom` ignores `i` and checks `b[0..2]`, so callers must ensure position semantics externally.
  - YAML validity depends heavily on these predicates; subtle changes can create parsing compatibility regressions.
- **Study notes**:
  - Treat these as performance-critical primitives; verify call sites guarantee safe indexing.
  - Compare `is_printable`/break handling against YAML spec rules when diagnosing encoding or newline bugs.
  - Buffer constants are tuning levers; changing them can affect throughput and memory profile.

