# Research: sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/features.go

Source group: `group-035128-7ea00265da21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/.gitignore`
- **Purpose:** Excludes generated test binaries, coverage artifacts, generated CRIT/magic-gen outputs, and Python cache from version control.
- **Important entries:** `test/*` binaries/coverage, `scripts/magic-gen/*.h`, generated `expected.go`/`output.go`, `crit/bin`, `__pycache__`.
- **Dependencies/Tooling context:** Reflects build/test flow in `Makefile` and subdirs (`crit`, `test`, codegen scripts).
- **Integration role:** Keeps vendored tree clean despite local codegen/build runs.
- **Risks:** If new generated artifacts are introduced and not ignored, vendor diffs become noisy.
- **Study notes:** Cross-check with current build outputs to ensure ignore list still matches generated paths.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/.golangci.yml`
- **Purpose:** Defines static analysis policy for the module.
- **Important config:** Preset linters (`bugs`, `performance`, `unused`, `format`), explicit enables (`whitespace`, `misspell`, `dupl`, `gosimple`, `stylecheck`), disables `musttag`.
- **Security config:** `gosec` excludes `G115` (documented upstream issue reference).
- **Integration role:** Enforces quality gates in upstream CI and local `make lint`.
- **Risks:** Security exclusion can hide true positives; linter drift possible across golangci-lint versions.
- **Study notes:** Validate which code paths triggered `G115` and whether exclusion is still necessary.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/LICENSE`
- **Purpose:** Apache License 2.0 terms for reuse/distribution.
- **Important terms:** Broad copyright/patent grants, redistribution conditions, NOTICE handling, warranty/liability disclaimers.
- **Integration role:** Governs legal use of this vendored dependency inside Podman.
- **Risks:** Downstream redistribution must preserve license/attribution requirements.
- **Study notes:** Confirm whether a `NOTICE` file exists elsewhere in module when packaging.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/MAINTAINERS`
- **Purpose:** Lists upstream maintainers and contact emails.
- **Important symbols/config:** None (metadata only).
- **Integration role:** Escalation path for upstream bugs/behavior questions.
- **Risks:** List can become stale in vendored snapshots.
- **Study notes:** If submitting fixes, verify active maintainers in upstream repo/issues.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/Makefile`
- **Purpose:** Top-level build/test/lint/codegen orchestration.
- **Important targets/symbols:**
  - Variables: `GO`, `CC`, `SHELL`.
  - `build`: depends on generated protobuf Go files, builds module + `crit` CLI.
  - `rpc/*.proto`, `stats/*.proto`: fetched via `curl` from CRIU `master`.
  - `rpc.pb.go`, `stats.pb.go`: generated with `protoc --go_out`.
  - `test`, `coverage`, `vendor`, `clean`, `lint`.
- **Dependencies:** `go`, `golangci-lint`, `protoc`, network access for proto fetch, CRIU upstream repo availability.
- **Integration role:** Defines reproducible local workflow for maintaining bindings and test artifacts.
- **Risks:** Fetching proto files from moving `master` branch is non-hermetic and can change outputs over time.
- **Study notes:** Prefer pinning proto source to a tag/commit for deterministic vendoring.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/README.md`
- **Purpose:** High-level project overview, usage examples, release/version mapping, contribution rules.
- **Important content:**
  - Core API entrypoint: `MakeCriu()`, `GetCriuVersion()`, `IsCriuAtLeast()`.
  - `crit` package/CLI described as native CRIU image manipulation tooling.
  - SemVer transition and mapping table between go-criu and CRIU versions.
  - DCO/sign-off and PR expectations.
- **Dependencies:** CRIU userspace tool availability; Go module import path `.../v7`.
- **Integration role:** Consumer-facing contract for embedding CRIU RPC bindings.
- **Risks:** Release mapping table can become outdated in vendored copy.
- **Study notes:** Verify runtime compatibility assumptions against actual CRIU version deployed by Podman environment.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/codecov.yml`
- **Purpose:** Coverage reporting config.
- **Important config:** Ignores `test` directory for Codecov accounting.
- **Integration role:** Focuses coverage metric on library code rather than test harness binaries/helpers.
- **Risks:** Can mask weakly tested helper logic if meaningful code lives under ignored paths.
- **Study notes:** Check whether ignored paths are pure test scaffolding or contain reusable logic.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/features.go`
- **Purpose:** Exposes feature-capability probing via CRIU RPC (`FEATURE_CHECK`).
- **Important symbols:**
  - `func (c *Criu) FeatureCheck(features *rpc.CriuFeatures) (*rpc.CriuFeatures, error)`
  - Uses `doSwrkWithResp(...)` and validates response type.
- **Dependencies:** Internal `Criu` transport logic in `main.go`, generated protobuf package `rpc`.
- **Integration role:** Lets callers detect runtime/kernel/arch-dependent CRIU capabilities (not just version-based checks).
- **Risks:** Returns the input `features` pointer after RPC; behavior depends on protobuf mutation semantics and caller-provided struct shape.
- **Study notes:** Confirm whether caller must pre-set requested fields and how CRIU populates absent/unknown fields.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/main.go`
- **Purpose:** Core CRIU RPC client implementation: process lifecycle, socket transport, request/response loop, and high-level operations.
- **Important symbols/configuration:**
  - `type Criu struct { swrkCmd *exec.Cmd; swrkSk *os.File; swrkPath string }`
  - `MakeCriu`, `SetCriuPath`, `Prepare`, `Cleanup`
  - RPC helpers: `sendAndRecv`, `doSwrk`, `doSwrkWithResp`
  - Public operations: `Dump`, `Restore`, `PreDump`, `StartPageServer`, `StartPageServerChld`, `GetCriuVersion`, `IsCriuAtLeast`
- **Dependencies:**
  - OS/syscall: `Socketpair(AF_LOCAL, SOCK_SEQPACKET)`, fd passing to `criu swrk`.
  - External binary: `criu` executable must exist (`swrkPath`).
  - Protobuf: `google.golang.org/protobuf/proto`, generated `rpc` types.
  - Notify callback contract from `notify.go`.
- **Integration role:** Main adapter layer that higher-level runtimes use to invoke CRIU operations without manually managing RPC transport.
- **Risks:**
  - `doSwrkWithResp` sets `opts.NotifyScripts` when `nfy != nil`; if `opts` is `nil`, this would panic.
  - `sendAndRecv` uses fixed `2*4096` buffer; oversized responses could truncate/fail.
  - Auto `Prepare/Cleanup` occurs only when `swrkCmd == nil`; manual lifecycle management can change behavior.
  - Error path joins cleanup errors with operation errors; callers should surface combined diagnostics.
- **Study notes:** Review all call sites to ensure non-nil `opts` when notifications are enabled and assess response-size assumptions.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/notify.go`
- **Purpose:** Defines notification callback interface for CRIU script/phase hooks and a no-op implementation.
- **Important symbols:**
  - `type Notify interface { PreDump; PostDump; PreRestore; PostRestore(pid); NetworkLock; NetworkUnlock; SetupNamespaces(pid); PostSetupNamespaces; PostResume }`
  - `type NoNotify struct{}` implementing all methods as `nil` returns.
- **Dependencies:** Consumed by `doSwrkWithResp` notify dispatch loop in `main.go`.
- **Integration role:** Allows callers to inject side effects around CRIU lifecycle events while providing safe default (`NoNotify`).
- **Risks:** Interface expansion is breaking for custom implementations; unknown notify scripts are silently ignored in dispatcher.
- **Study notes:** Validate which notify script names CRIU currently emits versus hardcoded switch cases in `main.go`.

