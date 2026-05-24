# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netinet/if_ether.h

Source group: `group-003130-36e9855d9a79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/netinet/if_ether.h`

- **Purpose**
  - glibc user-space networking header for Ethernet/ARP on Linux.
  - Primarily re-exports kernel Ethernet constants/types via `<linux/if_ether.h>`, and adds BSD-style ARP helpers when `__USE_MISC` is enabled.

- **Important symbols / configuration**
  - Include guard: `__NETINET_IF_ETHER_H`.
  - Feature gating: `#ifdef __USE_MISC` controls legacy/BSD additions.
  - `struct ether_arp` with embedded `struct arphdr ea_hdr` and sender/target MAC+IPv4 fields.
  - Field alias macros: `arp_hrd`, `arp_pro`, `arp_hln`, `arp_pln`, `arp_op`.
  - `ETHER_MAP_IP_MULTICAST(ipaddr, enaddr)` macro maps IPv4 multicast to Ethernet multicast (`01:00:5e:xx:xx:xx`, 23-bit mapping).

- **Dependencies**
  - Core: `<features.h>`, `<sys/types.h>`.
  - Linux UAPI: `<linux/if_ether.h>`.
  - MISC block: `<net/ethernet.h>`, `<net/if_arp.h>`.

- **Integration role**
  - Compatibility bridge between Linux kernel header definitions and libc-level networking APIs.
  - Supports applications that expect classic BSD socket/ARP structures and multicast mapping helpers.

- **Risks / caveats**
  - `ETHER_MAP_IP_MULTICAST` assumes pointer layout and uses raw byte indexing; easy to misuse with wrong type/endianness assumptions.
  - `struct ether_arp` protocol address fields are fixed to 4 bytes (IPv4-oriented), not generic ARP payload sizing.
  - `__USE_MISC` gating means symbols may disappear under stricter feature-test settings.

- **Study notes**
  - Compare with RFC 826 semantics for ARP field naming and behavior.
  - Check how build flags (`_DEFAULT_SOURCE`, `_GNU_SOURCE`, etc.) imply `__USE_MISC` in glibc.


### `sources/base-system/glibc/sysdeps/unix/sysv/linux/netinet/if_fddi.h`

- **Purpose**
  - glibc wrapper header for FDDI interface definitions on Linux.
  - Exposes Linux FDDI constants/types and a small user-space frame header struct under MISC mode.

- **Important symbols / configuration**
  - Include guard: `_NETINET_IF_FDDI_H`.
  - Linux dependency include: `<linux/if_fddi.h>`.
  - `#ifdef __USE_MISC` exports `struct fddi_header`:
    - `fddi_fc` (frame control)
    - `fddi_dhost[FDDI_K_ALEN]`, `fddi_shost[FDDI_K_ALEN]`.

- **Dependencies**
  - `<sys/types.h>`, `<stdint.h>`, `<linux/if_fddi.h>`.
  - `FDDI_K_ALEN` comes from Linux header.

- **Integration role**
  - Thin libc exposure layer for legacy/low-level tooling that inspects or constructs FDDI frames.

- **Risks / caveats**
  - Heavy reliance on kernel UAPI header shape; ABI expectations track Linux definitions.
  - Feature-test macro gating (`__USE_MISC`) can hide `struct fddi_header`.
  - FDDI is legacy tech; low ecosystem usage increases bit-rot risk in downstream code.

- **Study notes**
  - Verify whether consuming code should include this header directly versus kernel headers.
  - Check alignment/packing expectations when parsing raw frames.


### `sources/base-system/glibc/sysdeps/unix/sysv/linux/netinet/if_tr.h`

- **Purpose**
  - Token Ring (`IEEE 802.5`) libc header defining frame constants, headers, routing fields, and statistics structures for user space.

- **Important symbols / configuration**
  - Include guard: `_NETINET_IF_TR_H`.
  - Core constants: `TR_ALEN`, `TR_HLEN`, `AC`, `LLC_FRAME`, `EXTENDED_SAP`, `UI_CMD`.
  - Frame structs:
    - `struct trh_hdr` (MAC + routing control/registers).
    - `struct trllc` (LLC/SNAP + ethertype).
  - Stats struct: `struct tr_statistics` with packet/byte/error counters plus Token-Ring-specific error counters.
  - Source-routing flags/masks: `TR_RII`, `TR_RCF_*`, `TR_MAXRIFLEN`.
  - `__USE_MISC` adds alternate naming struct `struct trn_hdr` (similar layout to `trh_hdr`).

- **Dependencies**
  - `<sys/types.h>`, `<stdint.h>`.
  - No direct Linux UAPI include here; definitions are local in this header.

- **Integration role**
  - Provides userspace-visible protocol layout/constants for Token Ring packet handling and stats reporting compatibility.

- **Risks / caveats**
  - Legacy protocol surface with low real-world use; testing coverage in modern stacks may be weak.
  - Struct field widths (`unsigned long` counters) are ABI-sensitive across 32/64-bit architectures.
  - Duplicate/parallel header structs (`trh_hdr` vs `trn_hdr`) can cause confusion in codebases.

- **Study notes**
  - Validate expected wire endianness for `rcf`, `rseg`, and `ethertype` when parsing/serializing.
  - Cross-check Token Ring routing bits (`TR_RCF_*`) against historical IBM/802.5 references if implementing frame logic.

