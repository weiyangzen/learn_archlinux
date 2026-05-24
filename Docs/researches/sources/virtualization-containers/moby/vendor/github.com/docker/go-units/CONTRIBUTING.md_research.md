# Research: sources/virtualization-containers/moby/vendor/github.com/docker/go-units/CONTRIBUTING.md

Source group: `group-033307-7eefa18080be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/CONTRIBUTING.md`

- **Purpose**: Contributor workflow for `docker/go-units`; delegates most governance to Docker’s central contribution/review/branching docs.
- **Important symbols/configuration**: Enforces DCO-style sign-off line (`Signed-off-by: Real Name <email>`), recommends `git commit -s`.
- **Dependencies**: Social/process dependency on Docker project policies and `developercertificate.org` text.
- **Integration role**: Sets contribution gate expectations for this vendored library, helping downstream projects track provenance.
- **Risks**: Outbound links may drift; mismatch between local practice and upstream Docker process can block PR acceptance.
- **Study notes**: Treat as policy metadata, not runtime behavior; useful when updating vendored code or upstreaming fixes.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/LICENSE`

- **Purpose**: Apache-2.0 license grant and conditions for `go-units`.
- **Important symbols/configuration**: Standard Apache clauses: copyright/patent grant, redistribution conditions, NOTICE handling, warranty/liability disclaimer.
- **Dependencies**: Legal dependency on Apache License v2.0 terms.
- **Integration role**: Defines legal reuse boundaries for Moby’s vendored copy and derivative distribution.
- **Risks**: Compliance risk if NOTICE/attribution obligations are missed in redistribution.
- **Study notes**: No code impact, but mandatory for packaging/compliance audits.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/MAINTAINERS`

- **Purpose**: Machine-readable maintainer roster and org structure (TOML-like).
- **Important symbols/configuration**: `[Org."Core maintainers"]` list and `[people.*]` identity records (name/email/GitHub).
- **Dependencies**: Process dependency; compiled into `docker/opensource` maintainers data.
- **Integration role**: Ownership/source-of-truth for review routing and stewardship.
- **Risks**: Stale maintainer metadata can slow triage or misroute responsibility.
- **Study notes**: Useful for escalation/upstream contact, not used at runtime.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/README.md`

- **Purpose**: Minimal package overview: human-friendly unit conversions.
- **Important symbols/configuration**: Points to GoDoc as canonical API docs; states Apache-2.0 licensing.
- **Dependencies**: Documentation dependency on `godoc.org` links.
- **Integration role**: Entry point for developers consuming/understanding the vendored package.
- **Risks**: Sparse README means behavior details must be read from source/tests.
- **Study notes**: For precise semantics, inspect `duration.go`, `size.go`, `ulimit.go`.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/circle.yml`

- **Purpose**: Legacy CI checks for lint/format/static analysis.
- **Important symbols/configuration**: Runs `go vet`, `golint`, `gofmt -s -l`; fails if any output exists.
- **Dependencies**: `golang.org/x/lint/golint`, Go toolchain.
- **Integration role**: Encodes code-quality expectations for historical upstream CI.
- **Risks**: CircleCI config format/tooling may be obsolete; `golint` is deprecated in modern Go workflows.
- **Study notes**: Treat as style/quality signal, not necessarily active in current Moby CI.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/duration.go`

- **Purpose**: Convert `time.Duration` to coarse human-readable phrases.
- **Important symbols/configuration**: `HumanDuration(d time.Duration) string` with threshold ladder:
  - `<1s`, `1s`, `<60s`, `1m`, `<60m`, rounded hours (`+0.5`), then days/weeks/months/years.
- **Dependencies**: Go stdlib `time`, `fmt`.
- **Integration role**: User-facing display formatting (logs/CLI/status text) rather than precise timing math.
- **Risks**: Approximate units (30-day months, 365-day years); rounding behavior around hour boundaries can surprise.
- **Study notes**: Ensure callers do not use output for machine parsing or strict SLA logic.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/size.go`

- **Purpose**: Humanize byte sizes and parse human-entered size strings.
- **Important symbols/configuration**:
  - Decimal constants (`KB..PB`) and binary constants (`KiB..PiB`).
  - `HumanSize`, `HumanSizeWithPrecision`, `BytesSize`, `FromHumanSize`, `RAMInBytes`.
  - Core parser `parseSize(sizeStr, uMap)` with suffix handling (`b`, `<unit>b`, `<unit>ib`), case-insensitive.
  - `decimalMap` vs `binaryMap` choose SI vs IEC multiplier semantics.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`.
- **Integration role**: Normalizes external/user size inputs into bytes and formats bytes for presentation across container config surfaces.
- **Risks**:
  - Returns truncated `int64` from float math (fractional input loses precision).
  - Potential overflow/precision edge cases for very large values.
  - Parser accepts only limited suffix patterns (up to length 3), so unexpected human inputs fail.
- **Study notes**: Distinguish `FromHumanSize` (SI) from `RAMInBytes` (binary); negative sizes intentionally rejected for backward compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-units/ulimit.go`

- **Purpose**: Parse/represent ulimit specs and map friendly names to rlimit numeric types.
- **Important symbols/configuration**:
  - Structs: `Ulimit{Name, Hard, Soft}` and `Rlimit{Type, Hard, Soft}`.
  - `ulimitNameMapping` maps names (`nofile`, `nproc`, etc.) to constant IDs.
  - `ParseUlimit("name=soft[:hard]")`, `GetRlimit()`, `String()`.
  - Validation: known type required; max two values; `soft <= hard` unless `hard == -1` (unlimited).
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`; intentionally avoids direct syscall dependency for cross-platform client builds.
- **Integration role**: Bridges CLI/config text input into structured rlimit payloads for container runtime configuration.
- **Risks**:
  - Magic numeric constants must match kernel/runtime expectations; drift would misconfigure limits.
  - `-1` handling depends on downstream interpretation after cast to `uint64` in `Rlimit`.
  - Unsupported type names fail fast; compatibility depends on maintained mapping.
- **Study notes**: Check consumers of `Rlimit` for unlimited-value semantics and platform-specific behavior.

