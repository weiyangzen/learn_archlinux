# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/deprecation_support.go

Source group: `group-035397-0889b52ea655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/around_node.go`
- **Purpose:** Normalizes multiple user-facing `AroundNode` callback shapes into one runtime form (`AroundNodeFunc`) plus source location metadata.
- **Important symbols/config:** `AroundNodeAllowedFuncs` (generic constraint), `AroundNode(...)`, `AroundNodeDecorator`, `AroundNodes.Clone/Append`.
- **Dependencies:** Go `context`; local `CodeLocation`.
- **Integration role:** Lets DSL/decorator parsing accept ergonomic callback variants while preserving a single execution contract for scheduler/runtime.
- **Risks:** `AroundNode` panics on `nil` callback; wrapping behavior can hide context mutation order bugs if callers misunderstand `func(context.Context) context.Context` semantics.
- **Study notes:** `AroundNodes` methods are immutable-style (return copied slices), reducing aliasing issues across tree construction phases.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/code_location.go`
- **Purpose:** Captures call-site metadata (`file:line`, optional stack trace/custom message) and prunes framework/runtime frames.
- **Important symbols/config:** `CodeLocation`, `MarkAsHelper`, `NewCodeLocation*`, `PruneStack`, global `clLocator`.
- **Dependencies:** `runtime`, `runtime/debug`, `regexp`, `os`, `sync`.
- **Integration role:** Underpins error reporting, deprecation reporting, and timeline diagnostics across the entire Ginkgo type system.
- **Risks:** `addHelper` uses manual unlock/relock with deferred unlock (correct but subtle); `ContentsOfLine` reads full file each call (potential overhead on frequent formatting paths).
- **Study notes:** `GINKGO_PRUNE_STACK=FALSE` disables stack pruning for deep debugging; helper marking is name-based after PC resolution.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/config.go`
- **Purpose:** Defines suite/reporter/CLI/go-flags config models, default constructors, flag registries, validation, and arg generation.
- **Important symbols/config:** `SuiteConfig`, `ReporterConfig`, `CLIConfig`, `GoFlagsConfig`, `VetConfig`, `VetAndInitializeCLIAndGoConfig`, `Generate*Args`, large `GinkgoFlags` registries.
- **Dependencies:** Go `flag`, `runtime`, `time`, `filepath`, `os`, `strings`; local parsers/errors/flag machinery.
- **Integration role:** This is the configuration nexus linking CLI parsing, in-process suite behavior, reporting output, and `go test` compile/run invocation.
- **Risks:** Many deprecated aliases increase compatibility surface; conflicting verbosity relies on vetting path (`Verbosity()` alone prefers `Verbose` before `VeryVerbose` if both set).
- **Study notes:** Enforces filename-only profile outputs (directory via `--output-dir`), and auto-enables coverage when related knobs are set.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/deprecated_types.go`
- **Purpose:** Back-compat type aliases/structs for v1 custom reporter ecosystem during v2 migration.
- **Important symbols/config:** `DeprecatedSuiteSummary`, `DeprecatedSpecSummary`, `DeprecatedSpecFailure`, `DeprecatedSpecMeasurement`, aliases (`SuiteSummary`, etc.).
- **Dependencies:** local enums/state types, `time`, `strconv`.
- **Integration role:** Shields older consumer code from immediate breakage while steering users toward newer reporting APIs.
- **Risks:** Deprecated summaries intentionally diverge from newer richer report model; helper methods like `TimedOut()` returning constant `false` can mislead legacy consumers.
- **Study notes:** Mostly compatibility shims, not core runtime path.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/deprecation_support.go`
- **Purpose:** Defines deprecation catalog and tracker with optional environment-based suppression.
- **Important symbols/config:** `Deprecation`, `Deprecations` factory methods, `DeprecationTracker`, `ACK_GINKGO_DEPRECATIONS`, `SemVer` parsing/compare.
- **Dependencies:** `os`, `sync`, `unicode`, `strings`, `strconv`, local `formatter`, `CodeLocation`, `VERSION`.
- **Integration role:** Central mechanism for collecting and rendering migration warnings during CLI/runtime usage.
- **Risks:** `ParseSemVer` is permissive (non-numeric trimmed), so odd env values may parse unexpectedly rather than fail hard.
- **Study notes:** Tracker stores deprecation keyed by full struct, so same message with different doc/version fields is treated as distinct entry.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/enum_support.go`
- **Purpose:** Shared enum string/JSON mapping helper.
- **Important symbols/config:** `EnumSupport`, `NewEnumSupport`, `String`, `UnmarshJSON`, `MarshJSON`.
- **Dependencies:** `encoding/json`.
- **Integration role:** Used by multiple typed enums (`NodeType`, `SpecState`, `ReportEntryVisibility`, etc.) to standardize string forms and JSON behavior.
- **Risks:** Unknown enum strings decode to zero value silently; typo `UnmarshJSON` is API-internal but easy to misread.
- **Study notes:** Out-of-range enum marshal returns JSON `null`, not fallback string.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/errors.go`
- **Purpose:** Canonical error factory layer for DSL misuse, config violations, parsing issues, and runtime/reporting failures.
- **Important symbols/config:** `GinkgoError` formatter-backed `Error()`, global `GinkgoErrors` with many constructor methods.
- **Dependencies:** `fmt`, `reflect`, `strings`, local `formatter`, `CodeLocation`, `NodeType`, etc.
- **Integration role:** Provides consistent, documentation-linked diagnostics consumed throughout parser, validator, and runtime code paths.
- **Risks:** Very large surface area is hard to keep text/docs synchronized; some messages include minor typos and legacy wording.
- **Study notes:** Formatting includes source-line extraction from `CodeLocation` for higher signal failure output.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/file_filter.go`
- **Purpose:** Parses and evaluates file/line filters for focus/skip behavior.
- **Important symbols/config:** `ParseFileFilters`, `FileFilter`, `LineFilter`, `Matches` methods.
- **Dependencies:** `regexp`, `strconv`, `strings`, local `GinkgoErrors`.
- **Integration role:** Used by config vetting and runtime spec selection (`--focus-file`, `--skip-file`).
- **Risks:** Compiles regex directly; malformed regex returns raw compile error in this function (while dedicated wrapper error exists elsewhere), creating mixed error shapes.
- **Study notes:** Line ranges are half-open in matching (`Min <= line < Max`), so single line is encoded as `[line, line+1)`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/flags.go`
- **Purpose:** Generic flag schema, binding, usage rendering, deprecation detection, completion, and reverse arg generation.
- **Important symbols/config:** `GinkgoFlag`, `GinkgoFlagSet`, `bindFlagSet`, `GenerateFlagArgs`, `valueAtKeyPath`, sectioned usage machinery.
- **Dependencies:** `flag`, `reflect`, `time`, `io`, `strings`, `fmt`, local `formatter`, deprecation tracker.
- **Integration role:** Core plumbing enabling config structs in `config.go` to map to CLI/test flags and back to reproducible invocation arguments.
- **Risks:** Reflection-based key-path binding can fail at runtime if paths drift; silent semantics around bool export (`only true flags emitted`) matter for reproducibility assumptions.
- **Study notes:** Supports both owned and attached flagsets (`go test` piggyback), and tracks deprecated aliases by visited flag names.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/label_filter.go`
- **Purpose:** Implements label filter language (tokenizer, precedence parser, AST, evaluator) including set-operations and regex matching.
- **Important symbols/config:** `ParseLabelFilter`, `MustParseLabelFilter`, token enum/tree (`lfToken`, `treeNode`), set ops (`containsAny`, `isSubsetOf`, etc.), `ValidateAndCleanupLabel`.
- **Dependencies:** `regexp`, `strings`, `fmt`, local `GinkgoErrors`.
- **Integration role:** Powers `--label-filter` and spec-level label matching in report/query APIs.
- **Risks:** Custom parser complexity is high (many edge-case branches); permissive lowercasing/trim rules can differ from user expectations on case-sensitive semantics.
- **Study notes:** Comma acts as OR; `key: op arg` syntax supports brace-wrapped arguments; regex allowed for label matching but not set-operation arguments.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/report_entry.go`
- **Purpose:** Models user-added report entries and provides stable string/JSON/gob serialization behavior for parallel transport and report persistence.
- **Important symbols/config:** `ReportEntryValue`, `WrapEntryValue`, `ReportEntry`, `ReportEntryVisibility` enum + helpers.
- **Dependencies:** `encoding/json`, `fmt`, `time`, local `CodeLocation`, `TimelineLocation`, `EnumSupport`.
- **Integration role:** Connects `AddReportEntry` runtime data to console rendering and machine-readable reports.
- **Risks:** JSON round-trip can lose concrete Go types (decode to generic maps/interfaces); string representation depends on runtime object state at marshal time.
- **Study notes:** `ColorableStringer` takes precedence over `fmt.Stringer`, enabling richer console formatting.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/semver_filter.go`
- **Purpose:** Parses suite/spec semantic-version filter strings and validates semver constraints.
- **Important symbols/config:** `ParseSemVerFilter`, `MustParseSemVerFilter`, `ValidateAndCleanupSemVerConstraint`, `SemVerFilter` closure.
- **Dependencies:** `github.com/Masterminds/semver/v3`, `strings`, `fmt`, local `GinkgoErrors`.
- **Integration role:** Used by suite filtering (`--sem-ver-filter`) and report matching APIs.
- **Risks:** Missing requested version for a component behaves as unconstrained (passes), which may surprise users expecting strict failure.
- **Study notes:** Supports global version and component-specific `component=version` entries in one comma-separated expression.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/types.go`
- **Purpose:** Primary domain model for execution/reporting: suite/spec reports, failures, timeline events, enums, and helper selectors/aggregations.
- **Important symbols/config:** `Report`, `SpecReport`, `Failure`, `ProgressReport`, `NodeType`, `SpecState`, `SpecEventType`, `Timeline`, `GINKGO_TIME_FORMAT`, `GINKGO_FOCUS_EXIT_CODE`.
- **Dependencies:** `encoding/json`, `sort`, `slices`, `strings`, `time`, `os`; local `EnumSupport`, label/semver filters, report entry types.
- **Integration role:** Central contract shared across runner, reporters, parallel aggregation, and external consumers of JSON reports.
- **Risks:** Large multi-responsibility file increases coupling; API behavior depends on zero-value semantics and bitmask enums, so accidental zero/default values can hide state bugs.
- **Study notes:** Custom `SpecReport.MarshalJSON` suppresses empty substructures; timeline is merged then sorted by `TimelineLocation.Order`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/types/version.go`
- **Purpose:** Defines package version constant.
- **Important symbols/config:** `const VERSION = "2.29.0"`.
- **Dependencies:** none.
- **Integration role:** Used in deprecation reporting (`ACK_GINKGO_DEPRECATIONS` guidance) and likely CLI/version display paths.
- **Risks:** Single source of truth must stay synced with upstream vendored release.
- **Study notes:** Confirms this vendored Ginkgo types package corresponds to v2.29.0.

