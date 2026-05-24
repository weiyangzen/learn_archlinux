# Research: sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/type_fields.go

Source group: `group-035112-be1193777b93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/.gitignore`
- **Purpose:** Excludes local test artifacts from VCS.
- **Important config:** Ignores `/toml.test` and `/toml-test` at repo root.
- **Dependencies:** None.
- **Integration role:** Keeps vendored tree clean during local/test builds.
- **Risks:** Minimal; only relevant if build outputs are renamed.
- **Study notes:** Signals this package historically produces standalone test binaries.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/COPYING`
- **Purpose:** Defines package license terms (MIT).
- **Important config:** Copyright held by “TOML authors” (2013).
- **Dependencies:** None.
- **Integration role:** Governs redistribution/use inside Podman vendor tree.
- **Risks:** Compliance risk if copyright/license text removed.
- **Study notes:** Standard permissive license; no copyleft obligations.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/README.md`
- **Purpose:** User-facing overview of API, supported TOML version, and examples.
- **Important symbols/configuration:** `Decode`, `Unmarshal`, struct tag `toml:"..."`, `UnmarshalTOML`, `encoding.TextUnmarshaler`, CLI `cmd/tomlv`.
- **Dependencies:** Go 1.18+, `time`, optional CLI install path.
- **Integration role:** Primary behavioral contract documentation for decode/encode semantics.
- **Risks:** Docs mention TOML v1.1.0 while `doc.go` says v1.0.0; version messaging can drift.
- **Study notes:** Good quick reference for reflection mapping rules and exported-field behavior.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/decode.go`
- **Purpose:** Reflection-based TOML decoding into Go values.
- **Important symbols/configuration:** `Decoder`, `Decode/Unmarshal/DecodeFile/DecodeFS`, `Primitive`, `MetaData.PrimitiveDecode`, `Unmarshaler`, `unify*` methods, safe-float constants.
- **Dependencies:** `parse(...)` output shape (`map[string]any`, `[]map[string]any`), `reflect`, `encoding.TextUnmarshaler`, `time.Duration`, `json.Number`, `fs.FS`.
- **Integration role:** Core runtime path for consumers loading TOML config/state into typed structs/maps.
- **Risks:**  
  - Explicit TODO: `TextUnmarshaler` can be incorrectly attempted on non-primitive TOML values.  
  - Decoder reads full input into memory (`io.ReadAll`), no streaming parse.  
  - Cyclic Go types are unsupported and can non-terminate.
- **Study notes:** Error wrapping is context-aware via `MetaData.context` and `keyInfo`; `Primitive` enables deferred typing while preserving undecoded tracking.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/deprecated.go`
- **Purpose:** Backward-compatibility aliases/wrappers for older API names.
- **Important symbols/configuration:** `TextMarshaler`, `TextUnmarshaler`, `DecodeReader`, package-level `PrimitiveDecode`.
- **Dependencies:** Current decoder internals (`MetaData.unify`, `rvalue`).
- **Integration role:** Smooths upgrades for older callers without immediate refactor.
- **Risks:** Legacy entry points may hide newer metadata semantics (package-level `PrimitiveDecode` builds synthetic metadata).
- **Study notes:** Deprecations are explicit and point to current equivalents.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/doc.go`
- **Purpose:** Package doc comment for GoDoc.
- **Important symbols/configuration:** Declares package intent and validator tool location.
- **Dependencies:** None runtime.
- **Integration role:** High-level contract visible in generated docs.
- **Risks:** States TOML v1.0.0 support, which may conflict with README v1.1.0 claim.
- **Study notes:** Keep doc/version statement aligned during vendor updates.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/encode.go`
- **Purpose:** Reflection-based TOML encoder from Go values.
- **Important symbols/configuration:** `Encoder`, `Marshal`, `Marshaler`, `Indent`, `getOptions` (`toml` tag, `omitempty`, `omitzero`), `eTable/eStruct/eMap/eElement`, deterministic map sorting.
- **Dependencies:** `type_toml.go` type model, `internal` package time-location sentinels, `encoding.TextMarshaler`, `json.Number`, `reflect`.
- **Integration role:** Serialization path for writing TOML config/output compatible with decoder mappings.
- **Risks:**  
  - Panics internally and recovers via `safeEncode`; unexpected panic types bypass wrapper.  
  - Rejects map non-string keys and nil array elements; callers may hit runtime encode errors.  
  - Formatting/ordering choices (tables after scalars) can affect textual diffs.
