# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-037275-70369add51df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

**Purpose**
- Defines internal constant(s) shared across `filepath-securejoin`.
- Centralizes symlink traversal limit policy for secure path resolution logic.

**Important symbols / configuration**
- `const MaxSymlinkLimit = 255`
  - Documented as the maximum symlink traversals allowed in one lookup before returning `-ELOOP`.
  - Inline note says Linux internal limit is ~40 at time of writing, but library uses a higher guardrail (255).

**Dependencies**
- No imports; standalone constant-only file.
- Consumed by other internal resolver components in the vendored `filepath-securejoin` package.

**Integration role**
- Acts as a safety/control knob for symlink resolution loops in secure-join path handling.
- Impacts behavior in container/image tooling paths that rely on this vendored library (here under Skopeo vendor tree).

**Risks / considerations**
- If set too high: more work before loop detection, potential performance cost on adversarial path graphs.
- If set too low: could reject valid-but-deep symlink chains.
- Divergence from kernel-level behavior (commented Linux ~40 vs 255 here) may create expectation mismatches during debugging.

**Study notes**
- This file is policy-only; actual enforcement path should be traced where `MaxSymlinkLimit` is checked.
- Useful follow-up: locate call sites to confirm whether this is absolute limit or combined with other loop-detection logic.

