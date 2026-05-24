# Research: sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/features.go

Source group: `group-028700-61afa52af198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/.gitignore`
- **Purpose:** Excludes generated binaries, coverage artifacts, test outputs, generated code artifacts, and Python cache from version control.
- **Important symbols/config:** Patterns target `test/*` binaries/coverage, `scripts/magic-gen/*.h`, generated Go files in `scripts/magic-gen`, `crit/bin`, and `__pycache__`.
- **Dependencies implied:** Build/test flow generates local artifacts across Go, C helpers, and Python tooling.
- **Integration role:** Keeps vendored tree clean and reproducible when running `make build/test/coverage`.
- **Risks:** Ignoring generated files can hide drift if regeneration is expected but not enforced in CI.
- **Study notes:** Useful map of where generated outputs and helper tools live (`test`, `crit`, `scripts/magic-gen`).

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/.golangci.yml`
- **Purpose:** Defines lint policy for go-criu.
- **Important symbols/config:** Enables `bugs/performance/unused/format` presets; explicitly enables `whitespace`, `misspell`, `dupl`, `gosimple`, `stylecheck`; disables `musttag`.
- **Security config:** `gosec` excludes `G115` with a linked upstream issue comment.
- **Integration role:** Governs local/CI static analysis quality gates.
- **Risks:** Excluding `G115` may suppress integer-conversion findings; should be revisited when upstream issue resolves.
- **Study notes:** Lint posture is strict on style/simplicity while carrying one pragmatic security exception.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/LICENSE`
- **Purpose:** Apache License 2.0 terms for the project.
- **Important symbols/config:** Standard Apache-2.0 grants (copyright + patent), redistribution requirements, warranty disclaimer.
- **Dependencies implied:** Downstream consumers must preserve notices and include license text when redistributing.
- **Integration role:** Legal foundation for vendoring and modification inside containerd.
- **Risks:** Compliance risk if NOTICE/license propagation requirements are missed in downstream redistribution.
- **Study notes:** Confirms permissive licensing with explicit patent grant and termination clause on patent litigation.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/MAINTAINERS`
- **Purpose:** Lists upstream maintainers and contact emails.
- **Important symbols/config:** Four named maintainers.
- **Integration role:** Operational metadata for escalation, patch routing, and provenance.
- **Risks:** Staleness risk if maintainer list diverges from active upstream maintainership.
- **Study notes:** Good first reference for upstream coordination when vendored behavior needs clarification.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/Makefile`
- **Purpose:** Build/lint/test orchestration and protobuf generation.
- **Important symbols/config:** Targets: `lint`, `build`, `test`, `coverage`, `vendor`, `clean`; vars `GO`, `CC`, `SHELL`.
- **Dependencies:** Requires `go`, `protoc`, `golangci-lint`, `curl`; fetches `rpc.proto` and `stats.proto` directly from CRIU GitHub `master`.
- **Integration role:** Defines canonical developer workflow and generated API surface (`rpc.pb.go`, `stats.pb.go`).
- **Risks:** Remote proto fetch from moving branch (`master`) hurts reproducibility; generated code can drift over time.
- **Study notes:** `build` also compiles `crit` CLI; vendoring flow uses `go mod tidy/vendor/verify`.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/README.md`
- **Purpose:** Project overview, usage examples, versioning policy, contribution rules.
- **Important symbols/config:** `MakeCriu`, `GetCriuVersion`, `IsCriuAtLeast`; explains CRIT Go library/CLI.
- **Dependencies/context:** Tied to CRIU RPC/service worker model; semantic versioning from v4 onward.
- **Integration role:** Primary upstream contract for expected behavior and supported version mapping to CRIU releases.
- **Risks:** Version table can become stale relative to current CRIU/go-criu releases.
- **Study notes:** Confirms this repo was split from CRIU for easier reuse; DCO sign-off required for contributions.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/codecov.yml`
- **Purpose:** Coverage reporting config.
- **Important symbols/config:** `ignore: - "test"` excludes test directory from coverage accounting.
- **Integration role:** Shapes CI coverage metrics signal.
- **Risks:** Excluding `test` avoids noise but can mask coverage-related helper logic if meaningful code lives there.
- **Study notes:** Minimal config; likely intended to focus on library code coverage only.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/features.go`
- **Purpose:** Implements CRIU feature capability probing through RPC.
- **Important symbols/config:** `(*Criu).FeatureCheck(features *rpc.CriuFeatures)`; request type `FEATURE_CHECK`; validates response type.
- **Dependencies:** Internal `doSwrkWithResp`; generated `rpc` protobuf types.
- **Integration role:** Enables runtime capability checks that are kernel/arch dependent (not purely version-based).
- **Risks:** Returns the same mutated `features` pointer; caller must initialize fields intentionally and handle partial/false outcomes.
- **Study notes:** Error path only checks transport/RPC type/success; feature availability is conveyed in returned feature flags.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/main.go`
- **Purpose:** Core CRIU client transport and RPC operation wrappers.
- **Important symbols/config:** `Criu` struct (`swrkCmd`, `swrkSk`, `swrkPath`), lifecycle methods `Prepare`/`Cleanup`, RPC loop `doSwrkWithResp`, high-level ops (`Dump`, `Restore`, `PreDump`, page server calls, version checks).
- **Dependencies:** `os/exec`, `syscall.Socketpair` (`AF_LOCAL`, `SOCK_SEQPACKET`), protobuf marshal/unmarshal, generated `rpc` package, external `criu` binary.
- **Integration role:** Central adapter translating Go API calls to CRIU service-worker RPC, including notify-script callback handshake.
- **Risks:**
  - Fixed 8KB response buffer in `sendAndRecv` may be tight if response payloads grow.
  - `Prepare` passes fd number via CLI args; relies on CRIU `swrk` behavior and local process model.
  - Stateful fields (`swrkCmd`, `swrkSk`) suggest non-thread-safe shared use unless externally synchronized.
- **Study notes:** Auto-prepares/cleans up when no persistent worker exists; supports persistent mode if caller manually manages lifecycle.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/notify.go`
- **Purpose:** Defines notification callback contract for CRIU script events and a no-op implementation.
- **Important symbols/config:** `Notify` interface methods (`PreDump`, `PostDump`, `PreRestore`, `PostRestore`, `NetworkLock`, `NetworkUnlock`, `SetupNamespaces`, `PostSetupNamespaces`, `PostResume`); `NoNotify` implements all as nil-return.
- **Dependencies:** Used by `doSwrkWithResp` notify handling in `main.go`.
- **Integration role:** Allows callers to hook lifecycle events during dump/restore workflows without embedding RPC details.
- **Risks:** Interface is all-or-nothing; custom implementations must define every method (unless embedding `NoNotify` pattern externally).
- **Study notes:** `NoNotify` is safe default when no side-effect hooks are needed.

