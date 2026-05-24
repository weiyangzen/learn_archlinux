# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-028834-2c65d3e1d737`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

### Purpose
Defines internal package-level constants for `filepath-securejoin`; this file currently provides a single safety bound used during path/symlink resolution.

### Important symbols / configuration
- `const MaxSymlinkLimit = 255`
  - Upper bound on symlinks followed during one lookup before treating it as loop-like failure (`-ELOOP` behavior).
  - Comment notes Linux kernel’s internal limit is 40, so this library chooses a higher internal ceiling.

### Dependencies
- No imports and no runtime dependencies.
- Consumed by other internal resolution logic in the vendored `filepath-securejoin` package.

### Integration role
- Centralizes a traversal guard used by secure path-joining / lookup routines.
- Acts as a defense/control knob against pathological or malicious symlink chains in container/runtime filesystem handling paths.

### Risks / caveats
- `255` is substantially above Linux’s noted `40`; if mismatched with caller expectations, behavior may differ from kernel-level traversal limits.
- Changing this constant can alter security/performance characteristics globally in lookup code (too high: more work before fail; too low: potential false failures on legitimate deep links).

### Study notes
- This is a policy constant, not algorithmic logic; to understand impact, trace where `MaxSymlinkLimit` is checked in path resolution loops.
- Because this is vendored under `containerd`, upstream changes to `filepath-securejoin` may modify this value independently; compare during dependency updates.

