# Research: sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/yamlprivateh.go

Source group: `group-029310-d588902b3386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/scannerc.go`

- **Purpose:** Implements YAML lexical scanning: converts byte stream into token queue (`yaml_token_t`), including directives, scalars, flow/block structure, anchors/tags, and comment attachment metadata.
- **Important symbols/configuration:** `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`; simple-key machinery (`yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid` with 1024-char/one-line rule); indent/flow controls (`yaml_parser_roll_indent`, `yaml_parser_unroll_indent`, `max_flow_level=10000`, `max_indents=10000`); scalar scanners (`yaml_parser_scan_block_scalar`, `yaml_parser_scan_flow_scalar`, `yaml_parser_scan_plain_scalar`); comment scanners (`yaml_parser_scan_line_comment`, `yaml_parser_scan_comments`).
- **Dependencies:** Relies on parser/token structs and enums in `yamlh.go`, byte classifiers in `yamlprivateh.go`, and other package functions (`yaml_parser_update_buffer`, `yaml_insert_token`, etc.).
- **Integration role:** Core front-end of parse pipeline: reader buffer -> scanner tokens -> parser states/events -> higher-level `Node` decode.
- **Risks:** High-complexity state transitions; many caller-ensured buffer lookahead assumptions; strict/plain-scalar TODO indicates known spec tradeoff; comment reclassification logic is subtle and easy to regress; depth limits can reject deeply nested input.
- **Study notes:** Track `parser.mark`, `indent`, `flow_level`, `simple_key_allowed`, and token queue indices together when debugging; these invariants explain most scanner behavior.

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/sorter.go`

- **Purpose:** Defines deterministic ordering for map keys during YAML marshaling.
- **Important symbols/configuration:** `keyList` (`sort.Interface`); `Less` with pointer/interface unwrapping, numeric/bool normalization (`keyFloat`), same-kind numeric compare (`numLess`), and rune-based “natural-ish” string comparison (digit runs, leading-zero handling).
- **Dependencies:** `reflect`, `unicode`.
- **Integration role:** Used by encoder path to stabilize map output order across runs.
- **Risks:** Cross-kind numeric comparison goes through `float64` first (possible precision edge cases for very large values); string ordering is rune-based but not locale-aware; NaN handling follows Go float comparisons (non-intuitive order behavior possible).
- **Study notes:** If output order looks surprising, inspect mixed-type keys and numeric-looking strings (`"a2"` vs `"a10"` behavior is intentional here).

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/writerc.go`

- **Purpose:** Minimal emitter write layer: sets writer errors and flushes buffered output.
- **Important symbols/configuration:** `yaml_emitter_set_writer_error`; `yaml_emitter_flush` (panics if `write_handler` missing, writes `buffer[:buffer_pos]`, resets `buffer_pos`).
- **Dependencies:** `yaml_emitter_t`/error enums from `yamlh.go`; configured `write_handler`.
- **Integration role:** Final sink step for emitter; all encoded bytes pass through this flush point.
- **Risks:** Missing handler is a hard panic; partial/failed writes are surfaced as `yaml_WRITER_ERROR`.
- **Study notes:** Buffering policy is small (`output_buffer_size` in `yamlprivateh.go`), so flush frequency can matter for throughput.

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/yaml.go`

- **Purpose:** Public API layer for marshal/unmarshal, stream decoder/encoder, `Node` model, and struct-field reflection metadata.
- **Important symbols/configuration:** Interfaces `Unmarshaler`/`Marshaler`; APIs `Unmarshal`, `Marshal`, `NewDecoder`, `NewEncoder`, `Decoder.KnownFields`; panic-to-error bridge (`handleErr`, `yamlError`, `fail/failf`); `Node` (`Kind`, `Style`, tags/comments/position, `ShortTag`, `LongTag`, `SetString`); struct cache (`getStructInfo`, `structMap`, inline/omitempty/flow tag handling).
- **Dependencies:** `reflect`, `io`, `sync`, `utf8`, plus internal parser/decoder/encoder/resolver helpers in same package.
- **Integration role:** Main entry point used by containerd code; orchestrates low-level scanner/parser/emitter internals into Go-facing behavior.
- **Risks:** Tag misuse or duplicate inline keys fails at runtime; non-pointer/non-settable decode targets can fail indirectly; `KnownFields` only applies when using `Decoder`; comment/text round-trip is best-effort, not source-preserving.
- **Study notes:** `Node` is the best place for advanced transformations/comment-aware workflows; `getStructInfo` caching is central for performance and tag semantics consistency.

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/yamlh.go`

- **Purpose:** Internal type/enum definitions for the whole YAML engine (tokens, events, parser/emitter state machines, core structs).
- **Important symbols/configuration:** `yaml_token_type_t`, `yaml_event_type_t`, parser states (`yaml_parser_state_t`), emitter states (`yaml_emitter_state_t`), `yaml_parser_t`, `yaml_emitter_t`, `yaml_token_t`, `yaml_event_t`, low-level node/document structs and YAML tag constants.
- **Dependencies:** `fmt`, `io`.
- **Integration role:** Shared schema/ABI-like layer across scanner, parser, emitter, and high-level API glue.
- **Risks:** Many mutable fields and parallel stacks/queues require strict invariants; bugs often manifest as state mismatches rather than immediate compile-time errors.
- **Study notes:** Use this file as the reference map when reading other files; field names here explain cross-file control/data flow.

## `sources/virtualization-containers/containerd/vendor/gopkg.in/yaml.v3/yamlprivateh.go`

- **Purpose:** Internal constants and hot-path byte classification helpers for scanning/emitting.
- **Important symbols/configuration:** Buffer sizing constants (`input_raw_buffer_size=512`, `input_buffer_size=1536`, `output_buffer_size=128`, etc.); character tests (`is_alpha`, `is_break`, `is_blankz`, `is_printable`, etc.); UTF-8 width helper `width`.
- **Dependencies:** None outside package.
- **Integration role:** Performance-critical primitives used throughout scanner/emitter for lexical decisions and bounds-sensitive parsing.
- **Risks:** Many helpers assume caller already ensured sufficient lookahead (`b[i+1]`, `b[i+2]` accesses); misuse can panic. `is_bom` ignores its `i` parameter and checks `b[0..2]`, so correctness depends on call-site usage pattern.
- **Study notes:** When debugging tokenization oddities, verify these predicates first; tiny predicate differences can cascade into major parse behavior changes.

