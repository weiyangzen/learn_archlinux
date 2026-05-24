# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-028944-58761277db66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

**Purpose**
- Provides mount-option string formatting helpers for applying SELinux labels at mount time.
- Keeps a minimal `Init()` hook that triggers SELinux enablement detection.

**Important symbols / configuration**
- `Init()`: calls `selinux.GetEnabled()` for side-effectful initialization.
- `FormatMountLabel(src, mountLabel)`: convenience wrapper using `context` option.
- `FormatMountLabelByType(src, mountLabel, contextType)`: appends `contextType="label"` into mount options.
- Behavior detail: if `mountLabel == ""`, returns `src` unchanged.

**Dependencies**
- `fmt` for string construction/quoting.
- `github.com/opencontainers/selinux/go-selinux` for SELinux state probe.

**Integration role**
- Used by higher-level runtime/mount code to generate final mount option strings safely and consistently.
- Abstracts SELinux mount labeling syntax from callers.

**Risks / edge cases**
- String-based option concatenation is simple; malformed `src` from caller is not validated.
- `context` vs `fscontext` semantics are caller-controlled via `contextType`; wrong choice can change write-label behavior.
- No escaping/validation beyond `%q` on label value.

**Study notes**
- This file is policy-neutral formatting glue; actual SELinux enforcement logic lives in linux-specific files and `go-selinux`.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

**Purpose**
- Linux implementation of SELinux label lifecycle for containers: initialize process/mount labels, relabel paths, and validate relabel options.

**Important symbols / configuration**
- `validOptions`: accepted label modifiers (`disable`, `type`, `filetype`, `user`, `role`, `level`).
- `ErrIncompatibleLabel`: rejects simultaneous `z` and `Z`.
- `InitLabels(options []string)`:
  - No-op if SELinux disabled.
  - Starts from `selinux.ContainerLabels()`.
  - Parses options `key:value`, supports `disable`.
  - `filetype` maps to mount context `type`.
  - `user`/`level` propagate to both process and mount context.
  - Reserves/releases labels (`ReserveLabel`, `ReleaseLabel`) to manage MCS uniqueness.
- `SetFileLabel`, `SetFileCreateLabel`: gated by SELinux enabled checks.
- `Relabel(path, fileLabel, shared)`:
  - No-op if disabled/empty label.
  - If shared, forces context level to `s0`.
  - Calls recursive `selinux.Chcon(..., true)`.
- `Validate`, `RelabelNeeded`, `IsShared`: string checks for `z`/`Z`.

**Dependencies**
- Standard: `errors`, `fmt`, `strings`.
- External: `github.com/opencontainers/selinux/go-selinux` (context parsing, label allocation, relabel operations).

**Integration role**
- Core bridge from container runtime security options to concrete SELinux contexts on Linux.
- Drives both process labeling and filesystem labeling behavior before/around container start.

**Risks / edge cases**
- Option parsing is strict (`key:value`); malformed options hard-fail.
- `Validate`/`RelabelNeeded`/`IsShared` use substring checks; any incidental `z`/`Z` in unrelated text may match.
- Label reservation/release correctness is critical; leaks or premature release could affect MCS reuse/isolation.
- `disable` path returns privileged mount label; misuse may broaden access.
- Recursive relabel (`Chcon` with recurse=true) can be expensive on large trees.

**Study notes**
- Understand SELinux `z` (shared) vs `Z` (private) semantics when mapping runtime flags.
- Follow label allocation flow (`ContainerLabels` + reserve/release) to reason about multi-container isolation.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

**Purpose**
- Non-Linux stub implementation to keep API compatibility when SELinux is unavailable.

**Important symbols / configuration**
- Build tags: `//go:build !linux`.
- Stubbed functions return neutral values/no-op:
  - `InitLabels` => empty labels, nil error.
  - Label mutation functions => nil.
  - `DisableSecOpt` => nil.
  - Validation/relabel checks => permissive false/nil.

**Dependencies**
- None beyond package declaration.

**Integration role**
- Enables cross-platform compilation of containerd vendor tree without conditional callers everywhere.
- Ensures callers can invoke label API safely on non-Linux platforms.

**Risks / edge cases**
- Silent no-op behavior can hide SELinux-dependent assumptions in cross-platform testing.
- `DisableSecOpt` presence here implies platform-specific implementations elsewhere; behavior parity must be verified at call sites.

**Study notes**
- Treat this as compatibility scaffolding, not security logic.
- When debugging label behavior, confirm target build tags and OS path first.

