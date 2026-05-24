# Research: sources/base-system/glibc/include/netinet/ether.h

Source group: `group-002337-1a277fc6d95a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/include/netinet/ether.h`

**Purpose**
- Internal glibc wrapper header for Ethernet-related interfaces, layering on top of `<inet/netinet/ether.h>`.
- Adds glibc-private declarations used by libc/NSS internals, not just public API exposure.

**Important symbols / configuration**
- Include guard pattern uses `#ifndef _NETINET_ETHER_H` (guard macro likely defined in included canonical header).
- `_ISOMAC` gate: internal-only content is excluded for strict public/installed header contexts.
- `libc_hidden_proto (ether_aton_r)` / `libc_hidden_proto (ether_ntoa_r)`:
  - Marks symbols for hidden visibility in internal libc linkage paths.
- Internal `struct etherent`:
  - Fields: `const char *e_name`, `struct ether_addr e_addr`.
  - Declared as a compatibility shim for ethers/NSS lookup workflows.
- `DECLARE_NSS_PROTOTYPES(service)` macro generates backend hooks:
  - `_setetherent`, `_endetherent`, `_getetherent_r`, `_gethostton_r`, `_getntohost_r`.
- Instantiated for `files` backend via `DECLARE_NSS_PROTOTYPES (files)`.

**Dependencies**
- `<inet/netinet/ether.h>` for base types/APIs (`struct ether_addr`, conversion routines).
- NSS types (`enum nss_status`) and libc macro machinery (`libc_hidden_proto`) from broader glibc internal headers.

**Integration role**
- Bridges public Ethernet address APIs and glibc Name Service Switch backend entry points.
- Enables internal resolver/backend code to call consistent `ethers` lookup hooks.

**Risks**
- Macro-generated prototypes can drift from backend implementations if signatures change.
- `struct etherent` being “dummy”/internal could diverge from assumptions in backend code.
- Hidden symbol use is ABI/linkage-sensitive; wrong visibility can break internal calls or interposition behavior.

**Study notes**
- Follow-up files to inspect: NSS `files` backend implementation for `ethers` lookups and where `struct etherent` is consumed.
- Check how `_ISOMAC` is defined in glibc build/install phases to understand export boundaries.

---

## `sources/base-system/glibc/include/netinet/icmp6.h`

**Purpose**
- Thin forwarding wrapper to canonical header `<inet/netinet/icmp6.h>`.

**Important symbols / configuration**
- No local declarations/macros; all content is delegated.

**Dependencies**
- Entirely dependent on `<inet/netinet/icmp6.h>` for ICMPv6 structures/constants/APIs.

**Integration role**
- Provides include-path compatibility within glibc source tree (`include/netinet/...` layer).

**Risks**
- Minimal in this wrapper itself; risk is indirect (if canonical header changes unexpectedly).

**Study notes**
- Real protocol definitions are in the delegated header; this file is structural plumbing.

---

## `sources/base-system/glibc/include/netinet/igmp.h`

**Purpose**
- Thin forwarding wrapper to `<inet/netinet/igmp.h>`.

**Important symbols / configuration**
- No local additions.

**Dependencies**
- Fully depends on canonical IGMP header under `inet/...`.

**Integration role**
- Maintains glibc internal include layout consistency.

**Risks**
- Wrapper has negligible direct risk; semantic risk lives in the target header.

**Study notes**
- Analyze `<inet/netinet/igmp.h>` for protocol-level details; this file is only an indirection layer.

---

## `sources/base-system/glibc/include/netinet/in.h`

**Purpose**
- Internal wrapper around `<inet/netinet/in.h>` with extra glibc-private symbol declarations for IPv4/IPv6 networking internals.

**Important symbols / configuration**
- `#ifndef _NETINET_IN_H` guard pattern, then includes canonical header.
- `_ISOMAC`-guarded internal declarations:
  - `libc_hidden_proto (bindresvport)`
  - Hidden/public dual handling for IPv6 well-known addresses:
    - `in6addr_loopback` with internal alias `__in6addr_loopback`
    - `in6addr_any` with internal alias `__in6addr_any`
  - Uses `__typeof(...)` to keep alias type strictly synchronized.

**Dependencies**
- `<inet/netinet/in.h>` for socket/address definitions and base externs.
- glibc visibility/internal macro framework (`libc_hidden_proto`).

**Integration role**
- Supports libc internal call paths to networking symbols without PLT overhead/interposition exposure.
- Provides internal aliases for IPv6 globals used across libc objects.

**Risks**
- Misalignment between public globals and `__` aliases can cause subtle runtime/link issues.
- Visibility mistakes can affect ABI, symbol resolution, or test expectations around interposition.

**Study notes**
- Inspect where `__in6addr_any` / `__in6addr_loopback` are defined and referenced.
- Confirm how hidden-proto strategy interacts with static/shared builds.

---

## `sources/base-system/glibc/include/netinet/ip6.h`

**Purpose**
- Thin forwarding wrapper to `<inet/netinet/ip6.h>`.

**Important symbols / configuration**
- No local declarations or gates.

**Dependencies**
- Delegates all IPv6 header/protocol definitions to canonical header.

**Integration role**
- Internal include-path compatibility layer in glibc tree.

**Risks**
- No local logic; only dependency-coupling risk to delegated header.

**Study notes**
- Protocol semantics and structs should be studied in `<inet/netinet/ip6.h>`, not here.

