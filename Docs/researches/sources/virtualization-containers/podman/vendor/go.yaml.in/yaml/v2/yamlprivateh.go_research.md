# Research: sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v2/yamlprivateh.go

Source group: `group-035787-9e108d777e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v2/yamlh.go`

- **Purpose:** Central internal header-equivalent for `go.yaml.in/yaml/v2`; defines the core data model and state machines used by scanner, parser, composer, and emitter.
- **Important symbols/configuration:**
  - Directive/types: `yaml_version_directive_t`, `yaml_tag_directive_t`, `yaml_mark_t`.
  - Enums for protocol/runtime behavior: `yaml_encoding_t`, `yaml_break_t`, `yaml_error_type_t`.
  - Syntax layers:
    - Token layer: `yaml_token_type_t`, `yaml_token_t`.
    - Event layer: `yaml_event_type_t`, `yaml_event_t`.
    - Node/document layer: `yaml_node_t`, `yaml_document_t`, standard tag constants (`yaml_STR_TAG`, `yaml_SEQ_TAG`, etc.).
  - State machines: `yaml_parser_state_t` and `yaml_emitter_state_t` with explicit constants for each parse/emit phase.
  - Engine structs: `yaml_parser_t` and `yaml_emitter_t` aggregate buffers, queues/stacks, state, error context, and current document.
- **Dependencies:** Only `fmt` (stringification helpers) and `io` (`io.Reader`/`io.Writer` integration and handler signatures).
- **Integration role:** Acts as the shared contract across the package’s implementation files; other files depend on these exact field layouts and enum values to move data from bytes -> tokens -> events -> node graph -> serialized output.
- **Risks:**
  - Many fields are valid only for specific token/event/node kinds; misuse can silently create invalid states.
  - Large mutable parser/emitter structs are not concurrency-safe.
  - Vendored internal API is tightly coupled; upstream divergence can cause subtle behavior drift.
- **Study notes:** Best read flow is `yaml_parser_t` + parser states, then token/event structs, then `yaml_emitter_t` + emitter states to understand end-to-end YAML lifecycle.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.yaml.in/yaml/v2/yamlprivateh.go`

- **Purpose:** Private low-level constants and byte-classification helpers used by scanning/reading/emitting hot paths.
- **Important symbols/configuration:**
  - Buffer/stack sizing knobs: `input_raw_buffer_size`, `input_buffer_size`, `output_buffer_size`, `output_raw_buffer_size`, `initial_stack_size`, `initial_queue_size`, `initial_string_size`.
  - Character predicates/converters: `is_alpha`, `is_digit`, `as_digit`, `is_hex`, `as_hex`, `is_ascii`.
  - YAML lexical checks: `is_printable`, `is_bom`, `is_break`, `is_breakz`, `is_spacez`, `is_blankz`, `is_crlf`.
  - UTF-8 width helper: `width`.
- **Dependencies:** No imports; pure byte-level helpers.
- **Integration role:** Provides performance-oriented primitives likely called repeatedly by scanner/reader logic to tokenize safely and classify YAML whitespace, breaks, BOM, and printable ranges.
- **Risks:**
  - Several helpers access `b[i+1]`/`b[i+2]` without local bounds checks; correctness depends on caller invariants and buffered lookahead.
  - `is_bom(b, i)` ignores `i` and always checks `b[0:3]`; easy to misuse if caller assumes offset semantics.
  - `width` infers UTF-8 sequence length from leading byte only; continuation-byte validity must be enforced elsewhere.
- **Study notes:** Verify call sites in scanner/reader files for bounds guarantees before each helper call; unicode and line-break handling (`NEL`, `LS`, `PS`) are key places for parser edge-case tests.

