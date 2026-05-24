# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/mountopts/mountopts_others.go

Source group: `group-033693-bd5de34a00af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/mountopts/mountopts_linux.go`

**Purpose**
- Linux-specific rootless mount-option normalization for bind mounts.
- Ensures bind remounts preserve kernel-enforced `CL_UNPRIVILEGED`-locked flags to avoid failures in user namespaces (referenced by BuildKit issue `#3098`).

**Important symbols / configuration**
- `UnprivilegedMountFlags(path string) ([]string, error)`
  - Calls `unix.Statfs` on `path`.
  - Maps selected `statfs.Flags` bits to mount option strings: `ro`, `nodev`, `noexec`, `nosuid`, `noatime`, `relatime`, `nodiratime`.
  - Returns only flags currently set on the source mount.
- `FixUp(mounts []mount.Mount) ([]mount.Mount, error)`
  - For entries containing `bind`/`rbind`, appends unprivileged flags from source mount and deduplicates options.
- `FixUpOCI(mounts []specs.Mount) ([]specs.Mount, error)`
  - Same logic as `FixUp`, but for OCI runtime-spec mount type.

**Dependencies**
- `github.com/containerd/containerd/v2/core/mount` (`mount.Mount` form).
- `github.com/opencontainers/runtime-spec/specs-go` (`specs.Mount` form).
- `github.com/moby/buildkit/util/bkslices` (`Dedupe`).
- `golang.org/x/sys/unix` (`Statfs`, mount flag constants).
- `github.com/pkg/errors` (wrapped context on failure).

**Integration role**
- Sits in BuildKit rootless utility path; likely called before mount execution/OCI spec emission to make mount option sets kernel-compatible in rootless contexts.
- Provides a shared fix path for both containerd mount structs and OCI mount structs.

**Risks / edge cases**
- Option ordering is affected by map iteration (non-deterministic append order), though semantically likely harmless.
- `Statfs` failure on source path aborts the entire fix-up flow.
- Logic only applies to mounts explicitly marked `bind`/`rbind`; other mount types are untouched.
- Flag mapping is a curated subset tied to kernel behavior references; future kernel changes may require updates.

**Study notes**
- This file is effectively a compatibility shim between Linux mount semantics and rootless runtime constraints.
- `FixUp` and `FixUpOCI` are duplicated patterns; useful to track if upstream refactors to generic helper.
- Key behavior: preserve source mount security/namespace-relevant flags when bind-remounting.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/rootless/mountopts/mountopts_others.go`

**Purpose**
- Non-Linux fallback implementation for the same API surface.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `UnprivilegedMountFlags` returns empty slice and no error.
- `FixUp` / `FixUpOCI` are no-ops returning inputs unchanged.

**Dependencies**
- Same type dependencies for signatures (`containerd` mount and OCI specs), but no platform syscalls or flag logic.

**Integration role**
- Keeps cross-platform builds compiling cleanly while making mount flag fix-up Linux-only.
- Ensures callers can invoke these functions unconditionally without platform branching.

**Risks / edge cases**
- Behavior divergence by platform is intentional; callers must not assume flag augmentation occurred outside Linux.
- Returning empty flags may hide assumptions in tests if they are not platform-aware.

**Study notes**
- This is a standard stub pattern: preserve API contract, disable Linux-specific behavior via build constraints.
- Useful marker when tracing rootless behavior differences across OS targets.

