# Research: sources/base-system/glibc/argp/bits/argp-ldbl.h

Source group: `group-002208-b361b05d3818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/argp/bits/argp-ldbl.h`

### Purpose
Provides long-double ABI redirection declarations for `argp` error-reporting functions when building with `-mlong-double-64`. It is an internal glibc `bits/` header used to keep symbol/ABI behavior correct across long-double variants.

### Important symbols / configuration
- `_ARGP_H` include guard check:
  - Enforces inclusion only via `<argp.h>`, preventing direct internal-header use.
- `__LDBL_REDIR_DECL (argp_error)`
- `__LDBL_REDIR_DECL (argp_failure)`
  - These macros declare redirected interfaces for the named functions under glibc’s long-double compatibility machinery.

### Dependencies
- Requires `<argp.h>` to have been included first (for `_ARGP_H` and related context).
- Relies on glibc internal macro infrastructure for `__LDBL_REDIR_DECL` (defined elsewhere in libc headers/configuration).

### Integration role
Acts as a narrow ABI-plumbing layer within glibc’s argp subsystem. It does not implement behavior; it ensures the correct declarations are exposed so callers link to the right symbol variants in long-double-64 configurations.

### Risks / caveats
- Internal-only header: direct consumer use is intentionally blocked.
- ABI-sensitive: incorrect or missing redirection declarations could cause symbol mismatch/link-time or runtime compatibility issues on affected architectures/toolchains.
- Easy to overlook because content is minimal but tied to global libc ABI policy.

### Study notes
- Read alongside `<argp.h>` to see where this bits header is pulled in.
- Trace `__LDBL_REDIR_DECL` definitions/usages in glibc to understand how declaration-level redirection maps to actual symbol versioning/aliases.
- Compare with similar `*-ldbl.h` headers in glibc for pattern consistency.

