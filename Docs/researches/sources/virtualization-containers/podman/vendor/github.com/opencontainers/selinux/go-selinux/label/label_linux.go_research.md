# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-035434-dfbd062bba0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

**Purpose**
- Provides SELinux mount-option string formatting helpers, independent of OS-specific relabel logic.
- `Init()` eagerly touches `selinux.GetEnabled()` to initialize/cache SELinux state.

**Important symbols / configuration**
- `FormatMountLabel(src, mountLabel)` delegates to `FormatMountLabelByType(..., "context")`.
- `FormatMountLabelByType(src, mountLabel, contextType)` appends `contextType="<label>"` to existing mount options.
- Uses `%q` for quoted label values in mount option output.

**Dependencies**
- `fmt` for string formatting.
- `github.com/opencontainers/selinux/go-selinux` for SELinux enablement probe.

**Integration role**
- Utility layer used by container runtime mount flows to apply SELinux labels via mount options (`context`, potentially `fscontext`, etc.).

**Risks / caveats**
- No validation of `contextType` or `mountLabel`; caller controls correctness.
- Behavior is string-concatenation only; malformed `src` options are not sanitized.

**Study notes**
- Verify call sites choose `context` vs `fscontext` intentionally, since semantics differ for file relabel behavior post-mount.

---

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

**Purpose**
- Linux implementation of SELinux process/mount label initialization and relabel helpers for containers.

**Important symbols / configuration**
- `validOptions`: accepted label opts: `disable`, `type`, `filetype`, `user`, `role`, `level`.
- `ErrIncompatibleLabel`: returned when both `z` and `Z` are requested.
- `InitLabels(options []string)`:
  - No-op if SELinux disabled.
  - Starts from `selinux.ContainerLabels()`.
  - Supports `disable` special case -> empty process label + `selinux.PrivContainerMountLabel()`.
  - Parses `key:value` opts; `filetype` maps to mount context `type`.
  - Propagates `level`/`user` into mount context.
  - If process MCS level changes, releases old reservation and reserves new (`ReserveLabelV2`), tolerating `ErrMCSAlreadyExists`.
- `SetFileLabel`, `SetFileCreateLabel`: SELinux-gated wrappers.
- `Relabel(path, fileLabel, shared)`:
  - If `shared`, rewrites label level to `s0` before recursive `Chcon`.
  - Path relabeled last (per comment contract).
- `Validate`, `RelabelNeeded`, `IsShared`: simple `z`/`Z` marker checks.

**Dependencies**
- Stdlib: `errors`, `fmt`, `strings`.
- SELinux package APIs: `GetEnabled`, `ContainerLabels`, `NewContext`, `ReleaseLabel`, `ReserveLabelV2`, `PrivContainerMountLabel`, `SetFileLabel`, `SetFSCreateLabel`, `Chcon`.

**Integration role**
- Core glue between user-provided security opts and concrete SELinux labels used for container processes, mounts, and volume relabeling.

**Risks / caveats**
- `Validate`/`RelabelNeeded`/`IsShared` use substring checks; can misfire on unrelated `z`/`Z` occurrences.
- Option parser requires exact `key:value` format; no trimming/normalization.
- Label reservation/release lifecycle is subtle; mistakes in callers could leak or collide MCS reservations.
- `disable` path intentionally returns a mount label not usable by confined labels; caller must understand resulting access constraints.

**Study notes**
- Inspect SELinux package implementations of `ContainerLabels`, `ReserveLabelV2`, and `PrivContainerMountLabel` to confirm reservation scope and failure modes.
- Trace runtime call sites passing label options (`z`, `Z`, `level:...`) to verify expected behavior across pods/shared volumes.

---

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

**Purpose**
- Non-Linux build stub (`//go:build !linux`) providing no-op implementations so code compiles and runs without SELinux behavior.

**Important symbols / configuration**
- `InitLabels` returns empty labels, nil error.
- `SetFileLabel`, `SetFileCreateLabel`, `Relabel`, `Validate` all return nil.
- `DisableSecOpt` returns `nil`.
- `RelabelNeeded` / `IsShared` always `false`.

**Dependencies**
- None (no SELinux package import).

**Integration role**
- Platform abstraction fallback: keeps higher-level container code portable while disabling SELinux-specific effects outside Linux.

**Risks / caveats**
- Silent no-op behavior can hide labeling assumptions in cross-platform tests.
- Callers must not rely on SELinux enforcement outcomes when built for non-Linux targets.

**Study notes**
- Check whether higher layers gate SELinux-dependent security expectations by OS/SELinux availability to avoid false confidence in tests on non-Linux hosts.

