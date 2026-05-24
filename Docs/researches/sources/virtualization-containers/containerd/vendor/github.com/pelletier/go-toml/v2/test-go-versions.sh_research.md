# Research: sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/test-go-versions.sh

Source group: `group-028946-479f33da0b4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/.dockerignore`
- Purpose: Excludes built CLI binaries from Docker build context.
- Important symbols/configuration: `cmd/tomll/tomll`, `cmd/tomljson/tomljson`.
- Dependencies: Docker build context behavior.
- Integration role: Keeps release/dev Docker contexts smaller and avoids accidentally copying host-built artifacts.
- Risks: Missing entries for other binaries (for example `jsontoml`) could still leak artifacts into context.
- Study notes: Complements `.gitignore` and release tooling; this is packaging hygiene, not runtime logic.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/.gitattributes`
- Purpose: Normalizes text handling and line endings for selected files.
- Important symbols/configuration: `* text=auto`; force LF for `benchmark/benchmark.toml` and `testdata/**`.
- Dependencies: Git attribute processing.
- Integration role: Prevents cross-platform line-ending drift that can break parser tests/benchmarks.
- Risks: If new fixtures are added outside targeted paths, they may not get LF normalization.
- Study notes: Especially relevant for syntax-sensitive TOML fixtures.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/.gitignore`
- Purpose: Ignores generated binaries, fuzz artifacts, distribution outputs, and test-result directories.
- Important symbols/configuration: ignores `fuzz/`, `dist`, `tests/`, `test-results`, CLI binary paths.
- Dependencies: Git ignore rules.
- Integration role: Keeps repository clean during local CI, fuzzing, and release runs.
- Risks: Broad ignores like `tests/` may hide unintended local files from review.
- Study notes: Aligns with scripts that produce `test-results/`.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/.golangci.toml`
- Purpose: Defines lint/format policy for code quality.
- Important symbols/configuration: `version = "2"`, explicit linter allowlist, `lll.line-length=150`, formatter set (`gci`, `gofmt`, `gofumpt`, `goimports`), exclusion rules for tests/main/internal.
- Dependencies: `golangci-lint`, formatter tools.
- Integration role: Encodes maintainers’ style/safety expectations used by contributors and CI.
- Risks: Large enabled-linter set can create maintenance friction and version-coupling with CI.
- Study notes: `default-signifies-exhaustive=true` affects enum/switch style expectations.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/.goreleaser.yaml`
- Purpose: Release automation for three CLI tools plus container images/checksums.
- Important symbols/configuration: builds for `tomll`, `tomljson`, `jsontoml`; multi-arch targets; `CGO_ENABLED=0`; injected ldflags version metadata; `tar.xz` archives; Docker images under `ghcr.io/pelletier/go-toml`; draft GitHub releases.
- Dependencies: GoReleaser, Go toolchain, GitHub Releases, GHCR.
- Integration role: Produces distributable binaries/images independent from library consumers.
- Risks: Target matrix drift or ldflag key mismatch can break metadata/version reporting.
- Study notes: `universal_binaries` supports macOS fat binaries; `announce.skip: true` disables announcer stage.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/AGENTS.md`
- Purpose: AI-agent contribution policy mirroring contributor standards.
- Important symbols/configuration: strict BC rule, mandatory regression tests, coverage non-regression, benchmark checks, lint/version parity with CI.
- Dependencies: References `CONTRIBUTING.md`, `go test`, `benchstat`, `golangci-lint`.
- Integration role: Governance document for automated contributors.
- Risks: Potential divergence from real CI config if not maintained with workflows.
- Study notes: Emphasizes “why” in commit messages and no performance regressions.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/CONTRIBUTING.md`
- Purpose: Full contributor and maintainer workflow guide.
- Important symbols/configuration: local test commands, coverage/benchmark workflow, multi-Go-version testing script, release/merge checklists.
- Dependencies: GitHub issues/discussions/actions, Docker, benchstat, Go tools.
- Integration role: Defines project process guardrails around code correctness/perf/docs.
- Risks: Stated Go version ranges may lag code reality over time.
- Study notes: Documents policy that CI may not auto-run on PRs until maintainer action.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/Dockerfile`
- Purpose: Minimal runtime image packaging CLI binaries.
- Important symbols/configuration: `FROM scratch`, sets `PATH`, copies `tomll`, `tomljson`, `jsontoml` to `/bin`.
- Dependencies: Requires statically linked binaries (consistent with `CGO_ENABLED=0` in release config).
- Integration role: Base image used for published tool container.
- Risks: No shell/certs/utilities in `scratch`; only direct binary execution works.
- Study notes: Tight coupling with GoReleaser docker stage artifact names.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/LICENSE`
- Purpose: MIT license terms for go-toml v2.
- Important symbols/configuration: permissive use/copy/modify/distribute rights with notice preservation.
- Dependencies: None (legal metadata).
- Integration role: Enables vendoring/redistribution in projects like containerd.
- Risks: Must preserve copyright/license text in redistributions.
- Study notes: Standard MIT warranty/liability disclaimer.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/README.md`
- Purpose: Primary user-facing docs for API behavior, features, migration, tools.
- Important symbols/configuration: `Marshal`/`Unmarshal` usage, strict mode, local date/time types, CLI tools, v1→v2 behavior changes.
- Dependencies: pkg.go.dev links, TOML spec, external alternatives for removed features.
- Integration role: Contract-level explanation of expected semantics and compatibility.
- Risks: Performance tables/tooling examples can become stale against current code.
- Study notes: Migration section is crucial for behavioral differences (interfaces, arrays, tags, quoting, struct order).

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/SECURITY.md`
- Purpose: Security support policy and reporting channel.
- Important symbols/configuration: supported `Latest 2.x`; contact `security@pelletier.codes`.
- Dependencies: Maintainer response process.
- Integration role: Defines vulnerability disclosure path for consumers.
- Risks: Single-contact model may delay handling if unavailable.
- Study notes: Explicitly marks 1.x/0.x unsupported.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/ci.sh`
- Purpose: Unix CI helper for coverage and benchmark workflows.
- Important symbols/configuration: commands `coverage` and `benchmark`; branch comparison modes (`-d`, `-a`, `-html`); worktree/tempdir orchestration; benchmark HTML table generation via embedded Python.
- Dependencies: bash, git worktree, go, benchstat, python3, sed/grep/diff/bc.
- Integration role: Maintainer/dev tooling behind coverage/perf claims and README benchmark table generation.
- Risks: heavy shell string parsing; environment-tool dependencies can fail silently across platforms.
- Study notes: Coverage intentionally filters fuzz/testsuite/tooling packages before reporting.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/decode.go`
- Purpose: Low-level TOML scalar/date-time parsing and validation utilities.
- Important symbols/configuration: `parseInteger`, `parseFloat`, base-specific integer parsers, underscore validators, `parseLocalDate/Time/DateTime`, `parseDateTime`, date validity helpers (`isLeap`, `daysIn`).
- Dependencies: `strconv`, `time`, `math`, `unstable.NewParserError`.
- Integration role: Core conversion layer used by unmarshaler and local-time text unmarshaling.
- Risks: strict format assumptions/panics rely on parser pre-validation; timezone and fraction truncation behavior must stay spec-consistent.
- Study notes: Fractional seconds >9 digits are accepted but truncated to nanoseconds.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/doc.go`
- Purpose: Package-level doc stub.
- Important symbols/configuration: `package toml`.
- Dependencies: Go doc tooling.
- Integration role: Minimal anchor for package documentation.
- Risks: No detailed package comment here; relies on README/pkg docs elsewhere.
- Study notes: Purely informational.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/errors.go`
- Purpose: Rich decode error model and contextual formatting.
- Important symbols/configuration: `DecodeError`, `StrictMissingError`, `Key`, `wrapDecodeError`, context-line extraction (`beforeLines`, `afterLines`), position helpers.
- Dependencies: `unstable.ParserError`, reflection for subslice pointer offset.
- Integration role: Converts parser/decode failures into actionable, human-readable diagnostics.
- Risks: `subsliceOffset` panics if highlight is not from same backing array; correctness depends on parser slice discipline.
- Study notes: `StrictMissingError.Unwrap()` supports joined-error style inspection.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/localtime.go`
- Purpose: TOML local date/time structs with text marshal/unmarshal helpers.
- Important symbols/configuration: `LocalDate`, `LocalTime`, `LocalDateTime`; `AsTime`, `String`, `MarshalText`, `UnmarshalText`.
- Dependencies: parse helpers from `decode.go`, `time`, `unstable` for parser errors.
- Integration role: Public typed representation for TOML local temporal values.
- Risks: `LocalTime` precision/formatting semantics can surprise if `Nanosecond` set with `Precision=0`.
- Study notes: `UnmarshalText` enforces full consumption (no trailing characters).

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/marshaler.go`
- Purpose: Reflection-based TOML encoder implementation.
- Important symbols/configuration: `Marshal`, `Encoder` and options (`SetTablesInline`, `SetArraysMultiline`, `SetIndentSymbol`, `SetIndentTables`, unstable `SetMarshalJSONNumbers`), tag parsing (`multiline`, `inline`, `omitempty`, `omitzero`, `commented`), map/struct/table/slice encoding paths.
- Dependencies: `reflect`, `encoding.TextMarshaler`, `json.Number`, `time`, internal `characters`.
- Integration role: Primary serialization engine for library and tools.
- Risks: Complex reflection paths increase edge-case risk (nil interfaces, pointer addressability, inline table invariants, numeric bounds).
- Study notes: Encodes structs in declaration order; map entries are sorted by key for stable output.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/strict.go`
- Purpose: Strict-mode tracker for unknown/missing fields/tables during decode.
- Important symbols/configuration: `strict` struct with key tracker, `MissingField`, `MissingTable`, `Error`, `keyLocation`.
- Dependencies: `internal/tracker`, `unstable` node metadata and parser errors.
- Integration role: Backend for `Decoder.DisallowUnknownFields()`.
- Risks: `keyLocation` assumes key iterator non-empty and valid raw ranges; misuse would panic.
- Study notes: Stores parser errors first, then wraps into `DecodeError` at end for contextual output.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/test-go-versions.sh`
- Purpose: Docker-based compatibility test matrix across many Go versions.
- Important symbols/configuration: version list `1.11`–`1.26`, parallel/sequential modes, timeout/output controls, per-version Dockerfile generation, summary and “lowest continuous supported version” logic, exit based on latest versions.
- Dependencies: bash, docker daemon, rsync, timeout, sort, sed.
- Integration role: Supplemental compatibility signal beyond normal CI matrix.
- Risks: Version list/docs may outrun actual Go availability; heavy Docker usage can be expensive/flaky in constrained envs.
- Study notes: For `<1.21`, script rewrites `go.mod` but still expects failures if newer stdlib APIs are used.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/toml.abnf`
- Purpose: Formal TOML grammar reference (ABNF).
- Important symbols/configuration: token/production rules for keys, values, strings, numbers, datetime, arrays, tables.
- Dependencies: RFC 5234 notation; TOML spec semantics.
- Integration role: Specification artifact guiding parser behavior and validation expectations.
- Risks: Grammar can permit syntactically valid-but-semantically-invalid docs; parser must add semantic checks.
- Study notes: Useful for verifying edge cases around strings, number underscores, and table syntax.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/types.go`
- Purpose: Shared reflection type handles and small interfaces.
- Important symbols/configuration: `isZeroer` interface; cached `reflect.Type` vars (`timeType`, `textMarshalerType`, `textUnmarshalerType`, `isZeroerType`, `mapStringInterfaceType`, etc.).
- Dependencies: `reflect`, `encoding`, `time`.
- Integration role: Centralizes type checks used by marshaler/unmarshaler hot paths.
- Risks: None major; incorrect shared type constants would cascade broadly.
- Study notes: `isZeroerType` underpins `omitzero` custom semantics in encoder.

## `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/unmarshaler.go`
- Purpose: Reflection-based TOML decoder from parser AST into Go values.
- Important symbols/configuration: `Unmarshal`, `Decoder` options (`DisallowUnknownFields`, unstable `EnableUnmarshalerInterface`), root expression handlers (`handleTable`, `handleArrayTable`, `handleKeyValue`), scalar unmarshal methods, struct field-path caching via `atomic.Value`, map-key conversion (`keyFromData`), strict-mode integration.
- Dependencies: `unstable` parser/AST, `internal/tracker`, `reflect`, `encoding.TextUnmarshaler`, `time`, numeric parsing helpers from `decode.go`.
- Integration role: Core deserialization engine and API behavior source-of-truth.
- Risks: Highly stateful decode flow (stashing/skipping/array indexes) can produce subtle bugs on nested mixed structures; custom unmarshaler interface is explicitly unstable.
- Study notes: Follows `encoding/json`-style interface/object behavior and case-insensitive struct field matching with cached lookup.

