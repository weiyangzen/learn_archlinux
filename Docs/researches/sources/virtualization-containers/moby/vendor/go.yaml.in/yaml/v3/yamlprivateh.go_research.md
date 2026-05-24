# Research: sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/yamlprivateh.go

Source group: `group-034232-7454222d249e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/scannerc.go`
- **Purpose:** Core YAML scanner/tokenizer; converts buffered bytes in `yaml_parser_t` into `yaml_token_t` stream, including directives, scalars, collection markers, anchors/tags, and comment attachment metadata.
- **Important symbols/configuration:** `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`, simple-key lifecycle (`yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`), indent lifecycle (`yaml_parser_roll_indent`, `yaml_parser_unroll_indent`), scalar scanners (`yaml_parser_scan_block_scalar`, `yaml_parser_scan_flow_scalar`, `yaml_parser_scan_plain_scalar`), limits `max_flow_level`, `max_indents`, `max_number_length`.
- **Dependencies:** Heavy use of `yaml_parser_t`/`yaml_token_t` from `yamlh.go`; byte helpers like `is_blankz`, `is_break`, `width` from `yamlprivateh.go`; relies on other scanner/parser helpers not shown (`yaml_parser_update_buffer`, `yaml_insert_token`, etc.).
- **Integration role:** Sits between reader buffering and parser state machine; parser correctness depends on scanner’s token order, implicit KEY insertion, indentation token synthesis, and comment positioning.
- **Risks:** High state complexity and many coupled flags (`flow_level`, `indent`, `simple_key_allowed`, `newlines`); heuristic comment relocation can mis-associate comments in edge cases; deliberate depth guards can reject very deep docs; `read` can panic on invalid UTF-8 width; TODOs indicate known spec/logic rough edges (plain scalar start and tag URI character logic).
- **Study notes:** Trace one full path for each token class via `yaml_parser_fetch_next_token`; focus on implicit key insertion in `yaml_parser_fetch_value`; validate indentation/comment interplay in `yaml_parser_unroll_indent` and `yaml_parser_scan_comments`.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/sorter.go`
- **Purpose:** Defines deterministic ordering for map keys via `sort.Interface` implementation (`keyList`) during YAML emission.
- **Important symbols/configuration:** `keyList.Less`, numeric coercion helper `keyFloat`, same-kind comparator `numLess`; string comparison includes natural-ish digit-aware behavior and letter/non-letter precedence.
- **Dependencies:** `reflect` for runtime kind inspection/dereference, `unicode` for rune classification.
- **Integration role:** Stabilizes map output order so marshaled YAML is repeatable and human-diff friendly.
- **Risks:** Mixed numeric kinds compare via `float64` first, which can lose precision for large integers; ordering across differing non-string kinds is by `reflect.Kind` ordinal (implementation detail, not semantic value order); pointer/interface nil handling depends on dereference loop behavior.
- **Study notes:** Add/inspect tests for large uint/int boundaries, mixed-type keys, and string cases like `a2` vs `a10`, leading zeros, and punctuation boundaries.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/writerc.go`
- **Purpose:** Minimal emitter write backend: error setter plus output buffer flush.
- **Important symbols/configuration:** `yaml_emitter_set_writer_error`, `yaml_emitter_flush`; flush writes `emitter.buffer[:buffer_pos]` via `write_handler`.
- **Dependencies:** `yaml_emitter_t` and `yaml_write_handler_t` from `yamlh.go`.
- **Integration role:** Final hop from emitter formatting logic to user-provided writer/output sink.
- **Risks:** Panics if `write_handler` is unset; assumes handler either writes full chunk or returns error (no partial-write protocol here); error string is generalized to `"write error: ..."` without richer context.
- **Study notes:** Confirm write handler implementations honor whole-buffer contract and that higher layers flush at document/stream boundaries.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/yaml.go`
- **Purpose:** Public API surface and high-level data model: marshal/unmarshal entry points, streaming `Decoder`/`Encoder`, `Node` API, type/tag handling, struct field metadata cache, zero-value logic.
- **Important symbols/configuration:** Interfaces `Unmarshaler`/`Marshaler`/`IsZeroer`; APIs `Unmarshal`, `Marshal`, `NewDecoder`, `Decoder.Decode`, `KnownFields`, `NewEncoder`, `Encoder.Encode`, `SetIndent`, `CompactSeqIndent`; panic/recover error channel (`handleErr`, `fail`, `TypeError`); `Node` (`Kind`, `Style`, comments, tags, `ShortTag`, `LongTag`, `SetString`); struct cache `getStructInfo` with `,omitempty`, `,flow`, `,inline`.
- **Dependencies:** `io`, `reflect`, `strings`, `sync`, `utf8`, `errors`, `fmt`; internal parser/encoder/resolve helpers defined elsewhere in package.
- **Integration role:** Orchestrates full pipeline from bytes/reader to typed Go values and back, while exposing AST-like `Node` for advanced control.
- **Risks:** Panic-based control flow means non-`yamlError` panics escape; global `structMap` cache grows with distinct reflected struct types; inline-field conflict logic can fail at runtime for duplicate keys; comments/format are intentionally not round-tripped exactly when re-encoding `Node`.
- **Study notes:** Track where `knownFields` is enforced in decoder internals; inspect `getStructInfo` recursion and inline unmarshaler path; verify tag resolution behavior via `Node.ShortTag` for ambiguous scalar text.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/yamlh.go`
- **Purpose:** Internal foundational type/enum definitions (libyaml-style “header”) for parser, scanner, composer, emitter, events, tokens, nodes, and handlers.
- **Important symbols/configuration:** Enums for encoding/break/error/token/event/parser/emitter states; core structs `yaml_parser_t`, `yaml_emitter_t`, `yaml_token_t`, `yaml_event_t`, `yaml_document_t`, `yaml_node_t`; comment transport fields (`head_comment`, `line_comment`, `foot_comment`, `tail_comment`); handler types `yaml_read_handler_t`, `yaml_write_handler_t`.
- **Dependencies:** `fmt` (stringers), `io` (reader/writer fields).
- **Integration role:** Shared contract across scanner/parser/emitter files; all runtime state mutations happen through these structs.
- **Risks:** Large mutable state objects with many invariants and cross-field coupling; subtle regressions possible when adding fields/states; int-based positions/counters rely on consistent updates everywhere.
- **Study notes:** Build a state-transition map from token scan to parse event to emit state; pay special attention to comment fields and the extra `yaml_TAIL_COMMENT_EVENT` extension.

### `sources/virtualization-containers/moby/vendor/go.yaml.in/yaml/v3/yamlprivateh.go`
- **Purpose:** Low-level constants and hot-path byte classification helpers for scanner/reader/emitter internals.
- **Important symbols/configuration:** Buffer sizing constants (`input_raw_buffer_size`, `input_buffer_size`, `output_buffer_size`, etc.); char predicates (`is_alpha`, `is_breakz`, `is_blankz`, etc.); `width` UTF-8 leading-byte width decoder.
- **Dependencies:** None beyond built-ins.
- **Integration role:** Performance-critical primitives used throughout scanning and encoding logic to avoid heavy rune-level operations.
- **Risks:** Multi-byte predicates index ahead (`i+1`, `i+2`) and require callers to guarantee sufficient buffered lookahead; correctness depends on strict caller discipline with `yaml_parser_update_buffer`; helper semantics are byte-oriented, so misuse can cause boundary bugs.
- **Study notes:** When auditing scanner bugs, first verify lookahead preconditions before each helper call; confirm any changes preserve inlining/perf assumptions noted in comments (e.g., `width`).

