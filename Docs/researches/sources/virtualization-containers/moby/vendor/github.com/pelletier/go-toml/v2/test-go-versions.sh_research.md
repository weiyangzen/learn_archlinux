# Research: sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/test-go-versions.sh

Source group: `group-033877-4f3381495388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/.dockerignore`
- **Purpose:** Keeps local-built CLI binaries (`cmd/tomll/tomll`, `cmd/tomljson/tomljson`) out of Docker build context.
- **Important config:** Two explicit path exclusions only.
- **Dependencies:** Docker build context rules.
- **Integration role:** Reduces image build context size/noise for go-toml tool images.
- **Risks:** If new binaries are added and not ignored, context bloat or accidental inclusion.
- **Study notes:** Minimal and targeted; paired with `Dockerfile` and `.goreleaser.yaml` tooling flow.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/.gitattributes`
- **Purpose:** Normalizes text handling across platforms.
- **Important config:** `* text=auto`, plus forced LF for benchmark and testdata files.
- **Dependencies:** Git attribute/eol behavior.
- **Integration role:** Prevents CRLF/LF churn in fixtures and benchmark inputs.
- **Risks:** Missing patterns for new fixture dirs can reintroduce line-ending diffs.
- **Study notes:** Important for deterministic parser tests.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/.gitignore`
- **Purpose:** Ignores build artifacts, fuzz outputs, generated tests/results.
- **Important config:** Excludes CLI binaries, `dist`, `tests/`, `test-results`, `fuzz/`.
- **Dependencies:** Git ignore rules.
- **Integration role:** Keeps repo clean for CI and contributor workflows.
- **Risks:** Overbroad paths like `tests/` can hide useful tracked content if conventions change.
- **Study notes:** Aligned with scripts that emit `test-results`.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/.golangci.toml`
- **Purpose:** Defines strict lint/format policy.
- **Important symbols/config:** `version = "2"`, `default = "none"` then explicit linter allowlist; formatter set (`gci`, `gofmt`, `gofumpt`, `goimports`); exclusion rules for tests/main/internal revive cases.
- **Dependencies:** `golangci-lint` v2 config schema.
- **Integration role:** Quality gate for contributions and CI consistency.
- **Risks:** Large lint surface can increase false positives and maintenance overhead.
- **Study notes:** Exclusions are narrow and intentional; useful map for expected style.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/.goreleaser.yaml`
- **Purpose:** Release automation for CLI tools and container image.
- **Important symbols/config:** Three builds (`tomll`, `tomljson`, `jsontoml`), multi-OS/arch targets, `CGO_ENABLED=0`, ldflags version stamping, tar.xz archives, Docker image templates, draft GitHub release.
- **Dependencies:** Goreleaser, Go toolchain, GHCR, GitHub releases.
- **Integration role:** Produces distributable binaries/images for go-toml tools.
- **Risks:** Target matrix drift and release-template mistakes can break packaging or tagging.
- **Study notes:** `Dockerfile` expects binaries at build time; this config is primary producer.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/AGENTS.md`
- **Purpose:** AI-agent contribution guardrails derived from CONTRIBUTING.
- **Important rules:** Backward compatibility, mandatory tests/coverage, benchmark checks, lint/version parity, commit-message quality.
- **Dependencies:** `go test`, `benchstat`, `golangci-lint`.
- **Integration role:** Process policy for automated contributors.
- **Risks:** Can diverge from canonical CONTRIBUTING if not kept synced.
- **Study notes:** Operational summary, not source-of-truth specification.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/CONTRIBUTING.md`
- **Purpose:** Canonical contributor process and maintainer release guidance.
- **Important config/process:** Test command expectations, coverage non-regression, benchmark workflow with `benchstat`, compatibility script references, release checklist.
- **Dependencies:** Go, GitHub Actions, Docker (for multi-Go tests), benchstat.
- **Integration role:** Defines expected engineering quality and release mechanics.
- **Risks:** Mentions very wide Go version test range; actual code may require newer stdlib features.
- **Study notes:** Useful for understanding why CI helper scripts exist.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/Dockerfile`
- **Purpose:** Minimal runtime image for the three CLI tools.
- **Important config:** `FROM scratch`, adds binaries under `/bin`, extends `PATH`.
- **Dependencies:** Statically linked binaries from build pipeline.
- **Integration role:** Artifact consumed via `ghcr.io/pelletier/go-toml`.
- **Risks:** `scratch` images have no shell/CA roots; any runtime expectation beyond raw binary execution fails.
- **Study notes:** Works because goreleaser sets `CGO_ENABLED=0`.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/LICENSE`
- **Purpose:** MIT license grant and disclaimer.
- **Important symbols/config:** Standard MIT rights and liability disclaimer.
- **Dependencies:** None (legal metadata).
- **Integration role:** Governs vendoring/redistribution terms in Moby.
- **Risks:** None technically; compliance requires preserving notice.
- **Study notes:** Confirms permissive redistribution.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/README.md`
- **Purpose:** User-facing API/features docs, migration notes, tooling docs.
- **Important symbols/config:** `Unmarshal`, `Marshal`, strict mode, `DecodeError`, local date/time types, tool commands, v1→v2 behavior changes.
- **Dependencies:** Links to pkg.go.dev, TOML spec, Docker image, external alternatives.
- **Integration role:** Primary behavior contract reference for maintainers/users.
- **Risks:** Benchmark claims can stale; migration behavior details must track implementation.
- **Study notes:** Strong map of intended semantics; cross-check with `decode.go`/`unmarshaler.go` and `marshaler.go`.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/SECURITY.md`
- **Purpose:** Vulnerability reporting policy and support window.
- **Important config:** Supports latest 2.x only; contact `security@pelletier.codes`.
- **Dependencies:** Maintainer response process.
- **Integration role:** Security disclosure channel for this vendored dependency.
- **Risks:** Single-maintainer capacity may affect response latency.
- **Study notes:** No CVE process details beyond email channel.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/ci.sh`
- **Purpose:** Unix CI helper for coverage and benchmark comparisons.
- **Important symbols/config:** Commands `coverage`/`benchmark`; branch comparison mode (`-d`), cross-lib benchmark mode (`-a`), HTML table generation via embedded Python.
- **Dependencies:** `go`, `git worktree`, `benchstat`, `bc`, `sed`, `grep`, `python3`.
- **Integration role:** Local pre-PR quality/perf validation and README benchmark table generation.
- **Risks:** Script portability quirks (`mktemp`, tooling availability), mutable worktree handling.
- **Study notes:** Encodes project’s performance and coverage non-regression culture.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/decode.go`
- **Purpose:** Core lexical/value parsing helpers for numbers, dates, times, floats, underscore rules, date validity.
- **Important symbols/config:** `parseInteger`, `parseFloat`, `parseLocalDate/Time/DateTime`, underscore scrubbers, leap-year/date checks, timezone parsing.
- **Dependencies:** `strconv`, `time`, `math`, `unstable.NewParserError`.
- **Integration role:** Shared low-level conversion engine used by unmarshaler logic.
- **Risks:** Subtle edge-case correctness (underscores, fractional truncation, timezone offsets) and panic assumptions on prior parser validation.
- **Study notes:** Fractional second truncation >9 digits is intentional; error messages are user-facing.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/doc.go`
- **Purpose:** Package declaration and top-level brief docs.
- **Important symbols/config:** `package toml`.
- **Dependencies:** Go doc tooling.
- **Integration role:** Entry-point package doc anchor.
- **Risks:** None.
- **Study notes:** Minimal; substantive docs live in README and exported comments.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/errors.go`
- **Purpose:** Rich decode error model and contextual rendering.
- **Important symbols/config:** `DecodeError`, `StrictMissingError`, `Key`, `wrapDecodeError`, context extraction (`beforeLines`, `afterLines`, `positionAtEnd`), `subsliceOffset`.
- **Dependencies:** `unstable.ParserError`, `reflect`, string/format utilities.
- **Integration role:** Converts parser/strict issues into actionable diagnostics for callers.
- **Risks:** `subsliceOffset` panics if highlight slice isn’t from same backing array; context formatting must stay byte-accurate.
- **Study notes:** Implements `Unwrap() []error` for joined strict-field errors.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/localtime.go`
- **Purpose:** TOML local date/time domain types and text marshaling support.
- **Important symbols/config:** `LocalDate`, `LocalTime`, `LocalDateTime`; `AsTime`, `String`, `MarshalText`, `UnmarshalText`.
- **Dependencies:** `time`, `unstable.NewParserError`, parse helpers from `decode.go`.
- **Integration role:** Type-safe mapping for TOML local temporal values.
- **Risks:** Precision/format assumptions; `UnmarshalText` rejects trailing bytes.
- **Study notes:** `LocalTime.String()` handles precision-vs-nanosecond behavior explicitly.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/marshaler.go`
- **Purpose:** Main TOML encoder implementation.
- **Important symbols/config:** `Marshal`, `Encoder` options (`SetTablesInline`, `SetArraysMultiline`, `SetIndentSymbol`, `SetIndentTables`, unstable `SetMarshalJSONNumbers`), tag parsing (`multiline`, `inline`, `omitempty`, `omitzero`, `commented`), table/array encoding paths.
- **Dependencies:** `reflect`, `encoding.TextMarshaler`, `json.Number`, `time`, `internal/characters`.
- **Integration role:** Serializes Go values to TOML with behavior designed close to `encoding/json` where practical.
- **Risks:** Reflection complexity, panic path for invalid inline nested tables, omission semantics (`omitempty` vs `omitzero`) can surprise users.
- **Study notes:** Struct field caching is TODO in some paths; key sorting for maps gives stable output.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/strict.go`
- **Purpose:** Strict-mode tracking for unknown/missing fields/tables.
- **Important symbols/config:** `strict` state object, key tracking via `tracker.KeyTracker`, missing accumulation as `unstable.ParserError`, conversion to `StrictMissingError`.
- **Dependencies:** `internal/tracker`, `unstable`.
- **Integration role:** Plugs into decoder traversal to enforce `DisallowUnknownFields`.
- **Risks:** Assumes non-empty keys in `keyLocation` (panic otherwise); relies on raw offsets integrity.
- **Study notes:** Keeps document bytes for accurate highlight ranges.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/test-go-versions.sh`
- **Purpose:** Dockerized compatibility sweep across many Go versions with reporting.
- **Important symbols/config:** version matrix `1.11`–`1.26`, parallel/sequential modes, per-version container build+test, summary and “lowest continuous supported version,” exit status weighted toward most recent versions.
- **Dependencies:** `docker`, `rsync`, `timeout`, bash utilities.
- **Integration role:** Optional compatibility auditing tool beyond default CI.
- **Risks:** Heavy runtime cost; version claims can outpace actual upstream image/tool availability; old versions expected to fail for newer stdlib usage.
- **Study notes:** Exit policy is intentionally pragmatic (recent versions prioritized).

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/toml.abnf`
- **Purpose:** ABNF grammar reference for TOML syntax.
- **Important symbols/config:** Formal productions for keys, strings, numbers, dates/times, arrays, tables, inline tables, array tables.
- **Dependencies:** RFC5234 notation; TOML spec alignment.
- **Integration role:** Spec artifact guiding parser behavior and test expectations.
- **Risks:** Grammar-text drift versus implemented parser and TOML semantic constraints.
- **Study notes:** Comments acknowledge ABNF alone cannot capture all semantic invalidity checks.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/types.go`
- **Purpose:** Shared reflection type handles and small internal interface.
- **Important symbols/config:** `isZeroer` and cached `reflect.Type` vars (`timeType`, marshaler/unmarshaler types, map/slice/interface helpers).
- **Dependencies:** `reflect`, `encoding`, `time`.
- **Integration role:** Centralizes type checks used by marshaler/unmarshaler.
- **Risks:** Global type assumptions are low-risk but foundational.
- **Study notes:** Enables fast repeated interface/type branching without recomputing.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/unmarshaler.go`
- **Purpose:** Main TOML decoder implementation from parser AST into Go values.
- **Important symbols/config:** `Unmarshal`, `Decoder`, strict mode (`DisallowUnknownFields`), unstable custom decoder hook (`EnableUnmarshalerInterface`), root-expression handlers for key/table/array-table, reflection-based assignment, struct field-path cache, numeric bounds checks, time/local-time decoding rules.
- **Dependencies:** `unstable.Parser`, `internal/tracker`, `reflect`, `encoding.TextUnmarshaler`, parse helpers in `decode.go`.
- **Integration role:** Core deserialization engine and behavior contract implementation.
- **Risks:** Complex control flow (stash/skip states, array-table indexing, map/interface conversions), potential corner-case regressions, and subtle strict-mode interactions.
- **Study notes:** Strong `encoding/json` compatibility intent appears throughout (interface object decoding, case-insensitive field match, array overflow handling).

