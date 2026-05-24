# Research: sources/virtualization-containers/containerd/contrib/seccomp/seccomp_default_unsupported.go

Source group: `group-028363-6e8ed7c15869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/contrib/seccomp/seccomp.go`

**Purpose**
- Exposes OCI spec option helpers to attach seccomp policy to a container spec:
  - `WithProfile(profile string)`: load JSON profile from disk into `s.Linux.Seccomp`.
  - `WithDefaultProfile()`: generate and assign containerd’s built-in default profile via `DefaultProfile(s)`.

**Important symbols/config**
- `oci.SpecOpts` closures are the integration point with containerd spec-building pipeline.
- `WithProfile` uses `os.ReadFile` + `json.Unmarshal` into `specs.LinuxSeccomp`.
- Errors include profile path context.

**Dependencies**
- containerd: `core/containers`, `pkg/oci`.
- OCI runtime spec types: `github.com/opencontainers/runtime-spec/specs-go`.
- stdlib: `context`, `encoding/json`, `fmt`, `os`.

**Integration role**
- This is the entry surface consumers call when assembling runtime specs; policy source can be external file or built-in generator.

**Risks**
- Assumes `s.Linux` is already non-nil; direct `s.Linux.Seccomp = ...` can panic if caller pipeline did not initialize Linux spec.
- `WithDefaultProfile` correctness depends on capability fields already set (explicit note in code).

**Study notes**
- The helpers are intentionally thin; most security behavior is in `DefaultProfile` logic.

---

## `sources/virtualization-containers/containerd/contrib/seccomp/seccomp_default.go`

**Purpose**
- Linux-only implementation of containerd’s default seccomp policy.
- Builds an allowlist profile (`ActAllow` rules) with default deny (`ActErrno`), then conditionally expands by kernel version, CPU arch, and Linux capabilities.

**Important symbols/config**
- Build tag: `//go:build linux`.
- `arches()`: maps `runtime.GOARCH` to OCI seccomp architecture set.
- `DefaultProfile(sp *specs.Spec) *specs.LinuxSeccomp`:
  - Base huge syscall allowlist.
  - Default action: `specs.ActErrno`.
  - Special arg-filtered `socket` rules to block `AF_ALG` and `AF_VSOCK` while allowing others.
  - `personality` only for specific safe values.
  - Kernel-gated additions via `kernelversion.GreaterEqualThan(...)` (e.g., ptrace/process_vm on >=4.8).
  - Arch-specific syscall additions (`amd64`, `arm*`, `s390*`, `riscv64`, etc.).
  - Capability-driven additions from `sp.Process.Capabilities.Bounding`.
  - If no `CAP_SYS_ADMIN`, restricted `clone` rule plus explicit `clone3 -> ENOSYS` (`ErrnoRet = ENOSYS`) to avoid EPERM behavior.

**Dependencies**
- `golang.org/x/sys/unix` (constants: errno, clone flags, AF_*).
- containerd `pkg/kernelversion`.
- OCI runtime spec seccomp structs/types.
- `runtime` for GOARCH.

**Integration role**
- Core security policy generator used by `WithDefaultProfile`; translates container privilege model (capabilities + platform) into syscall enforcement.

**Risks**
- Dereference assumptions: `sp`, `sp.Process`, and `sp.Process.Capabilities` must be non-nil.
- Very large static allowlist is maintenance-heavy; syscall additions/removals can cause regressions.
- Comments note subtle libseccomp/runc rule-compilation behavior; refactors to `socket` rules are high-risk.
- Capability-based appends may introduce duplicate syscall names across rule groups (generally tolerated but can complicate reasoning).

**Study notes**
- Key mental model: baseline allowlist + conditional overlays.
- High-value review areas: clone/clone3 behavior, socket arg-filter semantics, and capability-to-syscall mapping consistency.

---

## `sources/virtualization-containers/containerd/contrib/seccomp/seccomp_default_test.go`

**Purpose**
- Guards a specific policy invariant: io_uring syscalls must not be allowed in default profile.

**Important symbols/config**
- `TestIOUringIsNotAllowed`.
- Builds minimal spec with empty `Bounding` capabilities.
- Scans only `ActAllow` rules for:
  - `io_uring_enter`
  - `io_uring_register`
  - `io_uring_setup`

**Dependencies**
- Go `testing`.
- OCI specs types for constructing test input.

**Integration role**
- Regression test for a security posture decision in default policy.

**Risks**
- Narrow scope: only verifies absence of three names in allow rules.
- Does not test capability branches, arch branches, kernel-version branches, or nil-input robustness.

**Study notes**
- Good sentinel test; broader table-driven coverage would improve confidence for conditional policy logic.

---

## `sources/virtualization-containers/containerd/contrib/seccomp/seccomp_default_unsupported.go`

**Purpose**
- Non-Linux fallback implementation of `DefaultProfile`.

**Important symbols/config**
- Build tag: `//go:build !linux`.
- Returns empty `&specs.LinuxSeccomp{}`.

**Dependencies**
- OCI specs type import only.

**Integration role**
- Keeps package buildable/callable on unsupported platforms with a no-op-like seccomp profile object.

**Risks**
- Empty struct has zero-value fields; behavior depends on downstream runtime handling of unset seccomp config.
- API consistency exists, but security semantics are effectively absent off Linux.

**Study notes**
- This file is compatibility plumbing; real policy semantics are Linux-only by design.

