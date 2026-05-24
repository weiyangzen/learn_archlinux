# Research: sources/base-system/systemd/src/include/override/net/if_arp.h

Source group: `group-008667-70c79669a183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/include/override/net/if.h`

**Purpose**
- Provides a local override shim for `<net/if.h>` by exposing Linux kernel interface definitions via `<linux/if.h>`, while declaring expected libc-style name/index conversion APIs.

**Important symbols / configuration**
- `#define IF_NAMESIZE 16`
  - Sets interface-name buffer size constant expected by callers.
- Function declarations:
  - `unsigned int if_nametoindex(const char *__ifname);`
  - `char *if_indextoname(unsigned int __ifindex, char __ifname[IF_NAMESIZE]);`

**Dependencies**
- Direct include: `<linux/if.h>` (exported for include-what-you-use behavior).

**Integration role**
- Acts as a compatibility header inside systemd’s override include tree so code can rely on net-interface constants/prototypes even when standard libc headers differ or are unavailable in the build environment.

**Risks**
- Hardcoding `IF_NAMESIZE` could diverge from platform libc/kernel expectations if upstream values change.
- Declaring libc-like functions without matching implementation/ABI in the linked environment could cause link/runtime issues.
- Linux-specific include path limits portability to non-Linux platforms.

**Study notes**
- Verify where this override include path is injected in the build to understand precedence over system headers.
- Check whether systemd links against libc implementations of `if_nametoindex`/`if_indextoname` or provides internal fallbacks.

---

## `sources/base-system/systemd/src/include/override/net/if_arp.h`

**Purpose**
- Minimal override shim for `<net/if_arp.h>` that re-exports Linux ARP interface definitions.

**Important symbols / configuration**
- No local symbols are defined; all content comes from included kernel header.

**Dependencies**
- Direct include: `<linux/if_arp.h>` (exported for IWYU/include propagation).

**Integration role**
- Ensures code including net ARP header gets Linux ARP constants/types through systemd’s controlled override include layer.

**Risks**
- Linux-only dependency and potential mismatch versus libc `<net/if_arp.h>` expectations on unusual toolchains.
- Behavior depends entirely on kernel UAPI header version present in the build environment.

**Study notes**
- Compare with native libc `<net/if_arp.h>` on target distros to detect any ABI/API drift.
- Trace consumers of this header to confirm they only need constants/types and not libc-specific wrappers.

