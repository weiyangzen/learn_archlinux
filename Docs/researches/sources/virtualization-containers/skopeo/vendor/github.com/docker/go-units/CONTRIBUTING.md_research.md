# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/CONTRIBUTING.md

Source group: `group-037298-8995b2f62c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/CONTRIBUTING.md`

- **Purpose**: Contributor process doc for `docker/go-units`; delegates most policy to Docker’s central governance docs.
- **Important symbols/configuration**:
  - Requires **DCO sign-off** (`Signed-off-by: Name <email>`) on every commit.
  - Recommends `git commit -s` with configured `user.name` / `user.email`.
- **Dependencies**: Process dependency on upstream Docker contribution/triage/review/branching docs.
- **Integration role**: For vendored code, this mainly signals upstream contribution workflow if local maintainers patch and intend to upstream changes.
- **Risks**:
  - Local edits without DCO/sign-off may block upstream acceptance.
  - Links target Docker’s older repo paths; may drift over time.
- **Study notes**: Treat as governance metadata, not runtime behavior.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/LICENSE`

- **Purpose**: Apache License 2.0 text plus project copyright notice.
- **Important symbols/configuration**:
  - Grants copyright + patent license.
  - Redistribution conditions: include license, mark modified files, preserve notices, propagate `NOTICE` if present.
  - Warranty/liability disclaimers.
- **Dependencies**: Legal dependency for any redistribution of this vendored package.
- **Integration role**: Controls compliance obligations when shipping Skopeo builds containing this vendor subtree.
- **Risks**:
  - Missing attribution/license propagation in downstream packaging.
  - Modified vendor code not clearly marked.
- **Study notes**: Compliance-relevant; no code/runtime impact.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/MAINTAINERS`

- **Purpose**: TOML-like maintainer registry for `go-units`.
- **Important symbols/configuration**:
  - `[Org."Core maintainers"]` list.
  - `[people.<key>]` entries with Name/Email/GitHub.
- **Dependencies**: Intended to be machine-parseable by TOML tools; mentions compilation into `docker/opensource`.
- **Integration role**: Upstream ownership/contact metadata for escalation and review routing.
- **Risks**:
  - Staleness of maintainer contact data.
  - Vendored snapshot may not reflect current upstream maintainers.
- **Study notes**: Operational metadata only.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/README.md`

- **Purpose**: High-level description of library intent (human-friendly unit conversions).
- **Important symbols/configuration**:
  - Points to GoDoc for API usage.
  - States Apache-2.0 licensing.
- **Dependencies**: External docs URL (`godoc.org`) for API details.
- **Integration role**: Entry-point documentation for consumers of vendored unit helpers.
- **Risks**:
  - `godoc.org` link may be legacy versus newer doc hosts.
  - Minimal docs; behavior details must be read from source/tests.
- **Study notes**: Useful orientation, not authoritative for edge-case semantics.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/circle.yml`

- **Purpose**: Legacy CI config for lint/format/static checks.
- **Important symbols/configuration**:
  - Installs `golint`.
  - Runs `go vet ./...`, `golint ./...` (must be empty), `gofmt -s -l .` (must be empty).
- **Dependencies**: Go toolchain, `golang.org/x/lint/golint`.
- **Integration role**: Documents historical quality gates expected by upstream.
- **Risks**:
  - CircleCI v1-era format likely obsolete.
  - `golint` is deprecated in many modern pipelines; local policy mismatch possible.
- **Study notes**: Good signal of coding style expectations despite CI obsolescence.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/duration.go`

- **Purpose**: Humanize `time.Duration` into coarse natural-language strings.
- **Important symbols/configuration**:
  - `HumanDuration(d time.Duration) string`.
  - Threshold ladder: `<1s`, `1s`, `<60s`, `1m`, `<60m`, rounded hours (`+0.5`), then days/weeks/months/years.
- **Dependencies**: Go stdlib `time`, `fmt`.
- **Integration role**: Presentation-layer helper for logs/UX strings in callers.
- **Risks**:
  - Output is approximate and English-only.
  - Rounding behavior around hour boundaries may surprise callers.
  - For negative durations, `int(d.Seconds()) < 1` yields “Less than a second” (non-obvious semantics).
- **Study notes**: Not suitable for precise duration reporting or i18n contexts.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/size.go`

- **Purpose**: Size formatting/parsing between numeric bytes and human-readable units.
- **Important symbols/configuration**:
  - Constants for decimal (`KB...PB`) and binary (`KiB...PiB`) multipliers.
  - Core APIs:
    - Formatting: `CustomSize`, `HumanSizeWithPrecision`, `HumanSize`, `BytesSize`.
    - Parsing: `FromHumanSize` (decimal map), `RAMInBytes` (binary map), internal `parseSize`.
  - Accepted suffix behavior in `parseSize`:
    - Case-insensitive; optional `b`.
    - Supports forms like `k`, `kb`, `kib`, etc. based on selected map.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`.
- **Integration role**: Shared utility for parsing CLI/config size values and emitting readable sizes.
- **Risks**:
  - `parseSize` uses `LastIndexAny` with a digit set string containing a duplicated `0`; harmless but brittle style.
  - Floating parse then cast to `int64` truncates fractional bytes (`1.9kB` truncates after multiplication).
  - Negative sizes explicitly rejected for backward compatibility.
  - TODO indicates future refactor when old Go versions are dropped.
- **Study notes**: Distinguish SI vs IEC paths carefully (`FromHumanSize` vs `RAMInBytes`) to avoid unit mismatches.

## `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-units/ulimit.go`

- **Purpose**: Parse human-friendly ulimit specs and convert to syscall-ready resource limits.
- **Important symbols/configuration**:
  - Types: `Ulimit{Name,Hard,Soft}` and `Rlimit{Type,Hard,Soft}`.
  - `ulimitNameMapping` maps names (`nofile`, `nproc`, etc.) to numeric rlimit constants.
  - `ParseUlimit("name=soft[:hard]")` validation rules:
    - requires known name.
    - at most two numeric values.
    - default `hard=soft` if omitted.
    - enforces `soft <= hard` unless `hard == -1` (unlimited).
  - `GetRlimit()` converts signed limits to `uint64`.
- **Dependencies**: Go stdlib `fmt`, `strconv`, `strings`; intentionally avoids direct syscall constants for portability reasons noted in comments.
- **Integration role**: Bridge between CLI/config ulimit strings and internal runtime resource-limit structures.
- **Risks**:
  - Sentinel `-1` becomes large `uint64` on conversion; relies on downstream interpretation as unlimited.
  - Hardcoded numeric constants may diverge across platforms/OS ABIs.
  - `"as"` limit intentionally disabled; feature gap if caller expects it.
- **Study notes**: Validate platform expectations where `Rlimit.Type` constants are consumed; portability assumptions are critical here.

