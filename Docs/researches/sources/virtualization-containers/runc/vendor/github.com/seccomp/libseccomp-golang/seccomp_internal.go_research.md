# Research: sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/seccomp_internal.go

Source group: `group-037128-1322411c2fe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/.gitignore`
- Purpose: Excludes editor/merge artifacts (`*~`, `*.swp`, `*.orig`) and `tags` from version control.
- Important config: Very minimal, focused on local dev noise.
- Dependencies: None.
- Integration role: Keeps vendored tree clean and reproducible.
- Risks: No ignore rule for generated binaries/test output here; relies on repo-level hygiene.
- Study notes: Confirms project expects conventional text-editor workflows.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/.golangci.yml`
- Purpose: Lint/format policy for upstream development.
- Important config: `version: "2"`, enables `gofumpt` formatter, disables generated-code exclusion, and enables `std-error-handling` preset exclusion.
- Dependencies: `golangci-lint` with v2 config schema.
- Integration role: Defines style/error-handling expectations for maintainers and CI.
- Risks: Vendored consumers usually won’t run this, so local style drift in downstream forks can go unnoticed.
- Study notes: Excluding `std-error-handling` indicates intentional deviations from strict wrapped-error conventions.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/CHANGELOG`
- Purpose: Release history and feature/compatibility evolution.
- Important symbols/configuration:
  - v0.11.x: LoongArch string handling, new arches, wait-kill, transactions, precompute, `ExportBPFMem`.
  - v0.10.0: userspace notification API, Go module support, min libseccomp raised to 2.3.1.
  - v0.9.1: CVE-2017-18367 fix (arg condition logic correctness), TSYNC defaults.
- Dependencies: Tracks libseccomp feature gates (2.4/2.5/2.6+ APIs).
- Integration role: Critical for mapping API availability to host libseccomp versions.
- Risks: Downstream runtime behavior differs by host library/kernel even with same vendored Go code.
- Study notes: Read changelog alongside `checkAPI`/compat shims to understand graceful degradation paths.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/CONTRIBUTING.md`
- Purpose: Upstream patch submission and quality process.
- Important config/process: `make check`, add tests for new behavior, explain problem/solution/reproducer, DCO sign-off (`git commit -s`), GitHub PR preferred.
- Dependencies: `golangci-lint`, mailing list flow if email submission.
- Integration role: Documents how this vendored dependency is maintained upstream.
- Risks: If downstream patches skip these rules, they may diverge and become hard to upstream/rebase.
- Study notes: Good reference if local fixes in vendor tree need to be upstreamed.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/LICENSE`
- Purpose: BSD-2-Clause-style permissive license terms.
- Important configuration: Requires preserving copyright/conditions in source/binary redistributions.
- Dependencies: None.
- Integration role: Legal basis for vendoring into runc.
- Risks: Compliance risk if notices are stripped in redistribution artifacts.
- Study notes: No copyleft obligations; low friction for embedding.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/Makefile`
- Purpose: Standard local CI/test/lint entry points.
- Important symbols/configuration:
  - `check: lint test`
  - `TEST_TIMEOUT=10s` to fail hangs quickly
  - `lint: golangci-lint run .`
- Dependencies: Go toolchain, `golangci-lint`.
- Integration role: Encodes upstream regression discipline; especially important for seccomp tests that historically froze.
- Risks: Short timeout can produce flaky failures on slow/loaded systems.
- Study notes: Timeout choice reflects prior deadlock/hang incidents in this codebase.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/README.md`
- Purpose: High-level project description, install/docs links, release-signature verification guidance.
- Important symbols/configuration: `go get github.com/seccomp/libseccomp-golang`, maintainer GPG fingerprints for tag verification.
- Dependencies: libseccomp C library on Linux, Go module consumers.
- Integration role: Defines intended public surface and trust model for releases.
- Risks: `go get` wording is legacy for modern module workflows, though still understandable.
- Study notes: Security-sensitive consumers should follow tag-signature verification section.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/SECURITY.md`
- Purpose: Coordinated vulnerability disclosure process.
- Important config/process: Private reporting to maintainers, target ≤90-day disclosure, optional private GitHub Security workflow, distro/security-list notifications at disclosure.
- Dependencies: Human process + mailing lists (`linux-distros`, `oss-security`).
- Integration role: Defines how seccomp binding vulnerabilities should be handled before public exposure.
- Risks: Process doc is advisory; response consistency depends on maintainer availability.
- Study notes: Useful for downstream incident response playbooks when vendored code is impacted.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/seccomp.go`
- Purpose: Public Go API for building/managing seccomp filters and userspace notification flows.
- Important symbols/configuration:
  - Core types: `ScmpFilter`, `ScmpArch`, `ScmpAction`, `ScmpCondition`, `ScmpSyscall`, notification structs.
  - Version/API errors: `VersionError`, `ErrSyscallDoesNotExist`.
  - Feature methods: filter attrs (`SetLogBit`, `SetSSB`, `SetOptimize`, `SetRawRC`, `SetWaitKill`), export (`ExportPFC`, `ExportBPF`, `ExportBPFMem`), transactions (`TransactionStart/Commit/Reject`), notifications (`NotifReceive/Respond/IDValid`).
  - C shims for libseccomp <2.6 return `-EOPNOTSUPP` for newer APIs.
