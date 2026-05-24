# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-033873-118674ac61e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

- **Purpose**
  - Provides SELinux label helper utilities that are platform-neutral, mainly mount option string formatting.
  - `Init()` triggers SELinux enablement check side effects via `selinux.GetEnabled()`.

- **Important symbols / configuration**
  - `FormatMountLabel(src, mountLabel)` wraps `FormatMountLabelByType(..., "context")`.
  - `FormatMountLabelByType(src, mountLabel, contextType)` appends `contextType="label"` to mount options (quoted via `%q`), preserving existing options if present.

- **Dependencies**
  - `fmt` for string formatting.
  - `github.com/opencontainers/selinux/go-selinux` for SELinux runtime probing.

- **Integration role**
  - Used by higher-level container mount flows to build kernel mount option strings with SELinux context controls.

- **Risks / edge cases**
  - If caller passes malformed `src`, function still concatenates blindly.
  - Correctness depends on caller choosing proper `contextType` (`context` vs `fscontext`) for intended relabel behavior.

- **Study notes**
  - Distinction between `context` and `fscontext` is security-relevant: one can prevent/allow later file relabel changes on mount content.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

- **Purpose**
  - Linux-specific SELinux labeling logic for containers: initializing process/mount labels, relabeling files, validating relabel flags.

- **Important symbols / configuration**
  - `validOptions`: accepted label modifiers (`user`, `role`, `level`, `type`, `filetype`).
  - `ErrIncompatibleLabel`: rejects simultaneous `z` and `Z`.
  - `InitLabels(options []string)`:
    - Returns empty labels when SELinux disabled.
    - Special-cases `"disable"` to use `selinux.PrivContainerMountLabel()`.
    - Starts from `selinux.ContainerLabels()`, parses options (`k:v`), mutates process/mount contexts.
    - Reserves new MCS level via `ReserveLabelV2` when level changes.
    - Releases labels on error via deferred cleanup.
  - `SetFileLabel`, `SetFileCreateLabel`, `Relabel` perform guarded SELinux ops only when enabled.
  - `Relabel(shared=true)` forces level to `s0` for shared content.
  - `Validate`, `RelabelNeeded`, `IsShared` implement simple `z`/`Z` flag checks.

- **Dependencies**
  - `errors`, `fmt`, `strings`.
  - Core SELinux package APIs: `GetEnabled`, `ContainerLabels`, `NewContext`, `ReleaseLabel`, `ReserveLabelV2`, `SetFileLabel`, `SetFSCreateLabel`, `Chcon`, `PrivContainerMountLabel`.

- **Integration role**
  - Central adapter between container runtime security options and actual SELinux process/file/mount labeling behavior in Linux deployments.

- **Risks / edge cases**
  - `Validate`/`RelabelNeeded`/`IsShared` use substring checks, not structured option parsing; accidental matches are possible if input format changes.
  - User-provided `level` bypasses uniqueness enforcement (documented), so cross-container conflicts are possible unless orchestrator manages it.
  - Option parser requires exact `k:v` form; malformed strings fail hard.

- **Study notes**
  - Label lifecycle management is important: `ReleaseLabel` on failures and MCS reservation on custom levels prevent leakage/collisions.
  - `"disable"` handling is backward-compatible even when mixed with other options.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

- **Purpose**
  - Non-Linux build stub (`//go:build !linux`) that provides no-op implementations for label APIs.

- **Important symbols / configuration**
  - All exported functions return neutral defaults (`nil`, `false`, empty strings), including `InitLabels`, `Relabel`, `Validate`, `RelabelNeeded`, `IsShared`, `DisableSecOpt`.

- **Dependencies**
  - None; intentionally minimal.

- **Integration role**
  - Keeps cross-platform builds compiling without SELinux functionality.
  - Ensures callers can invoke label package unconditionally while behavior degrades gracefully off Linux.

- **Risks / edge cases**
  - Silent no-op behavior can mask security expectation mismatches if callers assume SELinux enforcement exists on non-Linux targets.

- **Study notes**
  - Build-tag split is the package’s portability mechanism; behavior differences must be understood by upstream runtime logic/tests.

