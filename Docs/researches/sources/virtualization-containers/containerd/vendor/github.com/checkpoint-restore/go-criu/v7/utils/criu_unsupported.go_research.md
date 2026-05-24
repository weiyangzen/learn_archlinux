# Research: sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/utils/criu_unsupported.go

Source group: `group-028703-74f4e3b3db3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/utils/criu.go`
**Purpose**
Defines CRIU version threshold constants used by higher-level container runtime logic.

**Important symbols / configuration**
- `MinCriuVersionPodman = 31100`: minimum CRIU version expected for Podman checkpoint/restore support.
- `PodCriuVersion = 31600`: higher minimum for checkpoint/restore involving Pods.

**Dependencies**
- None (constants-only file).

**Integration role**
Acts as a shared policy point for version gating in callers that need to decide whether CRIU features are safe/available.

**Risks**
- Hardcoded integers can drift from real CRIU feature requirements if upstream CRIU/Podman semantics change.
- Encoding format (`31100`, `31600`) requires callers to understand numeric version convention.

**Study notes**
- Track where these constants are consumed to confirm Pod vs non-Pod code paths are consistently gated.
- Verify numeric version mapping in `GetCriuVersion()` return values.

---

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/utils/criu_linux.go`
**Purpose**
Linux implementation of CRIU availability/version checks and feature probing.

**Important symbols / configuration**
- `CheckForCriu(version int) error`:
  - Calls `GetCriuVersion()`.
  - Returns wrapped error on probe failure.
  - Enforces `criuVersion >= version`.
- `IsMemTrack() bool`:
  - Uses `FeatureCheck` with `rpc.CriuFeatures{MemTrack: proto.Bool(true)}`.
  - Returns `false` on any error (capability probe is fail-closed).
- `GetCriuVersion() (int, error)`:
  - Thin wrapper around `criu.MakeCriu().GetCriuVersion()`.

**Dependencies**
- `github.com/checkpoint-restore/go-criu/v7`
- `github.com/checkpoint-restore/go-criu/v7/rpc`
- `google.golang.org/protobuf/proto`
- `fmt` for error formatting/wrapping.

**Integration role**
Provides runtime capability detection used before container checkpoint/restore operations; centralizes CRIU interactions for Linux builds.

**Risks**
- `IsMemTrack()` collapses all errors to `false`, which hides root cause (missing CRIU vs transport error vs unsupported feature).
- Version checks rely entirely on integer comparison; mismatched version encoding could produce incorrect gating.
- Repeated `criu.MakeCriu()` calls may create overhead or state differences depending on library internals.

**Study notes**
- Identify call sites to see whether errors from `CheckForCriu` are surfaced clearly to operators.
- Check whether callers need richer diagnostics than boolean for memtrack support.
- Confirm CRIU daemon/binary discovery path is configured elsewhere (not in this file).

---

### `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/utils/criu_unsupported.go`
**Purpose**
Non-Linux stub implementation to keep API shape consistent while explicitly disabling CRIU functionality.

**Important symbols / configuration**
- Build tags: `//go:build !linux` and legacy `// +build !linux`.
- `CheckForCriu(version int) error` → always returns unsupported-platform error.
- `IsMemTrack() bool` → always `false`.
- `GetCriuVersion() (int, error)` → `(0, unsupported error)`.

**Dependencies**
- `fmt` only.

**Integration role**
Ensures cross-platform compilation by providing no-op/negative implementations when Linux-only CRIU support is unavailable.

**Risks**
- Minor inconsistency in error text (`on this platform` vs `in this platform`), which can affect log/search consistency.
- Callers that ignore returned errors could mis-handle the `0` version sentinel.

**Study notes**
- Verify non-Linux callers correctly branch on returned errors rather than assuming feature absence is non-fatal.
- This file is a good indicator that checkpoint/restore paths should be Linux-gated at higher layers too.

