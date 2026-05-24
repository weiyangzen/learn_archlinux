# Research: sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/MAINTAINERS

Source group: `group-037073-2d6940032c61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/.gitignore`
- Purpose: Excludes built test binaries, coverage artifacts, generated helper outputs, CRIT test images, and Python cache files from version control.
- Important symbols/configuration: Explicit ignores for `test/*` binaries, `scripts/magic-gen/*.h`, generated Go files, `crit/bin`, `__pycache__`.
- Dependencies: Reflects repo structure (`test`, `crit`, `scripts/magic-gen`) and generated outputs from build/test tooling.
- Integration role: Keeps vendored tree clean and reproducible by avoiding accidental commits of local/generated artifacts.
- Risks: If file paths change, stale ignore patterns can miss new artifacts or over-ignore useful files.
- Study notes: Cross-check with `Makefile` targets (`build`, `test`, `coverage`, `clean`) to understand artifact lifecycle.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/.golangci.yml`
- Purpose: Defines lint policy for go-criu.
- Important symbols/configuration: Enables presets (`bugs`, `performance`, `unused`, `format`), disables `musttag`, explicitly enables `whitespace`, `misspell`, `dupl`, `gosimple`, `stylecheck`; `exhaustive.default-signifies-exhaustive: true`; `gosec` excludes `G115`.
- Dependencies: Requires `golangci-lint` and configured linters/plugins.
- Integration role: Enforces code quality and style in CI/local lint runs (`make lint`).
- Risks: `gosec` exclusion may hide integer conversion issues if not otherwise reviewed; lint config drift with tool version changes.
- Study notes: Compare with CI workflow versions to confirm compatibility of enabled/disabled linters.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/LICENSE`
- Purpose: Apache License 2.0 terms for usage, modification, redistribution, patent grant, and warranty disclaimer.
- Important symbols/configuration: Core obligations in Section 4 (preserve license/notice/attribution, mark changes); patent termination clause in Section 3.
- Dependencies: Legal framework only; no runtime dependency.
- Integration role: Governs downstream use of vendored code in runc and derivative distributions.
- Risks: Compliance risk if NOTICE/license propagation obligations are missed in redistribution.
- Study notes: For packaging/distribution audits, map Section 4 requirements to repository release artifacts.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/MAINTAINERS`
- Purpose: Lists project maintainers and contact emails.
- Important symbols/configuration: Four named maintainers.
- Dependencies: Human process metadata.
- Integration role: Escalation/review routing reference for upstream issues and contribution coordination.
- Risks: Potential staleness if maintainers change and file is not updated.
- Study notes: Validate against upstream repo metadata (CODEOWNERS/GitHub maintainers) when planning upstream patches.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/Makefile`
- Purpose: Build/test/lint/proto-generation/vendor automation entrypoints.
- Important symbols/configuration: Targets `build`, `test`, `coverage`, `lint`, `vendor`, `clean`; proto fetch via `curl` from CRIU master; `protoc --go_out`; builds `crit` binary via sub-make.
- Dependencies: `go`, `gcc`, `golangci-lint`, `protoc`, network access for proto download, subdirs `crit/` and `test/`.
- Integration role: Canonical developer workflow and regeneration path for RPC/stats protobuf bindings.
- Risks: Pulling `.proto` from CRIU `master` can hurt reproducibility; toolchain/version mismatch can change generated code.
- Study notes: Pinning proto source revisions would improve deterministic vendor refreshes.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/README.md`
- Purpose: High-level project documentation, usage examples, version mapping, contribution policy.
- Important symbols/configuration: `MakeCriu()`, `GetCriuVersion()`, `IsCriuAtLeast()` examples; CRIT package mention; go-criu↔CRIU version table; DCO sign-off requirement.
- Dependencies: References CRIU runtime availability and pkg.go.dev documentation.
- Integration role: Onboarding and behavioral contract for contributors/users of the Go binding.
- Risks: Version table can become outdated; examples may lag API edge-case behavior.
- Study notes: Treat as intent/spec overview, then verify exact semantics in `main.go` and generated RPC types.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/codecov.yml`
- Purpose: Coverage reporting config.
- Important symbols/configuration: Ignores `test` path for Codecov accounting.
- Dependencies: Codecov pipeline integration.
- Integration role: Focuses reported coverage on library code rather than test harness binaries/helpers.
- Risks: Excluding `test` can mask untested helper logic if meaningful code lives there.
- Study notes: Pair with `make coverage` behavior to understand effective coverage scope.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/features.go`
- Purpose: Implements CRIU feature capability check wrapper.
- Important symbols/configuration: `func (c *Criu) FeatureCheck(features *rpc.CriuFeatures) (*rpc.CriuFeatures, error)`; request type `FEATURE_CHECK`; response type validation.
- Dependencies: `Criu.doSwrkWithResp`, protobuf RPC types in `rpc` package.
- Integration role: Lets callers query runtime feature availability (kernel/arch/CRIU dependent), not just version-gate.
- Risks: Function returns the input `features` pointer rather than `resp` payload; relies on expected mutation semantics from RPC layer.
- Study notes: Verify generated `rpc` message behavior and whether CRIU returns updated feature flags in-request object or response field.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/main.go`
- Purpose: Core CRIU RPC client lifecycle and high-level operations (`Dump`, `Restore`, version checks, page-server calls).
- Important symbols/configuration:
  - `type Criu` with `swrkCmd`, `swrkSk`, `swrkPath`.
  - `MakeCriu`, `SetCriuPath`, `Prepare`, `Cleanup`.
  - Transport via `syscall.Socketpair(AF_LOCAL, SOCK_SEQPACKET)`.
  - Request loop in `doSwrkWithResp` handling `NOTIFY` callbacks through `Notify`.
  - Version normalization in `GetCriuVersion` (git builds bump minor bucket).
- Dependencies: External `criu` binary with `swrk` mode, `os/exec`, `syscall`, protobuf (`google.golang.org/protobuf/proto`), generated `rpc` package.
- Integration role: Main binding layer translating Go calls into CRIU RPC protocol with optional script-notify hooks.
- Risks:
  - Fixed response buffer (`2*4096`) may be tight if future responses grow.
  - `opts.NotifyScripts` is set when `nfy != nil`; caller passing nil `opts` with notify would panic (implied by dereference).
  - `exec.Command` path is caller-controlled (`SetCriuPath`); expected but security-sensitive in hostile input contexts.
  - Auto-`Prepare`/`Cleanup` inside call simplifies use but may add process startup overhead per operation if not reused.
- Study notes: Confirm call sites always pass non-nil opts when notifications are enabled; inspect tests for large-response handling and notify-script sequencing.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/notify.go`
- Purpose: Defines notification callback contract and a no-op implementation.
- Important symbols/configuration: `Notify` interface methods for dump/restore/network/namespace hooks; `NoNotify` struct implementing all methods as no-op success.
- Dependencies: Consumed by `main.go` notify handling in `doSwrkWithResp`.
- Integration role: Extensibility point for embedding projects to run side effects at CRIU notify stages.
- Risks: Interface expansion is breaking for downstream implementations; silent no-op defaults can hide missing hook logic.
- Study notes: Use `NoNotify` to satisfy interface safely when hooks are unnecessary; custom implementations should keep methods idempotent and failure-aware.

