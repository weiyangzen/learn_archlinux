# Research: sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/type_fields.go

Source group: `group-037234-f4614e60430d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/.gitignore`
- **Purpose:** Excludes local test artifacts (`/toml.test`, `/toml-test`) from version control.
- **Important symbols/configuration:** Two root-anchored ignore patterns; no wildcard behavior.
- **Dependencies:** Git ignore semantics only.
- **Integration role:** Keeps vendored upstream tree clean when running package tests/builds locally.
- **Risks:** Minimal; if binary names change, artifacts may start polluting diffs.
- **Study notes:** Confirms this vendor snapshot expected local executable/test outputs during development.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/COPYING`
- **Purpose:** Declares MIT license for the BurntSushi TOML library.
- **Important symbols/configuration:** Standard MIT grant + warranty disclaimer.
- **Dependencies:** Legal/compliance pipeline rather than runtime code.
- **Integration role:** Required for redistribution in vendored form within Skopeo.
- **Risks:** Compliance risk if omitted from downstream packaging.
- **Study notes:** Copyright date/holder is explicit (“2013 TOML authors”).

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/README.md`
- **Purpose:** User-facing overview of decode/encode API, version compatibility, CLI validator.
- **Important symbols/configuration:** `Decode`, struct tags (`toml:"..."`), `UnmarshalTOML`, `encoding.TextUnmarshaler`, Go >=1.18, TOML v1.1.0 claim.
- **Dependencies:** Go reflection and stdlib text marshal interfaces; optional `cmd/tomlv`.
- **Integration role:** Primary contract documentation for consumers of this vendored parser.
- **Risks:** Doc version statement (v1.1.0) can drift from actual code behavior.
- **Study notes:** Highlights private-field ignore behavior and delayed decoding via primitives.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/decode.go`
- **Purpose:** Core TOML-to-Go decoding pipeline (reader/file/FS entrypoints + reflection unification).
- **Important symbols/configuration:** `Decoder`, `Unmarshal`, `Decode`, `DecodeFile`, `DecodeFS`, `Primitive`, `MetaData.PrimitiveDecode`, `unify*` family, `indirect`, `isUnifiable`.
- **Dependencies:** `parse(...)` output, `MetaData` tracking, `encoding.TextUnmarshaler`, custom `Unmarshaler`, `time.Duration`, `json.Number`.
- **Integration role:** Converts parser AST-like map structures into typed config objects used by higher-level code.
- **Risks:** Reflection-heavy path, non-termination on cyclic types (explicitly documented), TODO-noted TextUnmarshaler over-application for non-primitives, float safety/range edge cases.
- **Study notes:** Strong error localization via `ParseError` + key context; map keys restricted to string/interface for decode targets.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/deprecated.go`
- **Purpose:** Backward-compatibility aliases/wrappers for older API names.
- **Important symbols/configuration:** `TextMarshaler`, `TextUnmarshaler` aliases; `DecodeReader`; package-level `PrimitiveDecode`.
- **Dependencies:** `NewDecoder`, `MetaData.unify`.
- **Integration role:** Prevents immediate breakage for legacy callers while steering to new API.
- **Risks:** Deprecated global `PrimitiveDecode` creates minimal metadata context; behavior may differ from full decode metadata flows.
- **Study notes:** Useful for tracing older call sites in downstream vendor consumers.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/doc.go`
- **Purpose:** Package-level GoDoc declaration.
- **Important symbols/configuration:** States TOML v1.0.0 support and references `cmd/tomlv`.
- **Dependencies:** Documentation only.
- **Integration role:** Canonical short package description surfaced by `go doc`.
- **Risks:** Version statement differs from README’s v1.1.0 mention, indicating potential documentation inconsistency.
- **Study notes:** Good signal to verify actual parser acceptance for TOML 1.1 constructs.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/encode.go`
- **Purpose:** Core Go-to-TOML encoder with deterministic map ordering and struct-tag behavior.
- **Important symbols/configuration:** `Encoder`, `Marshal`, `Marshaler`, `safeEncode` panic-wrapper, `eElement/eMap/eStruct`, `getOptions` (`omitempty`, `omitzero`, `-`), `tomlTypeOfGo`, `isTableArray`.
- **Dependencies:** Reflection, `encoding.TextMarshaler`, `time` + `internal` sentinel locations (`LocalDatetime`, `LocalDate`, `LocalTime`), `type_toml`.
- **Integration role:** Produces TOML output for config serialization and interoperability with downstream tooling.
- **Risks:** Panic-based internal error control (wrapped but still sensitive), unsupported mixed/nil array elements, non-string map key rejection, edge behavior for inline structs/maps and omitempty semantics.
- **Study notes:** Enforces TOML float formatting (`.0` when needed), handles `nan/inf`, and preserves stable output via sorted map keys.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/error.go`
- **Purpose:** Rich parse error model with position context and usage guidance.
- **Important symbols/configuration:** `ParseError`, `Position`, `ErrorWithPosition`, `ErrorWithUsage`, specialized error types (`errLexEscape`, `errParseRange`, `errUnsafeFloat`, etc.), usage text constants.
- **Dependencies:** Parser/lexer populate `Position`, `LastKey`, and internal `err` for guidance extraction.
- **Integration role:** Improves debuggability and user-facing diagnostics for invalid TOML.
- **Risks:** Some metadata population paths look inconsistent (e.g., Line setting in parser panic helpers), and tab/column display is approximate by design.
- **Study notes:** Usage helpers encode practical remediation examples, not just syntax failures.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/lex.go`
- **Purpose:** Stateful lexer turning TOML text into typed token stream (`item`s).
- **Important symbols/configuration:** `itemType` enum, state machine (`stateFn`), stack-based context transitions, token emit/backup/peek methods, string/number/table/array lex states.
- **Dependencies:** UTF-8 decoding, rune classification helpers, `Position`, custom lexical error types from `error.go`.
- **Integration role:** Front-end stage for parser correctness; all higher decode behavior depends on token quality.
- **Risks:** Complex state machine is bug-prone at edge cases (multiline string quote runs, EOF/backtracking, newline handling in inline tables/comments).
- **Study notes:** Lexer intentionally “first approximation” for numbers/datetimes; parser performs stricter semantic validation.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/meta.go`
- **Purpose:** Exposes decode metadata (defined keys, types, ordering, undecoded keys).
- **Important symbols/configuration:** `MetaData`, `IsDefined`, `Type`, `Keys`, `Undecoded`, `Key` helpers (`String`, `maybeQuoted`, `add`).
- **Dependencies:** Populated during parse/decode (`mapping`, `keyInfo`, `decoded`).
- **Integration role:** Enables strictness checks and post-decode validation in consumers.
- **Risks:** `Undecoded` interpretation can surprise when decoding into `interface{}` or with `Primitive` deferred fields.
- **Study notes:** Key stringification optimizes hot path and preserves quoting rules for non-bare keys.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/parse.go`
- **Purpose:** Parser that consumes lexer tokens, builds hierarchical mapping, enforces TOML semantics, and records key/type metadata.
- **Important symbols/configuration:** `parser` struct, `parse`, `topLevel`, `value*` handlers, implicit key management (`addImplicit`, `addContext`, `setValue`, `setType`), datetime parsing formats.
- **Dependencies:** `lex.go` token stream, `type_toml` type tags, `internal` datetime location sentinels, `error.go` ParseError.
- **Integration role:** Semantic bridge between raw tokens and decode/metadata layers.
- **Risks:** Context/implicit-table rules are subtle; duplicate/array-table conflicts are a major regression surface. Datetime validation has TOML-version-sensitive behavior.
- **Study notes:** Includes BOM stripping and UTF-16/NULL-byte detection early, plus strict underscore/leading-zero numeric checks.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/type_fields.go`
- **Purpose:** Reflective struct-field discovery and conflict resolution for tag/name mapping during decode/encode.
- **Important symbols/configuration:** `field`, BFS `typeFields`, dominance rules (`dominantField`), sorters (`byName`, `byIndex`), cache (`cachedTypeFields`).
- **Dependencies:** `reflect`, struct tag parsing via `getOptions`.
- **Integration role:** Centralizes field visibility and embedding semantics, aligning behavior with Go’s field promotion model (adapted from `encoding/json`).
- **Risks:** Embedded-field ambiguity handling can silently drop conflicting fields; behavior is subtle for anonymous pointers and duplicate tags.
- **Study notes:** Caching avoids repeated expensive reflection on hot decode paths.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/type_toml.go`
- **Purpose:** Internal TOML type system abstraction used for validation/dispatch.
- **Important symbols/configuration:** `tomlType` interface, `typeEqual`, `typeIsTable`, base constants (`tomlInteger`, `tomlHash`, `tomlArrayHash`, etc.), `parser.typeOfPrimitive`.
- **Dependencies:** Parser token kinds and encoder type inference.
- **Integration role:** Shared vocabulary for parse metadata and encode/decode structural decisions.
- **Risks:** String-based type equality is simple but brittle if extended inconsistently.
- **Study notes:** Keeps parser/encoder loosely coupled while still enforcing table/array-table distinctions.

