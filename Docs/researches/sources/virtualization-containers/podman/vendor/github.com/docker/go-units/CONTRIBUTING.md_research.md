# Research: sources/virtualization-containers/podman/vendor/github.com/docker/go-units/CONTRIBUTING.md

Source group: `group-035236-601367824490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `CONTRIBUTING.md`
**Purpose**
Defines contribution workflow for `docker/go-units`, delegating most process rules to Docker’s main governance docs.

**Important symbols / configuration**
- Requires Developer Certificate of Origin (DCO) sign-off.
- Commit trailer format: `Signed-off-by: Name <email>`.
- Recommends `git commit -s` with configured `user.name` and `user.email`.

**Dependencies**
- External policy docs in `docker/docker` repo (`CONTRIBUTING`, triage, review, branches/tags).
- DCO text from `developercertificate.org`.

**Integration role**
- Establishes legal/process compliance for upstream contributions to this vendored library.

**Risks**
- Missing sign-off can block PR acceptance.
- Real-name requirement may conflict with contributor expectations.
- Links point to external repos and may drift.

**Study notes**
- Treat this as upstream process metadata, not runtime behavior.
- For downstream patching, preserving DCO practice helps future upstream sync.

---

## `LICENSE`
**Purpose**
Apache License 2.0 terms for `go-units`, including copyright notice (Docker, 2015).

**Important symbols / configuration**
- Standard Apache-2.0 grants: copyright + patent.
- Redistribution conditions: include license, mark changes, retain notices, include `NOTICE` if present.
- Warranty/liability disclaimers.

**Dependencies**
- References canonical text at `https://www.apache.org/licenses/LICENSE-2.0`.

**Integration role**
- Governs legal use, modification, redistribution of vendored code in Podman tree.

**Risks**
- Redistribution/compliance risk if attribution/notice obligations are missed in packaging.
- Patent-termination clause can matter for litigating entities.

**Study notes**
- No code impact; critical for compliance documentation and distro/legal review.

---

## `MAINTAINERS`
**Purpose**
Machine-readable (TOML-like) maintainer metadata for project ownership and contact points.

**Important symbols / configuration**
- `[Org."Core maintainers"]` list: `akihirosuda`, `dnephin`, `thajeztah`, `vdemeester`.
- `[people.<key>]` records with `Name`, `Email`, `GitHub`.
- Comment indicates file is compiled into `docker/opensource` MAINTAINERS data.

**Dependencies**
- TOML parser compatibility implied by comments.

**Integration role**
- Supports governance, escalation, and automation that needs maintainer identity mapping.

**Risks**
- Staleness can misroute reviews/security outreach.
- Format must stay parser-friendly for tooling.

**Study notes**
- Useful for tracing ownership when evaluating vendored library changes or upstreaming fixes.

---

## `README.md`
**Purpose**
Minimal package overview: human/machine unit conversion library and pointer to GoDoc.

**Important symbols / configuration**
- GoDoc badge/link.
- States Apache-2.0 licensing and Docker copyright.

**Dependencies**
- Documentation hosted externally (`godoc.org` links).

**Integration role**
- Entry point for developers discovering API intent of `go-units`.

**Risks**
- Sparse README; implementation details are mostly in source and GoDoc.
- External doc links can become outdated.

**Study notes**
- For practical understanding, source files (`size.go`, `duration.go`, `ulimit.go`) are primary.

---

## `circle.yml`
**Purpose**
Legacy CircleCI config defining lint/format/static-analysis gates.

**Important symbols / configuration**
- Installs `golint` in `dependencies.post`.
- `test.pre` runs:
  - `go vet ./...`
  - `golint ./...` must produce no output
  - `gofmt -s -l .` must produce no output

**Dependencies**
- Go toolchain, `golang.org/x/lint/golint`, shell `test`, `tee`.

**Integration role**
- Encodes historical quality standards likely mirrored in modern CI or local checks.

