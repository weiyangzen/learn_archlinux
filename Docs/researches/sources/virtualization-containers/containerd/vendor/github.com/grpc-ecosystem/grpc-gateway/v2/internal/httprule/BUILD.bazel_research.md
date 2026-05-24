# Research: sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/BUILD.bazel

Source group: `group-028891-557e0248d9fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `BUILD.bazel`
- **Purpose**: Bazel packaging for internal `httprule` Go library and its tests in grpc-gateway vendored into containerd.
- **Important symbols/config**:
  - `go_library(name = "httprule", srcs = ["compile.go","parse.go","types.go"])`
  - `importpath = "github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule"`
  - `deps = ["//utilities"]` (internal opcode/runtime dependency)
  - `go_test(... embed = [":httprule"], deps = ["//utilities", "@org_golang_google_grpc//grpclog"])`
  - `alias(name = "go_default_library", actual = ":httprule")` for legacy/default target compatibility.
- **Dependencies**: Bazel rules_go, local `//utilities`, grpc `grpclog` for tests.
- **Integration role**: Makes parser/compiler available as a reusable internal package and testable unit in Bazel-based builds.
- **Risks**: `fuzz.go` is not listed in `srcs`; fuzz build tag paths are outside this target unless separately wired.
- **Study notes**: Confirms module boundary: parse/compile/types are the production surface.

### `compile.go`
- **Purpose**: Converts parsed template AST into compact opcode form consumed by grpc-gateway runtime pattern matcher.
- **Important symbols/config**:
  - `Template` output schema: `Version`, `OpCodes`, `Pool`, `Verb`, `Fields`, `Template`.
  - `opcodeVersion = 1` format version marker.
  - `Compiler` interface (`Compile() Template`) implemented by `template`.
  - Internal `op{code utilities.OpCode, str, num}` intermediate representation.
  - Segment compilers:
    - `wildcard -> OpPush`
    - `deepWildcard -> OpPushM`
    - `literal -> OpLitPush(str)`
    - `variable -> compile child segments + OpConcatN + OpCapture(path)`
  - Constant-pool dedup map `consts` converts string operands to indices.
  - Special handling: `eof` literal remapped to empty string for root `/` pattern.
- **Dependencies**: `github.com/grpc-ecosystem/grpc-gateway/v2/utilities` opcode constants.
- **Integration role**: Bridge between syntax-level parser and runtime `NewPattern`-style execution model.
- **Risks**:
  - Opcode compatibility tightly coupled to `utilities` and runtime decoder expectations.
  - `Fields` order depends on traversal order; downstream code must treat as ordered bindings.
- **Study notes**: Key for debugging route mismatches is understanding `OpCodes` + `Pool` encoding, not only string template.

### `fuzz.go`
- **Purpose**: Fuzzing entrypoint (build-tagged `gofuzz`) for parser robustness.
- **Important symbols/config**:
  - Build tags: `//go:build gofuzz` and `+build gofuzz`.
  - `Fuzz(data []byte) int` calls `Parse(string(data))`; always returns `0`.
- **Dependencies**: `Parse` from same package; external fuzz harness selects this function.
- **Integration role**: Security/stability testing hook, excluded from normal builds.
- **Risks**:
  - Return code does not distinguish “interesting” inputs; minimal harness behavior.
  - Only parser is fuzzed; compile/runtime path not fuzzed here.
- **Study notes**: Presence indicates historical go-fuzz compatibility rather than modern native fuzz test style.

### `parse.go`
- **Purpose**: Tokenizer + recursive-descent parser for HTTP path template syntax (google `http.proto`-style), with validation of literals and identifiers.
- **Important symbols/config**:
  - `Parse(tmpl string) (Compiler, error)` requires leading `/`; returns `template`.
  - `InvalidTemplateError` wraps template plus parse message.
  - `tokenize(path)`:
    - Splits by syntax chars (`/ { . = }`), appends `eof`.
    - Extracts optional `:verb` from final token with edge-case logic when penultimate token is `}`.
  - Parser core:
    - `topLevelSegments`, `segments`, `segment`, `literal`, `variable`, `fieldPath`.
    - Variable default expansion: `{field}` implies wildcard segment list (`*`).
  - Terminal types/constants: `typeIdent`, `typeLiteral`, `typeEOF`, `eof = "\u0000"`.
  - Validation:
    - `expectPChars` enforces RFC3986 pchar (+ percent-encoding state machine).
    - `expectIdent` enforces proto identifier rule `[A-Za-z_][A-Za-z0-9_]*`.
  - `accept(term)` consumes tokens and tracks `accepted` for better error context.
- **Dependencies**: stdlib `errors`, `fmt`, `strings`; no external runtime deps.
- **Integration role**: Front door for transforming route template strings into typed AST for `Compile()`.
- **Risks**:
  - `accept` allows `/` when matching several structural terms (`if t != term && t != "/"`), which is subtle and easy to regress.
  - Verb split logic is nuanced; colon handling in edge cases can break backward compatibility.
  - Strict `pchar` checks may reject templates users assume valid if not RFC-compliant.
- **Study notes**: Most behavior complexity lives in tokenization + `accept` semantics; these are prime targets when investigating parse bugs.

### `types.go`
- **Purpose**: Defines AST/data model for parsed templates plus stringification helpers.
- **Important symbols/config**:
  - `template{segments, verb, template}` root node.
  - `segment` interface: `fmt.Stringer` + `compile()`.
  - Segment variants: `wildcard`, `deepWildcard`, `literal`, `variable{path, segments}`.
  - `String()` methods reconstruct normalized template-like forms.
    - `variable.String()` always renders `{path=...}` form.
    - `template.String()` appends `:verb` when set and prefixes `/`.
- **Dependencies**: stdlib `fmt`, `strings`; coupled to `compile.go` via `compile()` contract.
- **Integration role**: Shared type layer between parser output and compiler input; also useful for debugging/logging human-readable template forms.
- **Risks**:
  - `String()` output may not preserve exact original source formatting (normalization effects).
  - Interface coupling means adding new segment types requires coordinated parser+compiler updates.
- **Study notes**: Compact but central abstraction boundary; understanding these types clarifies parser/compiler division.

