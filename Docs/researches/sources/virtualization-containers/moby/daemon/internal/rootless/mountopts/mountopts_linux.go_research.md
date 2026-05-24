# Research: sources/virtualization-containers/moby/daemon/internal/rootless/mountopts/mountopts_linux.go

Source group: `group-032487-c0b3a59bb83b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/rootless/mountopts/mountopts_linux.go`

### Purpose
Provides `UnprivilegedMountFlags(path string) ([]string, error)` to detect mount flags on the filesystem containing `path` that must be preserved for unprivileged/user-namespace bind remount flows. This avoids kernel rejections when remounting with options under rootless constraints.

### Important symbols / configuration
- `UnprivilegedMountFlags`:
  - Calls `unix.Statfs` to read `Statfs_t.Flags`.
  - Maps selected Linux mount flag bits to option strings:
    - `MS_RDONLY -> ro`
    - `MS_NODEV -> nodev`
    - `MS_NOEXEC -> noexec`
    - `MS_NOSUID -> nosuid`
    - `MS_NOATIME -> noatime`
    - `MS_RELATIME -> relatime`
    - `MS_NODIRATIME -> nodiratime`
  - Returns only flags currently set on the containing mount.
- In-code TODO:
  - Move implementation to `github.com/moby/sys/mount`.
  - Keep BuildKit copy aligned (explicit link referenced in comment).

### Dependencies
- External package: `golang.org/x/sys/unix`.
- Kernel contract dependency: expected unprivileged-locked mount flags (comment references Linux `fs/namespace.c` list).

### Integration role
Used by rootless daemon mount handling to synthesize safe mount option sets for bind/remount operations. It acts as a compatibility guardrail between Moby’s rootless logic and kernel mount permission rules in user namespaces.

### Risks / caveats
- Uses a Go `map` iteration for flag collection, so returned option order is non-deterministic.
- Hardcoded flag list can drift from kernel behavior over time.
- `Statfs(path)` observes the mount containing `path`; caller must ensure `path` is on the intended mount.
- Any statfs failure is propagated directly and must be handled by callers.

### Study notes
- This is Linux-specific (`*_linux.go`) and rootless-specific internal plumbing.
- Function is intentionally narrow: detect-and-pass-through only, no mount mutation.
- The TODO signals technical debt and duplication risk across Moby/BuildKit unless centralized.

