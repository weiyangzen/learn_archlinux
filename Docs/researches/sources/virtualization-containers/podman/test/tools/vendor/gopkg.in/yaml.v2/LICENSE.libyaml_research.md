# Research: sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/LICENSE.libyaml

Source group: `group-035096-21b7e0d54e7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/.travis.yml`
- **Purpose:** Legacy CI matrix for `gopkg.in/yaml.v2`.
- **Important config:** Tests Go `1.4.x` through `1.14.x` plus `tip`; `go_import_path: gopkg.in/yaml.v2`.
- **Dependencies:** Travis CI + Go toolchain versions.
- **Integration role:** Historical compatibility signal for this vendored version.
- **Risks:** Stale CI target list; not representative of modern Go behavior.
- **Study notes:** Treat as provenance metadata, not active repo CI.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/LICENSE`
- **Purpose:** Primary Apache-2.0 license text for package.
- **Important terms:** Redistribution conditions, NOTICE handling, patent grant/termination.
- **Dependencies:** Legal dependency for downstream redistribution/compliance.
- **Integration role:** Governs use of vendored source in Podman tooling.
- **Risks:** Compliance gaps if NOTICE/license propagation is missed.
- **Study notes:** Keep with source and include in attribution pipelines.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/LICENSE.libyaml`
- **Purpose:** Separate license for files ported from libyaml C code.
- **Important symbols/files:** Applies to `apic.go`, `emitterc.go`, `parserc.go`, `readerc.go`, `scannerc.go`, `writerc.go`, `yamlh.go`, `yamlprivateh.go`.
- **Dependencies:** Mixed-license situation (Apache-2.0 + libyaml permissive terms).
- **Integration role:** Clarifies dual-origin code ownership.
- **Risks:** Missing this file in redistribution can create legal issues.
- **Study notes:** Track file-level license provenance when pruning/vendor-updating.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/NOTICE`
- **Purpose:** Apache NOTICE attribution for Canonical.
- **Important content:** Copyright notice and Apache 2.0 reference.
- **Dependencies:** Complements `LICENSE` under Apache requirements.
- **Integration role:** Attribution artifact for distribution bundles.
- **Risks:** Omission in packaged artifacts may violate terms.
- **Study notes:** Ensure NOTICE inclusion in binary/source release process.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/README.md`
- **Purpose:** High-level package capabilities, compatibility, and usage.
- **Important points:** YAML 1.1/1.2 support, anchors/tags/merge support, no multi-doc unmarshal, no base-60 float support.
- **Dependencies:** Documents import path `gopkg.in/yaml.v2`.
- **Integration role:** Developer-facing behavior contract for this vendor snapshot.
- **Risks:** README may drift from actual vendored behavior/version.
- **Study notes:** Cross-check behavioral claims with `decode.go`/`resolve.go`.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/apic.go`
- **Purpose:** Low-level parser/emitter setup, I/O handlers, event constructors.
- **Important symbols:** `yaml_parser_initialize`, `yaml_parser_set_input_*`, `yaml_emitter_initialize`, `yaml_emitter_set_output_*`, event init helpers.
- **Dependencies:** `io.Reader`/`io.Writer`; internal structs (`yaml_parser_t`, `yaml_emitter_t`, `yaml_event_t`).
- **Integration role:** Bridge layer between public marshal/unmarshal flow and libyaml-style engine.
- **Risks:** Panic-on-misuse APIs (set input/output/encoding only once), global `disableLineWrapping`.
- **Study notes:** Many C-origin blocks are commented out; active logic is lean wrappers plus event construction.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/decode.go`
- **Purpose:** Event-tree parser + reflection-based YAML-to-Go decoder.
- **Important symbols:** `node`, `parser.parse`, `decoder.unmarshal`, `prepare`, `mappingStruct`, `merge`, alias ratio guards.
- **Dependencies:** `reflect`, `time`, `encoding.TextUnmarshaler`, base64, resolver (`resolve`).
- **Integration role:** Core of `Unmarshal`, `UnmarshalStrict`, and stream `Decoder.Decode`.
- **Risks:** Complex reflection paths; strict mode duplicate/missing-field failures; alias expansion DoS protection thresholds could reject edge documents.
- **Study notes:** Key security logic is `aliasCount/decodeCount` ratio; map key validation rejects map/slice keys.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/emitterc.go`
- **Purpose:** YAML emission state machine and scalar/style analysis.
- **Important symbols:** `yaml_emitter_emit`, `yaml_emitter_state_machine`, `yaml_emitter_select_scalar_style`, `yaml_emitter_analyze_scalar`.
- **Dependencies:** Internal emitter buffers/state, tag directives, formatting helpers in same package.
- **Integration role:** Converts marshal events into textual YAML output.
- **Risks:** State-machine complexity; subtle formatting regressions; comments note port uncertainties (e.g., empty-document check stub).
- **Study notes:** Flow/block mode selection and simple-key checks are central for output shape and validity.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/encode.go`
- **Purpose:** Reflection-based Go-to-YAML encoder building event stream.
- **Important symbols:** `encoder.marshal`, `mapv/structv/slicev`, `stringv`, `emitScalar`, `jsonNumber` handling.
- **Dependencies:** `reflect`, `time`, `encoding.TextMarshaler`, sorter (`keyList`), resolver helpers (base60 detection).
- **Integration role:** Core of `Marshal` and stream `Encoder.Encode`.
- **Risks:** Panics on unsupported types/conflicting inline keys; tag/style decisions may surprise callers.
- **Study notes:** Preserves deterministic map output by sorted keys; special-cases `time.Time` and `time.Duration`.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/parserc.go`
- **Purpose:** Token-to-event recursive-descent parser implementing YAML grammar.
- **Important symbols:** `yaml_parser_state_machine`, `yaml_parser_parse_*` family, `yaml_parser_process_directives`.
- **Dependencies:** Scanner token queue, tag directives, parser state stacks.
- **Integration role:** Middle layer between scanner and high-level decode tree builder.
- **Risks:** Many state transitions and implicit-empty-scalar insertions; potential edge-case bugs around marks/end positions (noted comments).
- **Study notes:** Good file for understanding grammar mapping to events before reflection decode.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/readerc.go`
- **Purpose:** Raw byte ingestion, BOM/encoding detection, UTF decoding, and normalized internal buffer fill.
- **Important symbols:** `yaml_parser_determine_encoding`, `yaml_parser_update_raw_buffer`, `yaml_parser_update_buffer`.
- **Dependencies:** `io` read handler callbacks set in `apic.go`; parser buffer state fields.
- **Integration role:** Entry path for all YAML input correctness and error reporting.
- **Risks:** Encoding/EOF corner cases are delicate; comments indicate historical bugs and defensive fixes.
- **Study notes:** This layer enforces Unicode validity and allowed codepoint ranges early.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/resolve.go`
- **Purpose:** Scalar tag resolution (`str/bool/int/float/null/timestamp/merge`) and base64 helpers.
- **Important symbols:** `resolve`, `resolveTable`, `resolveMap`, `parseTimestamp`, `encodeBase64`.
- **Dependencies:** `strconv`, `regexp`, `time`, `math`, `base64`.
- **Integration role:** Shared by decoder and indirectly encoder style/tag decisions.
- **Risks:** YAML 1.1 implicit typing surprises; timestamp format subset (not full spec); behavior-sensitive for compatibility.
- **Study notes:** Explicit tag constraints enforced via deferred compatibility check in `resolve`.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/scannerc.go`
- **Purpose:** Lexical scanner converting character stream into YAML tokens.
- **Important symbols:** `yaml_parser_fetch_next_token`, simple-key machinery, flow/indent stack control, scalar scanners.
- **Dependencies:** Reader buffer primitives, parser token queues, mark/indent/flow state.
- **Integration role:** First syntactic phase before parser events; determines token boundaries and many syntax errors.
- **Risks:** Highest complexity; indentation/simple-key logic is error-prone; depth limits (`max_flow_level`, `max_indents`) can reject extreme docs.
- **Study notes:** Intro comments are a detailed design guide; useful for debugging parse failures.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/sorter.go`
- **Purpose:** Deterministic ordering for map keys during encoding.
- **Important symbols:** `keyList.Less`, `keyFloat`, `numLess`.
- **Dependencies:** `reflect`, `unicode`.
- **Integration role:** Used by encoder for stable YAML output.
- **Risks:** Cross-type ordering semantics are custom and non-obvious; numeric-like string comparison has nuanced behavior.
- **Study notes:** Supports human-friendly mixed alnum sorting for strings and normalized numeric comparison across numeric kinds.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/writerc.go`
- **Purpose:** Output buffer flush and writer error propagation.
- **Important symbols:** `yaml_emitter_flush`, `yaml_emitter_set_writer_error`.
- **Dependencies:** Emitter `write_handler` set by output target configuration.
- **Integration role:** Final sink path for emitted YAML bytes.
- **Risks:** Panic if write handler unset; errors surfaced through emitter problem state.
- **Study notes:** Minimal but critical reliability boundary for stream encoding.

### `sources/virtualization-containers/podman/test/tools/vendor/gopkg.in/yaml.v2/yaml.go`
- **Purpose:** Public API surface (`Marshal/Unmarshal`, stream encoder/decoder), error model, struct tag metadata cache.
- **Important symbols:** `Unmarshal`, `UnmarshalStrict`, `Marshal`, `Decoder`, `Encoder`, `TypeError`, `getStructInfo`, `isZero`, `FutureLineWrap`.
- **Dependencies:** Internal parser/decoder/encoder pipeline, reflection, sync map cache.
- **Integration role:** Main entrypoint consumed by vendored callers in Podman test tools.
- **Risks:** Reflection panics converted via panic/recover wrappers; inline-tag conflicts fail at runtime; global line-wrap toggle affects process-wide behavior.
- **Study notes:** `getStructInfo` defines yaml tag semantics (`omitempty`, `flow`, `inline`) and duplicate-key checks; important for compatibility audits.