- Dependencies: `cgo` + libseccomp runtime; Go `syscall`, `runtime` finalizers, mutex synchronization.
- Integration role: This is the integration contract consumed by container runtimes to enforce syscall policies and optional userspace mediation.
- Risks:
  - Runtime feature gating is host-dependent; same binary can behave differently by libseccomp/kernel API level.
  - `Merge` locks `f` then `src`; reciprocal concurrent merges could deadlock if called in opposite order.
  - Finalizer-based `Release` is best-effort; explicit lifecycle management is safer in long-lived processes.
- Study notes:
  - `NewFilter` enabling TSYNC by default is a key design choice for Go’s multithreaded runtime.
  - Action encoding uses high 16 bits for errno/trace payload; `sanitizeAction` enforces this.
  - `MakeCondition` validates syscall arg index (0..5) and value count (1..2), avoiding malformed rule construction.

## `sources/virtualization-containers/runc/vendor/github.com/seccomp/libseccomp-golang/seccomp_internal.go`
- Purpose: Internal cgo bridge, compatibility shims, validation, and low-level helpers backing `seccomp.go`.
- Important symbols/configuration:
  - `#cgo pkg-config: libseccomp`; compile-time minimum `libseccomp >= 2.3.1`.
  - Fallback `#define` stubs for missing arches/actions/attrs/APIs across libseccomp versions.
  - Version/API gates: `checkVersion`, `checkAPI`, `ensureSupportedVersion`.
  - Safety helpers: `sanitizeArch`, `sanitizeAction`, `sanitizeCompareOp`, `errBadFilter`, `errDefAction`.
  - Rule path: `addRuleGeneric` -> C `seccomp_rule_add*_array`.
  - Notification path: `notifSupported`, `notifReceive`, `notifRespond`, `notifIDValid`.
- Dependencies: C `seccomp.h` ABI, libc allocation/free, Go `syscall` errno mapping.
- Integration role: Normalizes upstream ABI differences so public API can remain stable across older/newer libseccomp installations.
- Risks:
  - Compatibility stubs can compile successfully while deferring unsupported behavior to runtime `EOPNOTSUPP`.
  - Mixed return-code/errno handling in notify loops is subtle; errors must be interpreted exactly as libseccomp/cgo expect.
  - Manual C allocation in rule/notify paths requires strict defer/free correctness (handled here, but high-impact if modified).
- Study notes:
  - `verMajor/verMinor/verMicro` are read from runtime libseccomp via `seccomp_version()`, not hardcoded.
  - `ARCH_BAD` sentinel plus `sanitizeArch` prevents exposing unsupported architecture constants as usable.
  - Internal attr enum (`filterAttr*`) is mapped centrally via `toNative()`, a key point when adding new filter attributes.

