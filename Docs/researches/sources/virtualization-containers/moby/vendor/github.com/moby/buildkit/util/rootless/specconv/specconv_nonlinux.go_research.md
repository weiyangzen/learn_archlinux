# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/specconv/specconv_nonlinux.go

Source group: `group-033694-c641404e2980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/specconv/specconv_linux.go`

**Purpose**
- Provides Linux-specific rootless OCI spec adaptation for BuildKit/runc by mutating a `specs.Spec` in place.
- Implements a pragmatic compatibility workaround: strip `/sys` mounts and disable cgroup settings.

**Important symbols / configuration**
- `func ToRootless(spec *specs.Spec) error`
- Mount filtering rule: drops any mount where `strings.HasPrefix(mount.Destination, "/sys")`.
- Cgroup disabling:
- `spec.Linux.Resources = nil`
- `spec.Linux.CgroupsPath = ""`
- Function always returns `nil` on Linux.

**Dependencies**
- `github.com/opencontainers/runtime-spec/specs-go` (`specs.Spec`, `specs.Mount`)
- Go stdlib `strings` for destination prefix matching.

**Integration role**
- Sits in BuildKit rootless conversion path before container runtime launch.
- Prevents rootless runtime failures related to mounting `/sys` and applying cgroup config in unprivileged contexts.

**Risks / edge cases**
- Assumes `spec.Linux` is non-nil; otherwise potential nil dereference when setting `Resources`/`CgroupsPath`.
- Prefix match is broad (`"/sys"`), so unusual destinations like `"/sysfoo"` would also be removed.
- Behavior intentionally removes kernel/cgroup visibility from container workloads; software expecting `/sys` or cgroup files may break.

**Study notes**
- Inline comments document historical runc limitation/workaround context (including cgroup read-only complexity).
- This is compatibility-first logic, not feature-preserving logic.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/specconv/specconv_nonlinux.go`

**Purpose**
- Non-Linux build stub for the same API; explicitly marks rootless spec conversion unsupported on non-Linux targets.

**Important symbols / configuration**
- Build tag: `//go:build !linux`
- `func ToRootless(spec *specs.Spec) error` returns error with runtime OS name.
- Error text currently contains a typo: `"not implemented on on %s"`.

**Dependencies**
- `runtime` (`runtime.GOOS`) for platform name.
- `github.com/opencontainers/runtime-spec/specs-go` for type compatibility.
- `github.com/pkg/errors` for formatted error creation.

**Integration role**
- Keeps package API uniform across platforms while failing fast where Linux-specific behavior is unavailable.
- Ensures callers can compile on non-Linux and handle unsupported operation at runtime.

**Risks / edge cases**
- No-op behavior is not provided; callers must check and handle returned error.
- Minor quality issue in error string typo can hinder polish/log clarity, but not functionality.

**Study notes**
- Clear split with Linux file via build constraints; this file exists primarily for portability and explicit failure semantics.

