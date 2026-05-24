# Research: sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/emitterc.go

Source group: `group-036034-6adfbb765d23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/LICENSE`
- **Purpose:** Declares dual licensing for `yaml.v3`: MIT for libyaml-ported low-level files and Apache-2.0 for the rest.
- **Important symbols/configuration:** Explicit MIT-covered file list (`apic.go`, `emitterc.go`, `parserc.go`, `readerc.go`, `scannerc.go`, `writerc.go`, `yamlh.go`, `yamlprivateh.go`).
- **Dependencies:** Legal dependency for downstream redistribution and NOTICE handling.
- **Integration role:** Governs how Podman’s vendored dependency can be redistributed in source/binary artifacts.
- **Risks:** Compliance risk if license texts/copyright notices are dropped during repackaging.
- **Study notes:** Track which files are MIT-origin when doing provenance or relicensing analysis.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/NOTICE`
- **Purpose:** Apache-2.0 notice attribution for Canonical.
- **Important symbols/configuration:** Standard Apache notice block, no code-level behavior.
- **Dependencies:** Complements Apache-licensed portions of the package.
- **Integration role:** Needed for policy-compliant third-party notices in Podman distributions.
- **Risks:** Packaging pipelines may omit NOTICE even when required by enterprise policy.
- **Study notes:** Pair with `LICENSE` to produce accurate SBOM/license reports.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/README.md`
- **Purpose:** High-level behavior contract for YAML v3 API and compatibility expectations.
- **Important symbols/configuration:** `gopkg.in/yaml.v3` import path; YAML 1.2 support with selected YAML 1.1 compatibility (old bool tokens, octal handling); explicit non-support of base-60 floats.
- **Dependencies:** Public API (`Marshal`, `Unmarshal`) and Go reflection semantics.
- **Integration role:** Defines how callers in Podman should expect decode/encode behavior, especially around scalar resolution.
- **Risks:** Behavior surprises around YAML 1.1/1.2 edge cases if users assume strict 1.2.
- **Study notes:** Use README compatibility notes as baseline when validating parser behavior regressions.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/apic.go`
- **Purpose:** Low-level API glue for parser/emitter initialization, IO handlers, and event constructors.
- **Important symbols/configuration:** `yaml_parser_initialize/delete`, input setters (`yaml_parser_set_input_string/reader`), emitter setters (`yaml_emitter_set_output_*`), formatting knobs (`set_indent`, `set_width`, `set_unicode`, `set_break`), event init helpers (`yaml_*_event_initialize`).
- **Dependencies:** `io.Reader`/`io.Writer`, internal C-port structs (`yaml_parser_t`, `yaml_emitter_t`, `yaml_event_t`).
- **Integration role:** Foundation layer used by higher-level `decode.go` and `encode.go`.
- **Risks:** Several setters panic on repeated invocation; misuse can hard-fail callers. Queue insertion/token movement logic is performance-sensitive.
- **Study notes:** This file is mostly lifecycle/config scaffolding rather than semantic YAML logic.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/decode.go`
- **Purpose:** Converts libyaml-style event stream into `Node` tree, then unmarshals into Go values via reflection.
- **Important symbols/configuration:** `parser` struct (`peek`, `expect`, `parse`, comment/line metadata), `decoder` struct (`unmarshal`, `prepare`, `mapping`, `sequence`, `scalar`), alias-abuse protection (`allowedAliasRatio`, `aliasCount/decodeCount`), merge-key handling (`<<` via `merge`).
- **Dependencies:** `reflect`, `encoding.TextUnmarshaler`, `time.ParseDuration`, `base64`, resolver (`resolve.go`), struct metadata helpers (`getStructInfo`).
- **Integration role:** Core of `yaml.Unmarshal` behavior used across Podman config ingestion paths.
- **Risks:** `panic`/`failf` pathways for malformed state; strict duplicate-key checks; alias expansion limits may reject hostile or extremely alias-heavy docs; type coercion subtleties (legacy bool literals only when target is typed bool).
- **Study notes:** Key area for correctness/security review; most user-visible decode semantics live here.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/emitterc.go`
- **Purpose:** Stateful YAML event emitter (libyaml port) that serializes events to textual YAML.
- **Important symbols/configuration:** State machine (`yaml_emitter_state_machine` and `yaml_EMIT_*` states), scalar-style selection (`yaml_emitter_select_scalar_style`), indentation/line-break control, comment emission (`head/line/foot/tail`), tag/anchor validation and rendering.
- **Dependencies:** Internal emitter buffers and event queue; helper funcs from other ported files (`width`, character classifiers, flush/write pipeline).
- **Integration role:** Backend serializer used by `encode.go` and direct node/event encoding.
- **Risks:** Complex state transitions are regression-prone; comment placement logic is nuanced; some marked Go-specific divergences from upstream C behavior.
- **Study notes:** Good target for snapshot/golden tests when changing formatting or comment behavior.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/encode.go`
- **Purpose:** Reflect-based marshaler from Go values/`Node` to YAML events and output bytes/writer.
- **Important symbols/configuration:** `encoder` lifecycle (`init`, `marshalDoc`, `finish`), type dispatch (`marshal`), struct/map/slice emitters, string quoting heuristics (`isBase60Float`, `isOldBool`, UTF-8/binary handling), node-preserving path (`node()` with comments/anchors/tags/styles).
- **Dependencies:** `reflect`, `time`, `encoding.TextMarshaler`, `sort`, `regexp`, emitter core in `emitterc.go`, tag resolver helpers in `resolve.go`.
- **Integration role:** Core of `yaml.Marshal` and node re-serialization; preserves style/comment metadata when using `Node`.
- **Risks:** Panics on unsupported kinds/conflicting inline map keys; style/tag inference can change output shape unexpectedly; explicit invalid UTF-8/tag combinations fail hard.
- **Study notes:** Output determinism mainly comes from sorted map keys and style selection logic here.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/parserc.go`
- **Purpose:** Event parser state machine translating token stream into YAML parse events.
- **Important symbols/configuration:** Grammar-driven functions (`yaml_parser_parse_*`), token queue helpers (`peek_token`, `skip_token`), directive processing (`%YAML`, `%TAG`), comment unfolding/splitting (`head/line/foot/tail`, `stem_comment`), default tag directives (`!`, `!!`).
- **Dependencies:** Tokenizer/scanner output, parser state stacks/marks, bytes matching for tag handles.
- **Integration role:** Intermediate layer between scanner/reader and high-level tree builder in `decode.go`.
- **Risks:** Highly stateful logic with many edge branches; comment attachment rules are subtle and can cause surprising placement; errors propagate as parser context/problem marks.
- **Study notes:** Best read alongside `scannerc.go` (not in this work item) to fully trace token→event behavior.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/readerc.go`
- **Purpose:** Input reader/decoder that normalizes raw input bytes into validated UTF-8 parser buffer.
- **Important symbols/configuration:** BOM/encoding detection (`UTF-8`, `UTF-16LE/BE`), raw buffer refill (`yaml_parser_update_raw_buffer`), decode/validation loop (`yaml_parser_update_buffer`), reader error reporting (`yaml_parser_set_reader_error`).
- **Dependencies:** `io` read handlers set in `apic.go`; parser buffers and offsets.
- **Integration role:** Frontline safety/normalization layer before tokenization/parsing.
- **Risks:** Unicode and surrogate validation failures become hard parse errors; EOF/buffer edge handling is delicate (file includes Go-specific fixes/comments indicating historical issues).
- **Study notes:** Critical for robustness against malformed byte streams and encoding ambiguities.

### FILE: `sources/virtualization-containers/podman/vendor/gopkg.in/yaml.v3/resolve.go`
- **Purpose:** Scalar tag resolution engine (string → typed YAML scalar) and tag normalization helpers.
- **Important symbols/configuration:** Tag constants (`!!str`, `!!int`, `!!float`, etc.), `resolveTable`/`resolveMap`, `resolve()`, `shortTag()`/`longTag()`, numeric/timestamp parsing, base64 encoding helper, YAML 1.1/1.2 compatibility handling (octals, bools, merge key, base-60 exclusion).
- **Dependencies:** `strconv`, `regexp`, `strings`, `time`, `math`, `encoding/base64`.
- **Integration role:** Shared semantic core used by decode and encode for implicit typing decisions and tag formatting.
- **Risks:** Implicit resolution can surprise callers expecting pure-string behavior; timestamp parsing supports only subset of YAML timestamp formats; conversion mismatch triggers `failf`.
- **Study notes:** Central file for understanding type coercion rules and interoperability quirks.

