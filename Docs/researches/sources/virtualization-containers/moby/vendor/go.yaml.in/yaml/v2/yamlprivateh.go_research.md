# Research: sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v2/yamlprivateh.go

Source group: `group-034230-fec765882bf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v2/yamlh.go`

**Purpose**
Defines the internal data model and state machines for the YAML engine (scanner/parser/composer/emitter) in vendored `go-yaml` v2. It is the central “header” for tokens, events, nodes, documents, parser/emitter structs, and error/state enums.

**Important symbols/config**
- Core enums: `yaml_encoding_t`, `yaml_break_t`, `yaml_error_type_t`.
- Syntax model: `yaml_token_type_t` + `yaml_token_t`, `yaml_event_type_t` + `yaml_event_t`.
- AST/document model: `yaml_node_t`, `yaml_document_t`, tag constants like `yaml_STR_TAG`, `yaml_SEQ_TAG`, `yaml_MAP_TAG`.
- Parser state machine: `yaml_parser_state_t` constants (`yaml_PARSE_*`) and `String()`.
- Emitter state machine: `yaml_emitter_state_t` constants (`yaml_EMIT_*`).
- Engine internals: `yaml_parser_t` and `yaml_emitter_t` carry buffers, queues/stacks, marks, context flags, aliases/anchors, and IO handlers (`yaml_read_handler_t`, `yaml_write_handler_t`).

**Dependencies**
- Standard library only: `fmt` (stringifying unknown events), `io` (reader/writer abstractions).
- Tight coupling to other package files that implement scanner/parser/emitter logic against these structs and constants.

**Integration role**
- Shared contract for all internal pipeline stages:
  input bytes -> tokens -> events -> nodes/documents -> emitted bytes.
- Provides the canonical state and metadata fields consumed/mutated across the package.

**Risks**
- Many fields are mutable shared internals; invariants are enforced procedurally, not by types.
- Manual queue/stack indices and mark bookkeeping can create subtle off-by-one/state bugs.
- `int8`/small enum types and mixed style casting (`yaml_style_t` -> scalar/sequence/mapping) require discipline.
- Vendor drift risk: local edits can diverge from upstream `go-yaml`/libyaml behavior.

**Study notes**
- Read this file first, then trace scanner/parser/emitter files to see where each `*_STATE` transition occurs.
- Build a small map of token->event->node transformations using the structs here.
- Track how `problem/context/mark` are set in failure paths for debugging parse errors.

---

## `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v2/yamlprivateh.go`

**Purpose**
Provides low-level internal constants and byte-classification helpers used by scanning/reading/emitting hot paths.

**Important symbols/config**
- Buffer/stack sizing constants:
  - `input_raw_buffer_size = 512`
  - `input_buffer_size = input_raw_buffer_size * 3`
  - `output_buffer_size = 128`
  - `output_raw_buffer_size = output_buffer_size*2 + 2`
  - `initial_stack_size`, `initial_queue_size`, `initial_string_size` = `16`
- Character predicates: `is_alpha`, `is_digit`, `is_hex`, `is_ascii`, `is_printable`, `is_break`, `is_blankz`, etc.
- Value decoders: `as_digit`, `as_hex`.
- UTF-8 width helper: `width(byte) int`.

**Dependencies**
- No imports; pure byte-level utility layer.
- Called by scanner/reader/emitter internals elsewhere in the package.

**Integration role**
- Performance-focused lexical substrate for YAML tokenization and escaping rules.
- Encodes YAML-relevant character classes (BOM, line breaks incl. NEL/LS/PS, printable ranges).

**Risks**
- Helpers assume caller ensures enough lookahead (`b[i+1]`, `b[i+2]`); misuse can panic on short buffers.
- Some functions include inlined duplicated logic for speed (`is_breakz`, `is_spacez`, `is_blankz`), increasing maintenance risk.
- `is_bom` ignores `i` parameter and checks `b[0:3]`; safe only if call sites honor that contract.

**Study notes**
- Verify all call sites guard bounds before multi-byte checks.
- Compare these predicates with YAML spec character classes when debugging odd parse/emit edge cases.
- Treat this file as hot-path code: readability tradeoffs were likely made for inlining/performance.

