# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-035199-3a6274f9fab2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

### Purpose
Defines internal package-level constants for `filepath-securejoin`; this file currently provides the symlink traversal cap used during path resolution.

### Important Symbols / Configuration
- `const MaxSymlinkLimit = 255`
  - Documented as the maximum symlink count allowed in one lookup before returning `-ELOOP`.
  - Comment notes Linux internal limit is 40 at time of writing, so this is intentionally higher than kernel behavior.

### Dependencies
- No imports and no runtime dependencies.
- Used as shared configuration by other internal resolver/lookup logic in the vendored `filepath-securejoin` code.

### Integration Role
- Centralizes a safety/control threshold for symlink-following logic.
- Ensures all internal callers can use one consistent limit instead of hardcoding values in multiple places.

### Risks / Caveats
- Value mismatch vs Linux note (`255` vs `40`) can cause confusion during debugging or behavior comparisons with kernel-level path resolution.
- If this constant is too high, userspace resolution may do extra work before failing (potential performance/DoS surface in adversarial symlink chains).
- As vendored code, local changes may diverge from upstream and complicate future vendor updates.

### Study Notes
- Verify where `MaxSymlinkLimit` is enforced in the resolver path and whether failures map cleanly to expected `ELOOP` behavior.
- Compare behavior on non-Linux platforms where kernel limits differ; this constant may define cross-platform consistency policy.
- Track upstream `filepath-securejoin` rationale/changelog for why `255` was chosen.

