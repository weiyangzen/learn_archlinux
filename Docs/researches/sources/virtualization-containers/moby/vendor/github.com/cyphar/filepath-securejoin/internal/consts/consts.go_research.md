# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-033271-7ee709d44871`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

**Purpose**
- Defines internal package-level constants for `filepath-securejoin`.
- This file currently provides a single global guardrail for symlink resolution depth.

**Important symbols / configuration**
- `const MaxSymlinkLimit = 255`
  - Upper bound on symlinks followed during one lookup before treating it as loop/excess (`-ELOOP` behavior in comments).
  - Inline note: Linux kernel internal limit is ~40 at time of writing, but library chooses a higher software-side cap.

**Dependencies**
- No imports; pure constant declaration.
- Consumed by other internal resolution/walk logic in `filepath-securejoin` (not shown in this chunk).

**Integration role**
- Centralizes traversal safety policy so symlink-following code can share one consistent limit.
- In vendored Moby context, this contributes to path-hardening behavior when resolving potentially attacker-controlled paths in container/filesystem workflows.

**Risks / caveats**
- `255` vs kernel `40` can create expectation mismatch: library may continue logical resolution attempts longer than OS would allow in syscall paths.
- If used in purely userspace traversal loops, too-high limits can increase worst-case CPU work on adversarial symlink chains.
- As an internal constant, changing it affects behavior repo-wide; compatibility/perf implications should be evaluated.

**Study notes**
- Compare all callers of `MaxSymlinkLimit` to confirm whether they emulate kernel semantics or implement independent userspace traversal.
- Check tests for loop detection boundaries and whether they assert Linux-like behavior or library-specific policy.

