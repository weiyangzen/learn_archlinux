# Research: sources/virtualization-containers/buildah/vendor/gopkg.in/yaml.v3/yamlprivateh.go

Source group: `group-028255-ccee98a7fd71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `scannerc.go`
**Purpose**
- Implements the YAML scanner: converts buffered input bytes into a token stream (`yaml_token_t`) used by the parser, including directives, document markers, collections, scalars, anchors/tags, and comment attachment metadata.

**Important symbols/configuration**
- Core entry points: `yaml_parser_scan`, `yaml_parser_fetch_more_tokens`, `yaml_parser_fetch_next_token`.
- Buffer/navigation helpers: `cache`, `skip`, `skip_line`, `read`, `read_line`.
- State control: simple-key machinery (`yaml_parser_save_simple_key`, `yaml_parser_remove_simple_key`, `yaml_simple_key_is_valid`), flow/indent management (`yaml_parser_increase_flow_level`, `yaml_parser_decrease_flow_level`, `yaml_parser_roll_indent`, `yaml_parser_unroll_indent`).
- Hard limits: `max_flow_level = 10000`, `max_indents = 10000`, simple-key lookahead window `1024` chars, version number length `max_number_length = 2`.
- Scalar/tag scanners: block, flow-quoted, plain, tag URI and URI-escapes.
- Error path: `yaml_parser_set_scanner_error` and tag-specific wrapper.

**Dependencies**
- Uses parser/token/comment structs and enums from `yamlh.go`.
- Uses low-level character predicates and UTF-8 width helpers from `yamlprivateh.go`.
- Calls many sibling scanner/parser helpers defined elsewhere (`yaml_parser_update_buffer`, `yaml_insert_token`, etc.).
- Uses `bytes` and `fmt`.

**Integration role**
- Sits between reader/buffer decoding and parser state machine.
- Produces both syntax tokens and comment association metadata, directly impacting `Node` comments and event generation quality.

**Risks**
- High complexity and many edge-case branches (indentation, simple keys, comment repositioning).
- Several panic paths (`read` invalid width) and strict scanner errors may break on malformed or unusual YAML.
- Comment folding/relocation logic is subtle and likely regression-prone.
- Restrictive plain-scalar start logic is acknowledged in TODO as stricter than spec in places.

**Study notes**
- Treat this as the critical correctness hotspot for YAML compatibility.
- If debugging parse/comment anomalies, trace token queue mutations + `simple_keys_by_tok` + `parser.mark`.
- Depth/indent guards are explicit anti-DoS controls worth preserving.

---

## `sorter.go`
**Purpose**
- Defines deterministic ordering for map keys during marshaling via `sort.Interface` (`keyList`), including mixed-type handling.

**Important symbols/configuration**
- `keyList.Less`:
  - Dereferences interface/pointer keys.
  - Numeric/bool keys compared via `keyFloat` and `numLess`.
  - Non-string kinds ordered by `reflect.Kind`.
  - String keys use rune-wise comparison with digit-aware logic (natural-ish numeric segment ordering, handling leading zeros).
- Helpers: `keyFloat`, `numLess`.

**Dependencies**
- `reflect` for dynamic kind/value inspection.
- `unicode` for rune/digit/letter classification.

**Integration role**
- Used by encoder-side map handling to provide stable output ordering, improving reproducibility of YAML output.

**Risks**
- String numeric comparison is custom and nontrivial; edge cases with mixed scripts or unusual digits may be surprising.
- `numLess` panics if called with unsupported kind (guarded by caller expectations).

**Study notes**
- Useful file for understanding why emitted map order appears “natural” but not purely lexicographic.
- Changes here affect snapshot tests and config diff stability.

---

## `writerc.go`
**Purpose**
- Minimal writer layer for emitter output buffering and flush.

**Important symbols/configuration**
- `yaml_emitter_set_writer_error`: sets writer error state.
- `yaml_emitter_flush`:
  - Requires non-nil `write_handler` (panics otherwise).
  - Writes `buffer[:buffer_pos]`, translates handler error into YAML writer error, resets `buffer_pos` on success.

**Dependencies**
- `yaml_emitter_t` and error enums from `yamlh.go`.
- External write callback (`yaml_write_handler_t`).

**Integration role**
- Final sink boundary between YAML emitter internals and destination stream/byte slice.

**Risks**
- Panic if emitter not properly initialized with handler.
- Error messaging collapses writer failures into string form; root-cause detail depends on callback error quality.

**Study notes**
- Small but critical for I/O reliability; good place to instrument output failures.

---

## `yaml.go`
**Purpose**
- Public API layer for YAML v3: marshal/unmarshal, streaming encoder/decoder, `Node` model, tag/style kinds, struct-tag introspection/cache, zero-value logic.

**Important symbols/configuration**
- Public interfaces: `Unmarshaler`, `Marshaler`, `IsZeroer`.
- API entry points: `Unmarshal`, `Marshal`, `NewDecoder`/`Decode`, `NewEncoder`/`Encode`/`Close`, `Node.Encode`/`Node.Decode`.
- Error model: panic-to-error bridge via `handleErr`, internal `fail/failf`, user-facing `TypeError`.
- AST-like type: `Node` with `Kind`, `Style`, `Tag`, `Value`, anchors/aliases, comments, position.
- Tag resolution helpers: `ShortTag`, `LongTag`, `indicatedString`, `SetString`.
- Struct metadata cache:
  - `getStructInfo`, `structMap`, `fieldMapMutex`.
  - Supports `yaml` tags with `omitempty`, `flow`, `inline`.
  - Duplicate key detection and inline map/struct constraints.
- Zero checks: `isZero` respects `IsZeroer`.

**Dependencies**
- Internal parser/encoder constructors and decode/encode engines (`newParser`, `newDecoder`, `newEncoder`, etc.) defined elsewhere in package.
- Standard libs: `errors`, `fmt`, `io`, `reflect`, `strings`, `sync`, `utf8`.

**Integration role**
- Main integration surface consumed by Buildah/vendor callers.
- Bridges reflective Go values and YAML internal token/event/node machinery.

**Risks**
- Reflection-heavy paths can panic if invariants are violated; recovered via `handleErr` only for `yamlError`.
- `structMap` is process-global cache; safe via mutex but lifetime is unbounded.
- `inline` handling is strict; mis-tagged structs/maps fail at runtime.
- Partial unmarshal behavior (`TypeError`) can mask incomplete decoding if callers ignore returned error.

**Study notes**
- Start here for package behavior contracts.
- For field/tag issues, trace `getStructInfo`; for custom scalar typing, inspect `Node.ShortTag` + resolver interaction.

---

## `yamlh.go`
**Purpose**
- Internal “header” definitions: core enums, structs, parser/emitter state machines, token/event/document/node internals, handler function types.

**Important symbols/configuration**
- Core enums: encodings, breaks, error types, token/event/node/parser/emitter states.
- Core structs:
  - Scanner/parser: `yaml_parser_t`, `yaml_simple_key_t`, `yaml_comment_t`, `yaml_alias_data_t`.
  - Token/event transport: `yaml_token_t`, `yaml_event_t`.
  - Representation: `yaml_node_t`, `yaml_document_t`.
  - Emitter: `yaml_emitter_t`.
- Tag constants (`yaml_*_TAG`) and defaults.
- Debug stringers for token/event/parser state.

**Dependencies**
- Uses `fmt` and `io`.
- Referenced pervasively by scanner/parser/emitter/read/write files.

**Integration role**
- Shared schema that all other package files depend on; effectively package ABI inside vendor copy.

**Risks**
- Broad mutable state in parser/emitter structs increases coupling and maintenance difficulty.
- Comments support adds more fields and transitions, raising correctness burden.
- Inconsistent or stale enum/string mappings could hurt diagnostics.

**Study notes**
- Essential map of the entire engine architecture.
- Use as glossary when reading scanner/parser/emitter code paths.

---

## `yamlprivateh.go`
**Purpose**
- Private low-level constants and byte-classification helpers for scanner/emitter performance-critical paths.

**Important symbols/configuration**
- Buffer sizing constants:
  - `input_raw_buffer_size = 512`, `input_buffer_size = 1536`.
  - `output_buffer_size = 128`, `output_raw_buffer_size = 258`.
  - Initial stack/queue/string sizes all `16`.
- Byte predicates/parsers:
  - Character classes (`is_alpha`, `is_digit`, `is_hex`, etc.).
  - YAML whitespace/break/NUL combos (`is_break`, `is_breakz`, `is_blankz`, etc.).
  - UTF-8 utility `width`.
  - Printable/BOM detection (`is_printable`, `is_bom`).

**Dependencies**
- Consumed by scanner/reader/emitter internals (not public API).

**Integration role**
- Hot-path primitives enabling fast byte-wise scanning and minimal allocations.

**Risks**
- Some helpers assume sufficient lookahead (`b[i+1]`, `b[i+2]`); correctness depends on callers ensuring buffer size first.
- `is_bom` ignores `i` parameter and checks `b[0..2]`, so callers must use it only at buffer start.
- Tiny constant changes can shift performance and edge-case behavior across the entire parser/emitter.

**Study notes**
- Verify buffer-precondition discipline before reusing predicates.
- Good starting point for performance tuning and boundary-safety audits.

