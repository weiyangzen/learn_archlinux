# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/CONTRIBUTING.md

Source group: `group-034971-32dc955b9328`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/.dockerignore`
- **Purpose:** Excludes built CLI binaries from Docker build context.
- **Important symbols/config:** `cmd/tomll/tomll`, `cmd/tomljson/tomljson`.
- **Dependencies:** Docker build context behavior.
- **Integration role:** Keeps container image builds lean and reproducible for tool images.
- **Risks:** If binary paths change, stale ignore rules can bloat context.
- **Study notes:** Cross-check with `.goreleaser.yaml` build outputs and `Dockerfile` `COPY` targets.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/.gitattributes`
- **Purpose:** Normalizes line endings for key fixture files.
- **Important symbols/config:** `* text=auto`, forced `eol=lf` for benchmark/testdata.
- **Dependencies:** Git attribute handling on checkout/commit.
- **Integration role:** Prevents CRLF/LF drift affecting parser tests and benchmarks.
- **Risks:** Misconfigured attributes can create platform-specific test diffs.
- **Study notes:** LF enforcement is critical for grammar/error-position tests.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/.gitignore`
- **Purpose:** Ignores generated binaries/artifacts and fuzz/test directories.
- **Important symbols/config:** Ignores `fuzz/`, `dist`, tool binaries, `tests/`.
- **Dependencies:** Git ignore semantics.
- **Integration role:** Keeps repository clean during local CI/release runs.
- **Risks:** Overbroad ignore patterns can hide accidental source files.
- **Study notes:** Paths align with release tooling and CI helper outputs.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/.golangci.toml`
- **Purpose:** Central lint policy.
- **Important symbols/config:** `disable-all = true` then explicit large `enable` list; selected linters intentionally commented out.
- **Dependencies:** `golangci-lint` (pinned `1.39.0` in config metadata).
- **Integration role:** Enforces style/safety/perf checks beyond `go vet`.
- **Risks:** Old pinned linter version can diverge from modern Go; large rule set may increase contributor friction.
- **Study notes:** Watch `exhaustive`, `gosec`, `staticcheck` as high-signal rules.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/.goreleaser.yaml`
- **Purpose:** Release pipeline for CLI tools and container image.
- **Important symbols/config:** Builds `tomll`, `tomljson`, `jsontoml`; multi-OS/arch targets; `CGO_ENABLED=0`; `-trimpath`; ldflags version injection; tar.xz archives; Docker image templates on GHCR.
- **Dependencies:** GoReleaser, GitHub releases, GHCR, Go toolchain.
- **Integration role:** Defines official distribution path for tooling mentioned in README.
- **Risks:** Target matrix maintenance burden; `scratch` image assumes fully static binaries.
- **Study notes:** `universal_binaries` indicates macOS fat binary handling; release mode is draft + replace.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/CONTRIBUTING.md`
- **Purpose:** Contributor and maintainer process guide.
- **Important symbols/config:** Requirements for tests, coverage non-regression, benchmark checks via `benchstat`, squash-merge policy, release checklist.
- **Dependencies:** GitHub PR workflow, Go tooling, `ci.sh`.
- **Integration role:** Encodes project quality gate assumptions reflected in scripts/config.
- **Risks:** As single-maintainer project, process latency and policy drift are explicit constraints.
- **Study notes:** Performance regression scrutiny is a major theme, not just correctness.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/Dockerfile`
- **Purpose:** Minimal runtime image for CLI tools.
- **Important symbols/config:** `FROM scratch`; copies `tomll`, `tomljson`, `jsontoml` into `/bin`.
- **Dependencies:** Prebuilt static binaries from GoReleaser.
- **Integration role:** Enables `docker run ... tomljson` workflow in README.
- **Risks:** No shell/CA certs/debug tools in `scratch`; binary incompatibility if CGO/static assumptions break.
- **Study notes:** PATH is expanded to include `/bin`, enabling direct tool invocation.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/LICENSE`
- **Purpose:** MIT license grant/disclaimer.
- **Important symbols/config:** Permissive redistribution/modification with notice retention.
- **Dependencies:** None (legal text).
- **Integration role:** Allows vendoring in Podman test tooling with minimal legal friction.
- **Risks:** Must preserve copyright/license text.
- **Study notes:** Copyright range shown for v2 era.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/README.md`
- **Purpose:** User-facing feature/API/tooling documentation.
- **Important symbols/config:** TOML v1.0 support, `Unmarshal`/`Marshal`, strict mode, local date/time types, migration notes v1→v2, CLI tools, Docker usage.
- **Dependencies:** Go modules, pkg.go.dev docs, GHCR package.
- **Integration role:** Canonical behavior contract for vendored library usage.
- **Risks:** Benchmarks and migration expectations may age; behavioral differences from v1 are numerous and consequential.
- **Study notes:** Key compatibility stance: mimic `encoding/json` semantics where possible.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/SECURITY.md`
- **Purpose:** Security support policy and disclosure channel.
- **Important symbols/config:** Supports latest `2.x`; report via `security@pelletier.codes`.
- **Dependencies:** Maintainer response process.
- **Integration role:** Defines vulnerability reporting path for consumers.
- **Risks:** Side-project capacity may affect response timing.
- **Study notes:** Explicitly no support for 1.x/0.x.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/ci.sh`
- **Purpose:** Unix CI helper for coverage/benchmark workflows.
- **Important symbols/config:** `coverage` and `benchmark` commands; `-d` comparison mode; `-a` cross-library benchmark mode; HTML table generation via embedded Python.
- **Dependencies:** `go`, `git`, `benchstat`, `bc`, `python3`, shell utilities.
- **Integration role:** Operationalizes quality/performance policies from CONTRIBUTING/README.
- **Risks:** Shell portability differences (GNU/BSD variants handled partially); reliance on external tools can fail silently in constrained environments.
- **Study notes:** Uses `git worktree` to compare branches without mutating current tree.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/decode.go`
- **Purpose:** Low-level parsing/conversion of TOML scalar lexical forms into Go primitives/types.
- **Important symbols/config:** `parseInteger`, `parseFloat`, `parseLocalDate`, `parseLocalTime`, `parseLocalDateTime`, `parseDateTime`; underscore validation; leap year/date validity helpers.
- **Dependencies:** `strconv`, `time`, `math`, `unstable.NewParserError`.
- **Integration role:** Core conversion layer used by unmarshaler and `Local*` text parsers.
- **Risks:** Edge-case parsing correctness (underscores, timezone offsets, fractional truncation) directly affects spec compliance and security robustness.
- **Study notes:** Intentionally truncates fractional seconds beyond 9 digits; validates formatting aggressively before conversion.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/config:** Declares package `toml` with short description.
- **Dependencies:** Go doc tooling.
- **Integration role:** Minimal package-level documentation anchor.
- **Risks:** None material.
- **Study notes:** Real API narrative lives mostly in README + GoDoc comments.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/errors.go`
- **Purpose:** Structured decode error model and contextual rendering.
- **Important symbols/config:** `DecodeError`, `StrictMissingError`, `wrapDecodeError`, `Position()`, `Key()`, context-line extraction helpers.
- **Dependencies:** `unstable.ParserError`, internal `danger.SubsliceOffset`.
- **Integration role:** Converts parser-level errors into user-facing diagnostics used by decode APIs and strict mode.
- **Risks:** Incorrect byte-offset handling would misreport locations; contextual formatting cost may be nontrivial on large docs.
- **Study notes:** Strict mode aggregates multiple missing-field errors with per-field context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/localtime.go`
- **Purpose:** TOML local temporal data types and text marshal/unmarshal behavior.
- **Important symbols/config:** `LocalDate`, `LocalTime`, `LocalDateTime`; `AsTime`, `String`, `MarshalText`, `UnmarshalText`.
- **Dependencies:** `time`, `parseLocal*` routines, `unstable.NewParserError`.
- **Integration role:** Public API for timezone-independent TOML date/time semantics.
- **Risks:** Precision/format interpretation mistakes can alter round-trip behavior.
- **Study notes:** `LocalTime.String()` uses `Precision` to control fractional output width.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/marshaler.go`
- **Purpose:** Reflection-based TOML encoder and formatting logic.
- **Important symbols/config:** `Marshal`, `Encoder`, options setters (`SetTablesInline`, `SetArraysMultiline`, `SetIndentSymbol`, `SetIndentTables`, unstable `SetMarshalJsonNumbers`); struct tag parsing; table/array-table decisions; string/key quoting.
- **Dependencies:** `reflect`, `encoding.TextMarshaler`, `json.Number`, `time`, internal `characters`.
- **Integration role:** Main serialization engine for library and CLI conversion tools.
- **Risks:** Complex reflection + tag behavior can produce subtle compatibility regressions; map iteration sorted by key but struct order preserved by declaration.
- **Study notes:** Nil pointers are encoded as zero values of element type; root `TextMarshaler` is intentionally rejected.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/strict.go`
- **Purpose:** Strict decoding tracker for unknown/missing fields/tables.
- **Important symbols/config:** `strict` struct, hooks `Enter*`/`Exit*`, `MissingField`, `MissingTable`, aggregated `Error`.
- **Dependencies:** internal `tracker.KeyTracker`, `danger.BytesRange`, `unstable.ParserError`.
- **Integration role:** Backs `Decoder.DisallowUnknownFields()` behavior.
- **Risks:** Key-tracking mistakes would misattribute strict errors.
- **Study notes:** Errors are collected during traversal, then transformed to `StrictMissingError` at end.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/toml.abnf`
- **Purpose:** Formal grammar reference for TOML syntax.
- **Important symbols/config:** ABNF productions for strings, numbers, date-time, arrays, tables, inline tables, array tables.
- **Dependencies:** RFC 5234 notation; TOML spec semantics.
- **Integration role:** Human-readable spec baseline used for parser/test reasoning.
- **Risks:** Grammar text can lag implementation/spec edge semantics.
- **Study notes:** Comments note that semantic validation still required beyond grammar match.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/types.go`
- **Purpose:** Shared reflected type singletons for fast type checks.
- **Important symbols/config:** `timeType`, `textMarshalerType`, `textUnmarshalerType`, `mapStringInterfaceType`, `sliceInterfaceType`, `stringType`.
- **Dependencies:** `reflect`, `encoding`, `time`.
- **Integration role:** Used across marshal/unmarshal for dispatch decisions.
- **Risks:** Centralized type assumptions affect many code paths if changed.
- **Study notes:** Keeps repetitive `reflect.TypeOf` construction out of hot paths.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/unmarshaler.go`
- **Purpose:** Reflection-based TOML decoder from parser AST into Go values.
- **Important symbols/config:** `Unmarshal`, `Decoder` (`DisallowUnknownFields`, unstable `EnableUnmarshalerInterface`), `decoder` state machine (`seen` tracker, table/array-table handlers, stashed expressions), type coercion logic, struct-field cache (`globalFieldPathsCache`).
- **Dependencies:** `unstable.Parser`, internal `danger` and `tracker`, `reflect`, `encoding.TextUnmarshaler`, `time`, numeric parsers from `decode.go`.
- **Integration role:** Core deserialization path for all library consumers and tools.
- **Risks:** High complexity in table/array-table navigation and interface handling; reflection cache correctness/thread-safety is critical; strict mode interaction can hide/raise compatibility issues.
- **Study notes:** Decoding into `interface{}` intentionally normalizes object values to `map[string]interface{}` (JSON-like behavior); array overflow into fixed arrays is ignored after capacity.