- **Study notes:** Handles TOML-specific datetime formatting nuances (local date/time sentinel handling), and enforces TOML float rendering with decimal point.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/error.go`
- **Purpose:** Rich parse error model and user-facing diagnostics/help text.
- **Important symbols/configuration:** `ParseError`, `Position`, `ErrorWithPosition`, `ErrorWithUsage`, typed internal errors (`errLex*`, `errParse*`), usage constants.
- **Dependencies:** Parser/lexer populate `Position`, `err`, and source `input`.
- **Integration role:** Converts low-level parse failures into actionable messages for apps/CLI.
- **Risks:** Diagnostic correctness depends on accurate `Position` propagation from lexer/parser.
- **Study notes:** Tab expansion logic is careful about caret alignment vs raw column index semantics.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/lex.go`
- **Purpose:** Stateful lexer/tokenizer for TOML syntax.
- **Important symbols/configuration:** `itemType` token set, `lexer` state machine (`stateFn`), core states (`lexTop`, `lexValue`, `lexArrayValue`, `lexInlineTableValue`, string/number/date lexers), rune helpers.
- **Dependencies:** `unicode/utf8`, parser consumption protocol (`nextItem`), error types from `error.go`.
- **Integration role:** First stage of parse pipeline; emits typed tokens with position metadata.
- **Risks:**  
  - Complex state stack/backtracking can be fragile under edge cases.  
  - Some comments indicate “TODO/unreachable” branches, suggesting maintenance complexity.  
  - EOF/back-up invariants rely on strict caller behavior.
- **Study notes:** Supports TOML 1.1-style time/datetime variants through permissive lexing and later parser validation.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/meta.go`
- **Purpose:** Metadata API for introspecting parsed keys/types/decoded coverage.
- **Important symbols/configuration:** `MetaData`, `IsDefined`, `Type`, `Keys`, `Undecoded`, `Key` helpers (`String`, `maybeQuoted`, `add`).
- **Dependencies:** Populated by parser and decoder (`mapping`, `keyInfo`, `decoded`, `keys`).
- **Integration role:** Enables strict config validation patterns (detect unknown/unmapped keys).
- **Risks:** `Undecoded` behavior depends on caller decoding strategy (notably `Primitive` and `interface{}` use).
- **Study notes:** `Key.String()` performance-optimized; quoting logic mirrors TOML key constraints.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/parse.go`
- **Purpose:** Parser turning lexer tokens into typed TOML AST-like mapping (`map[string]any` + type metadata).
- **Important symbols/configuration:** `parser` struct, `parse`, `topLevel`, `value*` family (`valueInteger/Float/Datetime/Array/InlineTable`), implicit table handling (`addImplicit`, `addContext`, `setValue`, `setType`).
- **Dependencies:** `lex.go` token stream, `type_toml.go`, `internal` datetime location sentinels, `error.go` ParseError types.
- **Integration role:** Canonical TOML semantics engine feeding decode metadata and value graph.
- **Risks:**  
  - Heavy use of panic/recover for control flow; safe if boundaries respected but harder to reason about.  
  - Deprecated `ParseError.Line` appears populated from `it.pos.Len` in some paths, which may be inconsistent.  
  - Duplicate-key/implicit-table rules are subtle and easy to regress.
- **Study notes:** Contains robust numeric/date validation beyond lexer (underscores, leading zeros, period rules, TOML-specific datetime strictness).

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/type_fields.go`
- **Purpose:** Determines visible struct fields for TOML mapping, including embedded-field dominance rules.
- **Important symbols/configuration:** `field`, `typeFields`, `dominantField`, sorting (`byName`, `byIndex`), cache (`cachedTypeFields` + RWMutex).
- **Dependencies:** `reflect`, `getOptions` from encoder tag parsing.
- **Integration role:** Shared foundation for decode struct-field resolution behavior and conflict handling.
- **Risks:** Embedded-field and tag conflict logic is intricate; small changes can alter key resolution compatibility.
- **Study notes:** Adapted from `encoding/json`, so behavior is intentionally close to familiar Go conventions.

### `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/type_toml.go`
- **Purpose:** Internal TOML type abstraction used for validation/dispatch.
- **Important symbols/configuration:** `tomlType` interface, `typeEqual`, `typeIsTable`, base constants (`tomlInteger`, `tomlFloat`, `tomlDatetime`, `tomlString`, `tomlBool`, `tomlArray`, `tomlHash`, `tomlArrayHash`), `parser.typeOfPrimitive`.
- **Dependencies:** Parser and encoder type checks.
- **Integration role:** Normalizes type comparisons across parse/encode/decode logic.
- **Risks:** String-based equality (`typeString`) is simple but dependent on stable type labels.
- **Study notes:** Keeps TOML type semantics centralized, reducing ad-hoc type branching elsewhere.

