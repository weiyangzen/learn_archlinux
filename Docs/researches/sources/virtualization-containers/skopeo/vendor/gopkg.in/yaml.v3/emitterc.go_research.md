# Research: sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/emitterc.go

Source group: `group-037783-7d52412a2a93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/LICENSE`
- Purpose: Defines dual-licensing for vendored `yaml.v3`: MIT for libyaml-ported core files and Apache-2.0 for remaining project files.
- Important symbols/configuration: Explicit file list under MIT (`apic.go`, `emitterc.go`, `parserc.go`, `readerc.go`, `scannerc.go`, `writerc.go`, `yamlh.go`, `yamlprivateh.go`).
- Dependencies: Legal dependency only; ties source files to license obligations.
- Integration role: Governs redistribution/compliance for Skopeo vendor tree.
- Risks: Misclassifying modified files across MIT/Apache buckets can create attribution/compliance gaps.
- Study notes: Track provenance of changes to listed ported files; ensure both license notices are preserved in downstream distributions.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/NOTICE`
- Purpose: Apache-2.0 notice text for Canonical copyright.
- Important symbols/configuration: Standard Apache notice block, no runtime behavior.
- Dependencies: Complements `LICENSE` for Apache-covered files.
- Integration role: Packaging/legal artifact expected in vendored OSS compliance flows.
- Risks: Omitting NOTICE in redistributions may violate Apache notice requirements.
- Study notes: Keep NOTICE bundled with binaries/source releases that include this package.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/README.md`
- Purpose: High-level package behavior, YAML 1.2/1.1 compatibility notes, usage examples.
- Important symbols/configuration: Import path `gopkg.in/yaml.v3`; bool/octal compatibility behavior; no multi-document unmarshal support claim.
- Dependencies: Positions package as libyaml-inspired pure-Go implementation.
- Integration role: Developer-facing contract for expected decode/encode semantics.
- Risks: Consumers may assume strict YAML 1.2 behavior; README explicitly documents compatibility deviations.
- Study notes: Cross-check implementation files (`resolve.go`, `decode.go`, `encode.go`) against documented bool/octal/base-60 behavior.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/apic.go`
- Purpose: Low-level API glue for parser/emitter initialization, I/O handlers, encoding/output settings, and event constructors.
- Important symbols/configuration: `yaml_parser_initialize`, `yaml_parser_set_input_string/reader`, `yaml_emitter_initialize`, `yaml_emitter_set_output_*`, event init helpers (`yaml_*_event_initialize`), one-time-set panics for input/output/encoding.
- Dependencies: `io.Reader`/`io.Writer`; internal structs (`yaml_parser_t`, `yaml_emitter_t`, `yaml_event_t`).
- Integration role: Foundation layer used by higher-level decode/encode logic to interact with event stream machinery.
- Risks: API panics on repeated setter calls; token insertion queue manipulation is performance-sensitive and correctness-critical.
- Study notes: Many C-origin blocks are commented out; active Go path relies on struct zeroing for cleanup rather than manual deallocation.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/decode.go`
- Purpose: Builds AST-like `Node` trees from parser events, then unmarshals nodes into Go values via reflection.
- Important symbols/configuration: `parser` (`parse`, `expect`, `peek`, `fail`, comment/anchor handling), `decoder` (`prepare`, `unmarshal`, `mapping`, `sequence`, `scalar`), alias-protection (`decodeCount`, `aliasCount`, `allowedAliasRatio`), merge key support (`<<`).
- Dependencies: `reflect`, `time`, `encoding.TextUnmarshaler`, base64, resolver (`resolve.go`), struct metadata helpers.
- Integration role: Core YAML-to-Go conversion path used by public unmarshal APIs.
- Risks: Reflection-heavy code paths are complex; alias expansion DoS mitigated but still subtle; map key duplicate checks are O(n²); multiple `failf` paths panic-style through package error handling.
- Study notes: Behavior nuances include legacy bool parsing only when target is typed bool, merge semantics, known-fields/unique-keys enforcement, and comment/position capture in `Node`.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/emitterc.go`
- Purpose: Event-driven YAML emitter state machine and text generation (scalars, mappings, sequences, comments, tags/anchors).
- Important symbols/configuration: `yaml_emitter_emit`, `yaml_emitter_state_machine`, style selection (`yaml_emitter_select_scalar_style`), indentation/line-break config (`best_indent`, `best_width`, `line_break`), comment processors, anchor/tag analyzers.
- Dependencies: Internal emitter/event/token data types; helpers like `width`, `is_*` character classifiers.
- Integration role: Core serializer engine behind `encode.go`; transforms event stream into YAML bytes/writer output.
- Risks: Large state machine is regression-prone; small style/indent/comment logic changes can alter output stability; explicit “Go-port” comments indicate intentional deviations from original C behavior.
- Study notes: Trailing/head/foot comment handling and simple-key heuristics are central for round-tripping readability and may be fragile in edge cases.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/encode.go`
- Purpose: Reflective Go-value to YAML encoding, including `Node` emission and scalar style/tag decisions.
- Important symbols/configuration: `encoder` lifecycle (`init`, `emit`, `finish`), dispatch in `marshal`, struct/map/slice encoding, `isBase60Float`, `isOldBool`, UTF-8/binary handling, `node()` round-trip support with comments/anchors/styles.
- Dependencies: `reflect`, `time`, `encoding.TextMarshaler`, sorting for map keys, emitter API.
- Integration role: Public marshal path, bridging high-level Go values to low-level emitter events.
- Risks: Panic on unsupported kinds/conflicting inline-map keys; output style/tag inference can surprise callers; explicit binary/tag constraints can fail hard on invalid UTF-8/tag combinations.
- Study notes: Deterministic map key sorting helps stable output; flow/block style toggling via field metadata affects readability and compatibility.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/parserc.go`
- Purpose: Token-to-event parser state machine implementing YAML grammar, including flow/block collections and directives.
- Important symbols/configuration: `yaml_parser_state_machine`, node/document/sequence/mapping parse functions, directive processing (`%YAML`, `%TAG`), comment unfolding/splitting (`yaml_parser_unfold_comments`, `yaml_parser_split_stem_comment`), synthetic empty scalar events.
- Dependencies: Scanner/token queue (`peek_token`, `skip_token`), parser marks/stacks, tag directive defaults.
- Integration role: Feeds event stream consumed by higher `decode.go` parser wrapper.
- Risks: Complex state transitions and comment attachment rules are high-risk for edge-case bugs; several inline “Shouldn’t this be …” comments mark potential correctness concerns in marks/end positions.
- Study notes: Tail/stem/head comment pipeline is a key Go-port enhancement; useful focus area for round-trip fidelity testing.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/readerc.go`
- Purpose: Raw input buffering, BOM detection, charset decoding (UTF-8/UTF-16 LE/BE), and YAML character validity enforcement.
- Important symbols/configuration: `yaml_parser_determine_encoding`, `yaml_parser_update_raw_buffer`, `yaml_parser_update_buffer`, reader error setter, BOM constants.
- Dependencies: `io` read handler; parser buffer fields and offset/unread counters.
- Integration role: Normalizes input into internal UTF-8 buffer for scanner/parser stages.
- Risks: Encoding/offset logic is sensitive; malformed multibyte sequences and surrogate handling are security-relevant; EOF padding behavior intentionally diverges from original logic and must stay consistent with parser assumptions.
- Study notes: The Go-port comments highlight bug fixes around guaranteed buffer length at EOF, likely addressing historical panic/out-of-bounds conditions.

## `sources/virtualization-containers/skopeo/vendor/gopkg.in/yaml.v3/resolve.go`
- Purpose: Scalar tag resolution and coercion (`str/bool/int/float/null/timestamp/merge/binary`) plus tag normalization helpers.
- Important symbols/configuration: `resolve()`, `resolveTable`, `resolveMap`, tag constants (`!!str`, `!!int`, etc.), `shortTag`/`longTag`, timestamp parsing formats, base64 encoder for binary output.
- Dependencies: `strconv`, `regexp`, `math`, `time`, `strings`, `encoding/base64`.
- Integration role: Central semantic layer used by decoder/encoder to interpret plain scalars and decide quoting/tagging behavior.
- Risks: YAML type resolution is ambiguity-prone; compatibility paths (old bools, octal variants) may produce surprising coercions; timestamp support is intentionally partial.
- Study notes: Deferred type-assertion logic in `resolve` enforces explicit-tag compatibility; good target for tests around edge literals and backward-compat behavior.

