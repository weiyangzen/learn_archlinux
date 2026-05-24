# Research: sources/base-system/networkmanager/src/nm-compat-headers/linux/if_addr.h

Source group: `group-004090-21342e14af7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-compat-headers/linux/if_addr.h`

### Purpose
Compatibility shim for Linux address flags used by NetworkManager code. It wraps `<linux/if_addr.h>` and defines missing flag macros when building against older kernel headers.

### Important symbols / configuration
- Include guard: `__NM_COMPAT_HEADER_LINUX_IF_ADDR_H__`
- Upstream include: `<linux/if_addr.h>`
- Conditional fallback defines:
  - `IFA_F_MANAGETEMPADDR` → `0x100` (only if not already defined)
  - `IFA_F_NOPREFIXROUTE` → `0x200` (only if not already defined)

### Dependencies
- Kernel UAPI header: `linux/if_addr.h`
- Preprocessor feature detection via `#ifndef` to avoid redefining symbols already provided by newer headers.

### Integration role
- Part of `nm-compat-headers`, so it normalizes header-level API differences across environments.
- Lets NM source reference these flags unconditionally without scattering version checks across runtime code.

### Risks
- Hardcoded fallback values must match kernel definitions exactly; mismatch would cause incorrect netlink/address flag behavior.
- Compatibility layer can hide too-old build environments where other related symbols/semantics may still differ.

### Study notes
- Verify where these flags are consumed in NM (address add/update paths) to understand behavioral impact.
- Cross-check fallback constants against current Linux UAPI values when updating toolchains or vendored compat headers.

