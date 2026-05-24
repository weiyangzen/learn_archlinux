# Research: sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/BUILD.bazel

Source group: `group-033473-9e2093a58dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/BUILD.bazel`
- **Purpose**: Bazel build/test wiring for internal `httprule` Go package.
- **Important config/symbols**:
  - `go_library(name = "httprule")` builds `compile.go`, `parse.go`, `types.go`.
  - `importpath = "github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule"`.
  - `deps = ["//utilities"]` ties opcode/compiler output to grpc-gateway utility ops.
  - `go_test(name = "httprule_test")` embeds `:httprule`; test deps include `//utilities` and `@org_golang_google_grpc//grpclog`.
  - `alias("go_default_library")` for legacy/default target naming.
- **Dependencies**: Bazel rules_go + grpc-gateway local `utilities` target.
- **Integration role**: Enables vendored grpc-gateway internal path-template parser/compiler to be built and validated inside Moby’s Bazel graph.
- **Risks**: `fuzz.go` is not listed in `srcs` (expected for normal builds due tag), so fuzz coverage depends on separate gofuzz workflow.
- **Study notes**: Build file confirms package boundary and that runtime behavior relies on `utilities` opcodes.

---

### `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/compile.go`
- **Purpose**: Compiles parsed template AST (`template`, `segment`s) into marshaled opcode form used by gateway runtime matching.
- **Important symbols**:
  - `Template` output DTO: `Version`, `OpCodes`, `Pool`, `Verb`, `Fields`, `Template`.
  - `opcodeVersion = 1` format/version marker.
  - `Compiler` interface with `Compile() Template`.
  - `op` intermediate instruction (`utilities.OpCode`, string or numeric operand).
  - `segment` compilers:
    - `wildcard` -> `OpPush`
    - `deepWildcard` -> `OpPushM`
    - `literal` -> `OpLitPush <const>`
    - `variable` -> nested segment ops + `OpConcatN` + `OpCapture <field path>`
- **Dependencies**: `github.com/grpc-ecosystem/grpc-gateway/v2/utilities` for opcode enums/semantics.
- **Integration role**: Produces opcode stream/constant pool consumed by `runtime.NewPattern` (per comment) to perform HTTP path matching and variable extraction.
- **Risks**:
  - Constant pooling deduplicates by string; correctness depends on stable pool-index mapping.
  - Special handling of `eof` literal to empty string is subtle and easy to break if sentinel behavior changes.
- **Study notes**: `Fields` ordering follows capture opcode emission order, which is important for binding extracted variables to request fields.

---

### `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/fuzz.go`
- **Purpose**: go-fuzz entrypoint for parser robustness.
- **Important symbols/configuration**:
  - Build tags: `//go:build gofuzz` and legacy `+build gofuzz`.
  - `Fuzz(data []byte) int` calls `Parse(string(data))`; returns `0` regardless.
- **Dependencies**: Internal `Parse` only; no external runtime logic.
- **Integration role**: Optional fuzz harness to catch parse panics/edge-case parser bugs in isolated fuzz builds.
- **Risks**: Minimal feedback signal (always `0`) means only crash discovery, not semantic corpus scoring.
- **Study notes**: Not part of standard Bazel `go_library` sources here; used in dedicated fuzzing contexts.

---

### `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/parse.go`
- **Purpose**: Tokenize + parse HTTP template syntax (google.api.http style), validate identifiers/path chars, and build internal AST.
- **Important symbols**:
  - `InvalidTemplateError{tmpl,msg}` wraps user-facing parse failures.
  - `Parse(tmpl string)` requires leading `/`, tokenizes, parses top-level segments, returns `template` (implements `Compiler`).
  - `tokenize(path)`:
    - state machine (`init`, `field`, `nested`) split logic for `/`, `{}`, `.`, `=`.
    - verb extraction from final token using colon logic with special case when penultimate token is `}`.
    - appends `eof` sentinel (`"\u0000"`).
  - `parser` with methods:
    - `topLevelSegments`, `segments`, `segment`, `literal`, `variable`, `fieldPath`.
  - Terminal typing: `termType`, `typeIdent`, `typeLiteral`, `typeEOF`.
  - Validators:
    - `expectPChars` (RFC3986 pchar + percent-encoding FSM).
    - `expectIdent` (`[A-Za-z_][A-Za-z0-9_]*`).
    - `isHexDigit`.
- **Dependencies**: Go stdlib (`errors`, `fmt`, `strings`); no external packages.
- **Integration role**: Front-end of rule compilation pipeline; generates AST consumed by `compile.go`.
- **Risks**:
  - `accept` punctuation branch allows token `"/"` for multiple terminal expectations (`if t != term && t != "/"`), which is non-obvious and could mask malformed templates.
  - Verb parsing around `:` is nuanced; behavior intentionally tied to prior fix comment and may regress with tokenization changes.
  - Strict RFC/proto validation may reject legacy/non-conformant templates unexpectedly.
- **Study notes**: Parser is LL-style with manual token consumption and accepted-token trail for diagnostics; good target for regression tests around nested vars, `%` encodings, and colon verbs.

---

### `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/internal/httprule/types.go`
- **Purpose**: Defines AST node types and string rendering for templates/segments.
- **Important symbols**:
  - `template {segments, verb, template}`.
  - `segment` interface: `fmt.Stringer` + `compile()`.
  - Node types: `wildcard`, `deepWildcard`, `literal`, `variable{path,segments}`.
  - `String()` methods reconstruct canonical-ish textual forms:
    - `*`, `**`, literal raw string.
    - variable as `{path=seg1/seg2}`.
    - template as `"/" + join(segments,"/") [+ ":"+verb]`.
- **Dependencies**: Go stdlib `fmt`, `strings`.
- **Integration role**: Shared structural model between parser and compiler; stringers aid testing/debug output.
- **Risks**:
  - `variable.String()` always renders with `=...`; may differ from shorthand input `{field}` form, so round-trip textual equality is not guaranteed.
- **Study notes**: Keep distinction clear between `template.template` (original input preserved in compile output) and `template.String()` (reconstructed form).

