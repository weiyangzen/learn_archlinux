# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/include/net/if.h

Source group: `group-004067-60aebd7ebace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/include/net/if.h`

**Purpose**
- Minimal compatibility header exposing interface-name/index conversion APIs (`if_nametoindex`, `if_indextoname`) and a name-size constant for code that expects a `net/if.h`-style surface.

**Important symbols / configuration**
- `#include <linux/if.h>`: pulls low-level Linux interface definitions.
- `#define IF_NAMESIZE 16`: fixed interface-name buffer size used by this header’s API declarations.
- Function declarations:
  - `unsigned int if_nametoindex(const char *__ifname) __THROW;`
  - `char *if_indextoname(unsigned int __ifindex, char __ifname[IF_NAMESIZE]) __THROW;`

**Dependencies**
- Linux UAPI header: `<linux/if.h>`.
- Uses `__THROW`, so it depends on libc/compiler macro plumbing being available via prior includes in the build environment.

**Integration role**
- Acts as a thin local include-layer in `libnm-systemd-shared` so code can use interface index/name conversion prototypes with controlled include behavior.
- Likely part of portability/namespace control in the vendored shared “basic/include” tree.

**Risks / caveats**
- Potential macro/API divergence from system libc `net/if.h` if environments differ.
- Hard-coded `IF_NAMESIZE` (`16`) must stay consistent with expected ABI assumptions.
- If `__THROW` is not defined through include order/toolchain headers, compilation can break.

**Study notes**
- Verify where `if_nametoindex` / `if_indextoname` are actually resolved at link time in this repo (libc vs shim).
- Check neighboring compatibility headers for similar libc-shadow patterns and include-order assumptions.

