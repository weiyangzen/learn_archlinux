# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-027663-97669101b900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

### Purpose
Defines internal package-level constants for `filepath-securejoin`; this file currently centralizes the symlink traversal cap used during secure path resolution.

### Important Symbols / Configuration
- `const MaxSymlinkLimit = 255`
  - Upper bound on symlink dereferences in one lookup before treating it as loop-like behavior (`-ELOOP` semantics).
  - Comment notes Linux kernel’s internal limit is ~40, so this library chooses a higher, library-specific ceiling.

### Dependencies
- No imports; pure constant definition.
- Consumed by other internal resolution/walk logic in the vendored `filepath-securejoin` package.

### Integration Role
- Acts as a shared guardrail for symlink-walking routines.
- Helps enforce termination and denial-of-service resistance in secure path joins, especially in container/runtime filesystem boundary handling (relevant in Buildah vendored codepaths).

### Risks / Tradeoffs
- `255` being much higher than Linux’s noted ~40 may:
  - Allow deeper traversal work before failing, increasing worst-case CPU/path-walk cost.
  - Create behavioral differences from kernel/user expectations around loop cutoff.
- Too low a limit would break legitimate deep symlink chains; this value reflects a compatibility/permissiveness tradeoff.

### Study Notes
- Verify where `MaxSymlinkLimit` is checked (counter increment points and exact error mapping).
- Compare with other runtimes/libs (`runc`, `openat2`-style resolvers) to understand why `255` was chosen.
- Confirm whether platform-specific behavior exists or if this constant is uniformly applied across OS targets.

