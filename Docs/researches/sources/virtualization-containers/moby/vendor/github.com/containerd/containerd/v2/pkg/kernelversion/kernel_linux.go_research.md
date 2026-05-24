# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/kernelversion/kernel_linux.go

Source group: `group-033187-7db6d6aa4236`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/kernelversion/kernel_linux.go`

**Purpose**
- Provides Linux kernel version detection and comparison utilities for containerd-vendored code.
- Focuses only on `major.minor` kernel components (named `Kernel` and `Major` here), ignoring patch/build suffixes.

**Important symbols / configuration**
- `type KernelVersion { Kernel uint64; Major uint64 }`
  - Represents parsed kernel `X.Y` only.
- `(*KernelVersion).String()`
  - Returns `"X.Y"` if either field is non-zero, otherwise empty string.
- Package-level cache:
  - `currentKernelVersion *KernelVersion`
  - `kernelVersionError error`
  - `once sync.Once`
  - Ensures uname/parse path runs once per process.
- `getKernelVersion()`
  - Calls `unix.Uname`, trims NUL bytes from `uts.Release`, parses release text.
- `parseRelease(release string)`
  - Uses `fmt.Sscanf("%d.%d", ...)` to extract only first two numeric components.
- `GreaterEqualThan(minVersion KernelVersion) (bool, error)`
  - Compares current host version with provided minimum using `Kernel` then `Major`.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `sync`.
- External: `golang.org/x/sys/unix` for `Uname`.
- No local config flags; behavior is entirely runtime and host-kernel dependent.

**Integration role**
- Used as a low-level capability gate helper: higher-level features can check if host kernel meets minimum version requirements.
- Being in `vendor/.../containerd/...` indicates this is imported behavior relied on by Moby/container stack without needing direct kernel parsing elsewhere.

**Risks / edge cases**
- In `getKernelVersion`, if `unix.Uname` fails, function currently just `return`s inside `once.Do` closure without assigning `kernelVersionError`; caller may receive `(nil, nil)`, risking nil dereference in `GreaterEqualThan`.
- `parseRelease` ignores patch level and distro suffix by design; acceptable for coarse gates, but insufficient for checks needing exact patch-level semantics.
- `String()` returns empty for `0.0`; could hide invalid/uninitialized versions in logs.
- `sync.Once` means one-time failure/success is sticky for process lifetime.

**Study notes**
- Naming can be slightly misleading: `Major` is actually the second component (`minor` in common semver phrasing).
- Parsing strategy intentionally tolerates kernel strings like `3.12.25-gentoo` and `3.12-1-amd64`.
- If auditing kernel-gated behavior, trace all call sites of `GreaterEqualThan` to confirm whether coarse `X.Y` comparison is sufficient.

