# Research: sources/virtualization-containers/containerd/pkg/kernelversion/kernel_linux_test.go

Source group: `group-028526-66bbff277a36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/pkg/kernelversion/kernel_linux.go`

**Purpose**
- Provides Linux-only kernel version detection and comparison utilities for containerd code that gates behavior on minimum kernel versions.

**Important symbols / configuration**
- `type KernelVersion { Kernel, Major uint64 }`: stores only major/minor components (e.g., `4.1` from `4.1.2-*`).
- `(*KernelVersion).String()`: returns `"K.M"` or empty string if zeroed.
- Package-level cache:
  - `currentKernelVersion *KernelVersion`
  - `kernelVersionError error`
  - `once sync.Once`
- `getKernelVersion()`: calls `unix.Uname`, extracts `uts.Release` up to NUL byte, parses via `parseRelease`.
- `parseRelease(release string)`: `fmt.Sscanf("%d.%d", ...)`, intentionally tolerant of trailing distro/build suffixes.
- `GreaterEqualThan(minVersion KernelVersion)`: compares host kernel/major only.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `sync`.
- External: `golang.org/x/sys/unix` for `Uname`.

**Integration role**
- Likely used by feature/protection checks (e.g., seccomp or runtime feature gates) where only kernel+major compatibility matters.
- Linux-scoped by filename (`*_linux.go`), so other OSes need separate implementations or call-site build constraints.

**Risks**
- `getKernelVersion` error path bug: if `unix.Uname` fails, closure returns without setting `kernelVersionError`; function can return `nil, nil`, and `GreaterEqualThan` may panic on `kv.Kernel`.
- `sync.Once` makes first failure sticky for process lifetime (no retry).
- Comparison ignores patch level by design; acceptable for coarse gating but may be too weak for patch-specific kernel fixes/features.

**Study notes**
- File is adapted from Moby seccomp logic; behavior favors broad distro string compatibility over strict semantic version parsing.
- If hardening, set `kernelVersionError` on `Uname` failure and guard against `kv == nil` in `GreaterEqualThan`.

---

### FILE: `sources/virtualization-containers/containerd/pkg/kernelversion/kernel_linux_test.go`

**Purpose**
- Validates kernel version retrieval, release-string parsing, and comparison semantics against runtime host kernel.

**Important symbols / configuration**
- `TestGetKernelVersion`: asserts non-error, non-nil, non-zero kernel.
- `TestParseRelease`: table-driven parser coverage for:
  - valid formats with suffixes (`3.12-1-amd64`, `3.10.0-...`)
  - malformed/negative/empty inputs with exact error-string matching.
- `TestGreaterEqualThan`: relative checks based on actual host version (`same`, `kernel-1`, `kernel+1`, `major+1`).

**Dependencies**
- Stdlib only: `testing`, `fmt`.
- Indirectly depends on host Linux kernel via `getKernelVersion()`.

**Integration role**
- Guards compatibility behavior that other subsystems depend on when enabling/disabling kernel-sensitive features.
- Serves as executable documentation of intentionally permissive parsing.

**Risks**
- Error assertions compare exact `err.Error()` strings from `fmt.Sscanf`; brittle across Go version/message changes.
- Tests do not expose the `Uname` failure bug path (would require mocking/fault injection).
- Runtime-host-dependent tests can fail in unusual CI/kernel environments (though generally stable).

**Study notes**
- Strong coverage of parser edge cases; weaker coverage of caching/error semantics (`sync.Once` behavior, nil-pointer risk).
- Good candidate for refactor toward sentinel errors or typed errors if long-term test stability is a priority.