**Risks**
- `circle.yml` format and `golint` are legacy/deprecated in many modern setups.
- Vendored copy may not reflect current upstream CI policy.

**Study notes**
- Good checklist when validating local edits to vendored code: vet/lint/gofmt cleanliness.

---

## `duration.go`
**Purpose**
Provides `HumanDuration(time.Duration) string` for coarse, user-facing duration text.

**Important symbols / configuration**
- Threshold buckets: `<1s`, `1s`, `<60s`, `1m`, `<60m`, `~1h`, `<48h`, `<~2w`, `<~2mo`, `<~2y`, else years.
- Uses rounded hours via `int(d.Hours() + 0.5)` for hour bucket transitions.

**Dependencies**
- Standard library: `time`, `fmt`.

**Integration role**
- Shared formatting utility for CLI/UI logs where approximate readability is preferred over precision.

**Risks**
- Approximation can be surprising near boundaries (rounding behavior).
- Month/year math uses fixed 30/365-day assumptions.
- Strings are English-only and not i18n-ready.

**Study notes**
- Not suited for strict SLA/accounting displays; use exact durations where precision matters.

---

## `size.go`
**Purpose**
Core size conversion/formatting/parsing utilities for decimal SI and binary IEC byte units.

**Important symbols / configuration**
- Constants: `KB..PB` (1000-based), `KiB..PiB` (1024-based).
- Maps:
  - `decimalMap` for human SI parsing (`k,m,g,t,p`).
  - `binaryMap` for RAM/binary parsing.
- Formatters:
  - `CustomSize`, `HumanSizeWithPrecision`, `HumanSize`, `BytesSize`.
- Parsers:
  - `FromHumanSize` (decimal map).
  - `RAMInBytes` (binary map).
  - Internal `parseSize`.

**Dependencies**
- Standard library: `fmt`, `strconv`, `strings`.

**Integration role**
- Critical adapter between human config strings (e.g., memory/storage flags) and numeric byte values.

**Risks**
- `parseSize` behavior details:
  - Accepts optional space and suffixes like `b`, `kb`, `kib` (case-insensitive).
  - Rejects negatives explicitly (backward-compat note).
  - Converts float to `int64` by truncation; fractional-byte inputs lose remainder.
  - Suffix length >3 invalid; unsupported units beyond `p` for parsing despite display arrays including larger units.
- TODO indicates future refactor once old Go versions are dropped.

**Study notes**
- Distinguish `FromHumanSize` vs `RAMInBytes` semantics carefully; they differ by base.
- If auditing user-facing config parsing, this file is high impact.

---

## `ulimit.go`
**Purpose**
Parses human-friendly ulimit specs and maps them to numeric rlimit structures.

**Important symbols / configuration**
- Types:
  - `Ulimit {Name, Hard, Soft}`
  - `Rlimit {Type, Hard, Soft}` with JSON tags.
- Constants: Linux-style `rlimit*` numeric IDs (duplicated here for cross-platform/client constraints).
- `ulimitNameMapping`: allowed keys (`core`, `cpu`, `nofile`, etc.; `as` intentionally disabled).
- Functions:
  - `ParseUlimit("name=soft[:hard]")`
  - `(*Ulimit).GetRlimit()`
  - `(*Ulimit).String()`

**Dependencies**
- Standard library: `fmt`, `strconv`, `strings`.

**Integration role**
- Bridges CLI/config ulimit syntax to internal runtime-friendly resource limit representation.

**Risks**
- Magic-number `rlimit` IDs assume platform-specific compatibility; portability risk if OS constants differ.
- `GetRlimit` casts signed `int64` to `uint64`; `-1` becomes max uint64 intentionally for “unlimited”, but this is subtle.
- Validation allows only recognized limit names; unknown names hard-fail.

**Study notes**
- Parsing rules are strict and deterministic; useful for validating user input before OCI/runtime handoff.
- The soft<=hard constraint and special handling of `-1` are key behavioral invariants.

