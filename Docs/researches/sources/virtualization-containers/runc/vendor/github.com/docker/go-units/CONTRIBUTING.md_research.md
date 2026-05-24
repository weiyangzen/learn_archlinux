# Research: sources/virtualization-containers/runc/vendor/github.com/docker/go-units/CONTRIBUTING.md

Source group: `group-037104-e2781bd04dad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/CONTRIBUTING.md`
- **Purpose**: Contributor onboarding and contribution policy for vendored `go-units`, aligned with Docker project governance.
- **Important symbols/configuration**: Requires DCO sign-off line `Signed-off-by: ...`; recommends `git commit -s`.
- **Dependencies**: References upstream Docker governance docs (contributing, triage, review, branches/tags).
- **Integration role**: Process metadata for maintainability/compliance; not runtime code.
- **Risks**: If ignored, upstream contribution acceptance can fail; real-name requirement may affect contributor expectations.
- **Study notes**: Treat as upstream policy mirror, useful when patching vendored code and proposing upstream PRs.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/LICENSE`
- **Purpose**: Declares Apache-2.0 licensing terms for `go-units`.
- **Important symbols/configuration**: Standard Apache-2.0 clauses: copyright/patent grant, redistribution conditions, NOTICE handling, warranty disclaimer.
- **Dependencies**: Legal dependency for redistribution and modification practices.
- **Integration role**: Defines legal boundaries for shipping this vendored component in `runc`.
- **Risks**: Noncompliant redistribution (missing license/attribution/modified-file notices) creates legal exposure.
- **Study notes**: Check whether downstream packaging preserves LICENSE and required notices.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/MAINTAINERS`
- **Purpose**: Human+machine-readable maintainer registry for upstream project ownership.
- **Important symbols/configuration**: TOML sections `[Org]`, `[people]`, canonical keys, core maintainers list.
- **Dependencies**: Tied to Docker `opensource` maintainers compilation workflow.
- **Integration role**: Maintainer/contact metadata for escalation and governance; not runtime behavior.
- **Risks**: Stale maintainer data can slow reviews/security coordination.
- **Study notes**: Useful for identifying likely reviewers when preparing upstream fixes.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/README.md`
- **Purpose**: Minimal project description and entrypoint to API docs.
- **Important symbols/configuration**: GoDoc badge/link; license pointer.
- **Dependencies**: External documentation host (`godoc.org`).
- **Integration role**: Orientation only; no functional impact.
- **Risks**: Sparse detail; users must read source or GoDoc for behavior specifics.
- **Study notes**: Start here for scope, then inspect `size.go`, `duration.go`, `ulimit.go` for actual semantics.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/circle.yml`
- **Purpose**: Legacy CI definition for lint/format/static checks.
- **Important symbols/configuration**: Installs `golint`; runs `go vet ./...`, `golint ./...` (must be empty), and `gofmt -s -l .` (must be empty).
- **Dependencies**: Go toolchain, `golang.org/x/lint/golint`, old CircleCI config format.
- **Integration role**: Encodes historical quality gates for this vendored library.
- **Risks**: Likely obsolete in modern CI; `go get` behavior and `golint` deprecation can break reproducibility.
- **Study notes**: Good indicator of style expectations even if CI file is no longer active.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/duration.go`
- **Purpose**: Human-readable duration formatter (`HumanDuration`).
- **Important symbols/configuration**: `HumanDuration(time.Duration) string`; threshold ladder across seconds/minutes/hours/days/weeks/months/years; rounds hours via `int(d.Hours() + 0.5)`.
- **Dependencies**: Go stdlib `time`, `fmt`.
- **Integration role**: Presentation helper for logs/UI/messages where exact durations are unnecessary.
- **Risks**: Approximate, English-only strings; month/year approximations (`30`/`365` days) and mixed rounding/truncation can surprise callers.
- **Study notes**: Behavior is deterministic but intentionally coarse; do not use for precise interval reporting.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/size.go`
- **Purpose**: Convert between numeric byte sizes and human-readable size strings (decimal and binary).
- **Important symbols/configuration**:
  - Constants: decimal (`KB..PB`) and binary (`KiB..PiB`) multipliers.
  - Formatting APIs: `CustomSize`, `HumanSizeWithPrecision`, `HumanSize`, `BytesSize`.
  - Parsing APIs: `FromHumanSize` (SI map), `RAMInBytes` (binary map), internal `parseSize`.
  - Suffix maps: `decimalMap`, `binaryMap`; accepted forms include optional `b`/`ib`, case-insensitive.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`.
- **Integration role**: Core utility for CLI/config parsing and user-facing size output across container tooling.
- **Risks**:
  - `parseSize` uses float parsing then casts to `int64` (possible precision/truncation at large values or fractional inputs).
  - Suffix parser is permissive but limited to short suffixes (`<=3` chars).
  - TODO indicates pending refactor once older Go versions are dropped.
- **Study notes**: Distinguish SI (`kB`, base 1000) vs binary (`KiB`, base 1024) paths; error returns `-1` plus error for invalid input.

### `sources/virtualization-containers/runc/vendor/github.com/docker/go-units/ulimit.go`
- **Purpose**: Parse human-friendly ulimit strings and map them to syscall-oriented `Rlimit` structures.
- **Important symbols/configuration**:
  - Types: `Ulimit{Name, Hard, Soft}`, `Rlimit{Type, Hard, Soft}`.
  - Resource constants (`rlimitCPU`, `rlimitNofile`, etc.) and `ulimitNameMapping`.
  - APIs: `ParseUlimit`, `(*Ulimit).GetRlimit`, `(*Ulimit).String`.
  - Input grammar: `name=soft[:hard]`; validates known names and `soft <= hard` unless hard is `-1`.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`; avoids direct `syscall` constants for cross-platform build reasons.
- **Integration role**: Bridges user/container runtime configuration to numeric RLIMIT values.
- **Risks**:
  - `-1` sentinel semantics rely on later uint64 conversion; misuse can produce very large unsigned values if not interpreted correctly downstream.
  - Mapping is hardcoded; missing/disabled types (e.g., `as`) reflect runtime constraints.
  - Strict parser rejects extra separators/unknown names; caller must handle errors cleanly.
- **Study notes**: Critical path for resource-limit config validation; verify downstream code treats unsigned converted limits consistently with kernel expectations.

