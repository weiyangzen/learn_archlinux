# Research: sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/type_fields.go

Source group: `group-027617-60e7609cedb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/.gitignore`
- **Purpose:** Ignores local test artifacts (`/toml.test`, `/toml-test`) in the upstream TOML library repo.
- **Important symbols/config:** Two root-anchored ignore patterns only.
- **Dependencies:** Git ignore behavior only; no runtime effect.
- **Integration role:** Irrelevant to Buildah execution; only affects source hygiene if this vendored subtree is edited.
- **Risks:** Minimal. If tests in this subtree are run, generated binaries won’t pollute VCS status.
- **Study notes:** Confirms this vendor copy tracks upstream development conventions.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/COPYING`
- **Purpose:** MIT license text for BurntSushi TOML.
- **Important symbols/config:** Standard MIT grant + warranty disclaimer.
- **Dependencies:** Legal metadata; no code dependency.
- **Integration role:** Establishes redistribution/compliance terms for vendored dependency.
- **Risks:** Compliance risk if removed from redistributed source bundles.
- **Study notes:** Keep with vendor updates for license continuity.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/README.md`
- **Purpose:** High-level usage guide and API orientation.
- **Important symbols/config:** `Decode`, struct tags (`toml:"..."`), `encoding.TextUnmarshaler`, `UnmarshalTOML`, `tomlv` CLI, Go version requirement (1.18+ in this doc).
- **Dependencies:** References pkg.go.dev docs and TOML spec version target.
- **Integration role:** Developer-facing entrypoint for how config structs should map to TOML.
- **Risks:** Doc/spec/version drift versus actual vendored code behavior.
- **Study notes:** Examples emphasize exported fields only and delayed decode via `Primitive`.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/decode.go`
- **Purpose:** Core TOML-to-Go decoding pipeline using reflection.
- **Important symbols/config:**  
  `Decoder`, `NewDecoder`, `Decode/DecodeFile/DecodeFS/Unmarshal`, `Primitive`, `MetaData.PrimitiveDecode`, `Unmarshaler`, `encoding.TextUnmarshaler`, `unify*` family (`unifyStruct`, `unifyMap`, `unifyInt`, etc.).
- **Dependencies:** `parse()` output (`mapping`, `keyInfo`), `MetaData`, `reflect`, `encoding`, `time`, `json.Number`, `io/fs`.
- **Integration role:** Main deserialization engine likely used by Buildah/config consumers through this vendored package.
- **Risks:**  
  - Explicit TODO: `TextUnmarshaler` may be applied too broadly (arrays/hashes) and produce incorrect errors.  
  - Cyclic types are unsupported and may non-terminate.  
  - Strict pointer/type checks can fail hard for wrong destination shapes.  
  - Safe-float guard may reject large int→float coercions intentionally.
- **Study notes:** `MetaData.decoded` tracking plus context-aware error wrapping is central to strictness and diagnostics.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/deprecated.go`
- **Purpose:** Backward-compatibility aliases/wrappers.
- **Important symbols/config:** `TextMarshaler`, `TextUnmarshaler` type aliases; `DecodeReader`; package-level `PrimitiveDecode`.
- **Dependencies:** Thin wrappers over current APIs.
- **Integration role:** Prevents breakage for older call sites using legacy names.
- **Risks:** Legacy entrypoints may bypass richer metadata semantics (notably package-level `PrimitiveDecode` uses minimal `MetaData`).
- **Study notes:** Prefer modern APIs (`NewDecoder(...).Decode`, `MetaData.PrimitiveDecode`).

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/doc.go`
- **Purpose:** Package doc comment for Go tooling.
- **Important symbols/config:** States TOML support level and mentions `cmd/tomlv` validator.
- **Dependencies:** None at runtime.
- **Integration role:** Communicates package contract in generated docs.
- **Risks:** Potential mismatch with README/spec comments if not updated in sync.
- **Study notes:** Documentation claims TOML v1.0.0 here, while README mentions v1.1.0 compatibility.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/encode.go`
- **Purpose:** Core Go-to-TOML encoder with deterministic map output and tag handling.
- **Important symbols/config:**  
  `Encoder`, `Marshal`, `Marshaler`, `Encode`, `eElement/eMap/eStruct/eTable`, `toml` tag options (`name`, `omitempty`, `omitzero`, `-`), `floatAddDecimal`, `isTableArray`, `tomlTypeOfGo`.
- **Dependencies:** Reflection, `internal` sentinel locations for local date/time formatting, `encoding.TextMarshaler`, `json.Number`, `time`.
- **Integration role:** Serialization path for emitting TOML configs/state from Go structs/maps.
- **Risks:**  
  - Panics internally then recovers in `safeEncode`; unsupported kinds become errors but panic boundaries are a maintenance hotspot.  
  - Rejects non-string map keys and nil elements in arrays.  
  - Marshaler behavior around pointers/interfaces relies on `eindirect` subtlety.
