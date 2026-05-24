# Research: sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/CONTRIBUTING.md

Source group: `group-027687-a803026e8e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/CONTRIBUTING.md`
- **Purpose**: Contribution policy for `docker/go-units`; defers process norms to Docker’s central governance docs.
- **Important symbols/config**: Enforces **DCO sign-off** (`Signed-off-by: Name <email>`) on every commit; recommends `git commit -s`.
- **Dependencies**: Social/process dependency on external Docker docs (contributing, triage, review, branch/tag policy) and DCO text at developercertificate.org.
- **Integration role**: Sets legal/process gate for accepting upstream changes in vendored dependency.
- **Risks**: Missing sign-off or pseudonymous identity can block contribution acceptance; links may drift over time.
- **Study notes**: Treat as upstream workflow contract, not runtime behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/LICENSE`
- **Purpose**: Apache License 2.0 terms for `go-units` distribution and modification.
- **Important symbols/config**: Standard Apache-2.0 clauses: copyright/patent grants, redistribution conditions, NOTICE handling, warranty disclaimer, liability limits.
- **Dependencies**: Legal dependency for downstream redistribution/compliance; references `https://www.apache.org/licenses/LICENSE-2.0`.
- **Integration role**: Governs how Buildah can vendor, redistribute, and modify this package.
- **Risks**: Compliance misses (license copy, attribution/notice, modified-file notices) in derivative distributions.
- **Study notes**: Key operational sections for engineering teams are §2–4, §7–8.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/MAINTAINERS`
- **Purpose**: Machine-readable (TOML-like) maintainer ownership and contact map.
- **Important symbols/config**: `[Org."Core maintainers"]` list and `[people.*]` canonical person records (name/email/GitHub).
- **Dependencies**: Intended to be parsed by TOML tools; notes it is compiled into Docker’s opensource maintainers registry.
- **Integration role**: Upstream ownership metadata for review routing/escalation.
- **Risks**: Stale contact/ownership data can slow issue triage or patch routing.
- **Study notes**: Useful for provenance and communication, not linked to runtime/package APIs.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/README.md`
- **Purpose**: High-level package description: convert human-friendly measurements to machine values.
- **Important symbols/config**: No code symbols; points to GoDoc as canonical API reference.
- **Dependencies**: External documentation endpoint (`godoc.org`) and local `LICENSE`.
- **Integration role**: Entry-point orientation for developers using vendored library.
- **Risks**: Sparse README can hide edge-case behavior unless source/tests are read.
- **Study notes**: Real behavior is in `duration.go`, `size.go`, `ulimit.go`.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/circle.yml`
- **Purpose**: Legacy CI config for lint/format/static checks.
- **Important symbols/config**:
  - Installs `golint`
  - Runs `go vet ./...`
  - Fails if `golint` emits output
  - Fails if `gofmt -s -l .` reports files
- **Dependencies**: Go toolchain plus `golang.org/x/lint/golint`.
- **Integration role**: Captures expected code hygiene standards for upstream edits.
- **Risks**: `circle.yml` + `go get` style is legacy; may not reflect current CI stack.
- **Study notes**: Good indicator of style/static-analysis expectations even if pipeline changed.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/duration.go`
- **Purpose**: Convert `time.Duration` to coarse human-readable text.
- **Important symbols/config**: `HumanDuration(d time.Duration) string` with threshold buckets: `<1s`, `1s`, `<60s`, `<60m`, `<48h`, `<2w`, `<2mo`, `<2y`, else years.
- **Dependencies**: Go stdlib `time`, `fmt`.
- **Integration role**: User-facing formatting utility for logs/CLI/status messages.
- **Risks**:
  - Approximate rounding (`hours := int(d.Hours()+0.5)`) can surprise near boundaries.
  - Grammar consistency is fixed strings only (no i18n/pluralization framework).
- **Study notes**: Output is intentionally approximate, not precise duration serialization.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/size.go`
- **Purpose**: Parse and format storage/memory sizes across decimal and binary unit systems.
- **Important symbols/config**:
  - Constants: `KB..PB` (1000 base), `KiB..PiB` (1024 base).
  - Maps: `decimalMap`, `binaryMap` for suffix parsing.
  - Formatters: `CustomSize`, `HumanSizeWithPrecision`, `HumanSize`, `BytesSize`.
  - Parsers: `FromHumanSize` (SI), `RAMInBytes` (binary), core `parseSize`.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`.
- **Integration role**: Core normalization layer from CLI/config strings into integer byte counts; reverse path for display.
- **Risks**:
  - `parseSize` accepts float input then casts to `int64` (truncation, precision loss at large magnitudes).
  - Suffix rules are strict (`b`, `kb/mb...`, `kib/mib...`), potentially rejecting unconventional inputs.
  - Negative values explicitly rejected for backward compatibility.
- **Study notes**:
  - Space-separated forms are supported via manual split logic.
  - TODO references future `strings.Cut` once older Go versions are dropped.

### `sources/virtualization-containers/buildah/vendor/github.com/docker/go-units/ulimit.go`
- **Purpose**: Parse/represent ulimit specifications and map to syscall-style rlimit payloads.
- **Important symbols/config**:
  - Types: `Ulimit{Name,Hard,Soft}`, `Rlimit{Type,Hard,Soft}`.
  - Constant resource IDs (`rlimitCore`, `rlimitNofile`, etc.).
  - `ulimitNameMapping` from textual key to numeric type.
  - APIs: `ParseUlimit`, `(*Ulimit).GetRlimit`, `(*Ulimit).String`.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`; intentionally avoids platform syscall constants here.
- **Integration role**: Converts user input like `nofile=1024:2048` into engine-consumable limit structs.
- **Risks**:
  - Uses hardcoded numeric rlimit IDs; portability/OS drift risk if mappings differ.
  - Accepts `-1` as unlimited, but enforces soft/hard ordering with explicit validation.
  - Parsing is strict (`name=soft[:hard]`), multiple colons rejected.
- **Study notes**:
  - If only one value is provided, hard defaults to soft.
  - `as` limit is intentionally disabled in mapping (documented inline).

