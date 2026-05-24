# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netash/ash.h

Source group: `group-003126-c76dbd23c0ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/netash/ash.h`

### Purpose
Defines the Linux userspace socket address structure and constants for `AF_ASH` sockets inside glibc’s Linux sysdeps tree. This is a low-level ABI-facing header intended to match kernel socket expectations.

### Important symbols / configuration
- `struct sockaddr_ash`
  - Uses `__SOCKADDR_COMMON(sash_)` for standard sockaddr prefix fields (family, etc.).
  - `int sash_ifindex`: interface index selector.
  - `unsigned char sash_channel`: logical channel selector.
  - `unsigned int sash_plen`: prefix length/size metadata.
  - `unsigned char sash_prefix[16]`: fixed-size prefix storage.
- Channel constants:
  - `ASH_CHANNEL_ANY` = `0`
  - `ASH_CHANNEL_CONTROL` = `1`
  - `ASH_CHANNEL_REALTIME` = `2`
- Include guard: `_NETASH_ASH_H`.
- Attribute marker: `__attribute_struct_may_alias__` indicates aliasing-sensitive layout intent.

### Dependencies
- `<features.h>`: glibc feature/attribute macro plumbing.
- `<bits/sockaddr.h>`: provides `__SOCKADDR_COMMON` and sockaddr compatibility machinery.
- Implicit dependency on Linux kernel AF_ASH definitions/ABI consistency.

### Integration role
Acts as the canonical glibc-side definition for applications and libc internals that build or parse `sockaddr` data for `AF_ASH`. It bridges generic socket APIs (`bind`, `connect`, etc.) with ASH-specific addressing fields.

### Risks / compatibility concerns
- **ABI/layout sensitivity**: field order/types must stay kernel-compatible; changes can break socket calls.
- **Type-size portability**: `int`/`unsigned int` assumptions can matter across architectures if kernel expects exact widths.
- **Validation burden**: `sash_channel`, `sash_plen`, and `sash_prefix` bounds/semantics are not enforced here; callers must validate.
- **Alias/packing subtleties**: the may-alias attribute hints at strict aliasing concerns in low-level code.

### Study notes
- Compare against corresponding Linux UAPI header to confirm exact struct/constant parity.
- Trace where glibc exposes or uses `AF_ASH` to understand runtime behavior and feature gating.
- Review how `__SOCKADDR_COMMON` expands on target architectures when auditing binary layout.

