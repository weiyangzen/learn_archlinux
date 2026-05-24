# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go

Source group: `group-037093-7d81b0095e3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/internal/consts/consts.go`

### Purpose
Defines internal package-level constants for `filepath-securejoin`; this file currently exposes a single symlink traversal cap used across lookup logic.

### Important symbols / configuration
- `const MaxSymlinkLimit = 255`
  - Documented as the maximum symlinks allowed during one lookup before returning `-ELOOP`.
  - Comment notes Linux’s internal limit is `40`, but this library sets a higher guardrail (`255`).

### Dependencies
- No imports or runtime dependencies.
- Pure compile-time constant module (`internal/consts`), intended for internal consumers within the vendored library.

### Integration role
- Serves as a central policy value for symlink resolution behavior in secure path-join / lookup code.
- By centralizing the limit, other internal components can enforce consistent loop-prevention semantics.

### Risks / caveats
- Limit mismatch vs kernel behavior (`255` vs Linux `40`) may lead to:
  - Extra user-space traversal work before failure in some paths.
  - Behavior differences across platforms or compared to kernel/path-walk expectations.
- Changing this constant impacts security/performance tradeoffs globally in path resolution logic.

### Study notes
- Treat this as a policy knob balancing safety (loop protection) and compatibility (deep symlink chains).
- Follow-up reading should locate where `MaxSymlinkLimit` is consumed to confirm exact error mapping and traversal accounting.