- **Study notes:** Field ordering strategy (direct keys before nested tables) is key to TOML-valid layout.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/error.go`
- **Purpose:** Rich parse error model and human-friendly diagnostics.
- **Important symbols/config:** `ParseError`, `Position`, `ErrorWithPosition`, `ErrorWithUsage`, typed internal errors (`errLexEscape`, `errParseDate`, `errUnsafeFloat`, etc.), usage help constants.
- **Dependencies:** Used by lexer/parser/decode error wrapping.
- **Integration role:** Improves operability: users can locate and fix TOML issues quickly.
- **Risks:**  
  - Position math/tab expansion can still be confusing for mixed tab widths.  
  - Some deprecated/duplicate line fields (`Line`) can diverge conceptually from `Position`.
- **Study notes:** Usage-guidance strings embed practical correction examples; useful for CLI/UI surfacing.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/lex.go`
- **Purpose:** Stateful lexer converting TOML text into token stream (`item`s).
- **Important symbols/config:**  
  `itemType` enum, `lexer` state machine, `stateFn` stack, top/table/key/value/string/array/inline-table lexers, number/date lexers, escape lexers, helper classifiers (`isHex`, `isBareKeyChar`, etc.).
- **Dependencies:** UTF-8 decoding, control-char checks, parser consumes emitted `item`s.
- **Integration role:** First stage of parsing; correctness here controls all downstream behavior.
- **Risks:**  
  - Complex state transitions and manual backup logic are bug-prone.  
  - Several comments note “should never happen” paths; indicates defensive but delicate invariants.  
  - Accepts broad “float-like” forms then defers strictness to parser (split validation surface).
- **Study notes:** Stack-based reusable states are the core design pattern; good target for focused tests when modifying grammar support.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/meta.go`
- **Purpose:** Exposes parse/decode metadata (key existence, types, undecoded keys, ordered keys).
- **Important symbols/config:** `MetaData`, `IsDefined`, `Type`, `Keys`, `Undecoded`, `Key` utilities (`String`, `maybeQuoted`, `add`).
- **Dependencies:** Populated by parser (`mapping`, `keyInfo`, ordered keys) and decoder (`decoded` tracking).
- **Integration role:** Enables strict config validation and unknown-key detection in consuming applications.
- **Risks:** Behavior depends on decode path; decoding into `interface{}` can make `Undecoded` less meaningful.
- **Study notes:** `Key.String()` quoting/escaping logic is performance-tuned and used heavily in maps/errors.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/parse.go`
- **Purpose:** Parser from lexer tokens to typed intermediate mapping (`map[string]any` + metadata).
- **Important symbols/config:**  
  `parser` struct state (`context`, `currentKey`, `ordered`, `keyInfo`, `implicits`), `parse`, `topLevel`, `value*` methods, `addContext`, `setValue`, `setType`, implicit-key management, escape/string normalization helpers.
- **Dependencies:** Lexer tokens, `tomlType` system, `internal` time-location markers, `strconv/time`.
- **Integration role:** Canonical semantic enforcement: duplicate keys, table/array rules, number/datetime validity, inline table behavior.
- **Risks:**  
  - Context/implicit-key handling is intricate; regressions can allow invalid redefinitions or reject valid docs.  
  - `Line` assignment in some panic constructors appears inconsistent (`it.pos.Len` used), worth auditing if diagnostics look odd.  
  - Multi-step string escape processing increases corner-case surface.
- **Study notes:** Parser returns a generalized tree; decoder is separate and can apply custom unmarshalers afterward.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/type_fields.go`
- **Purpose:** Reflection field discovery/cache for struct decode/encode, adapted from `encoding/json`.
- **Important symbols/config:** `field`, `typeFields`, conflict resolution (`dominantField`), sorters (`byName`, `byIndex`), `cachedTypeFields`.
- **Dependencies:** `reflect`, `sync`, `getOptions` tag parser.
- **Integration role:** Central to key-to-field matching behavior, especially embedded structs and tag precedence.
- **Risks:** Ambiguous embedded-field conflicts can silently drop fields (by design), surprising users if tags are unclear.
- **Study notes:** Breadth-first exploration + dominance rules mirror Go embedding semantics with TOML-tag promotion.

### `sources/virtualization-containers/buildah/vendor/github.com/BurntSushi/toml/type_toml.go`
- **Purpose:** Internal TOML type abstraction and comparisons.
- **Important symbols/config:** `tomlType` interface, `typeEqual`, `typeIsTable`, base constants (`tomlInteger`, `tomlArrayHash`, etc.), `parser.typeOfPrimitive`.
- **Dependencies:** Used by parser and encoder for type checking/classification.
- **Integration role:** Lightweight type system glue that supports validation and encoding decisions.
- **Risks:** String-based equality via `typeString()` is simple but can hide issues if expanded with richer types later.
- **Study notes:** Keeps parser/encoder loosely coupled around shared TOML type vocabulary.

