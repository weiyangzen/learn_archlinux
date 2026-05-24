# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netipx/ipx.h

Source group: `group-003131-090b2a86724b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netipx/ipx.h`

### Purpose
Linux/glibc userspace header for the IPX protocol ABI: socket addressing, interface/route/config structures, frame/special mode constants, and IPX-specific ioctl request numbers.

### Important symbols and configuration
- `SOL_IPX` (`256`): socket option level for IPX.
- Basic protocol constants:
  - `IPX_TYPE` (`1`)
  - `IPX_NODE_LEN` (`6`)
  - `IPX_MTU` (`576`)
- `struct sockaddr_ipx`:
  - Core address fields: `sipx_family`, `sipx_port`, `sipx_network`, `sipx_node[6]`, `sipx_type`.
  - Compatibility aliases: `#define sipx_special sipx_port`, `#define sipx_action sipx_zero`.
  - Action constants: `IPX_DLTITF`, `IPX_CRTITF`.
- Route/interface/config payload types:
  - `ipx_route_definition`
  - `ipx_interface_definition` with frame types:
    - `IPX_FRAME_NONE/SNAP/8022/ETHERII/8023/TR_8022`
  - interface special modes:
    - `IPX_SPECIAL_NONE`, `IPX_PRIMARY`, `IPX_INTERNAL`
  - `ipx_config_data` with auto-select/create flags.
- Legacy compatibility:
  - `struct ipx_route_def` (older route format) and flags:
    - `IPX_RT_SNAP`, `IPX_RT_8022`, `IPX_RT_BLUEBOOK`, `IPX_RT_ROUTED`
    - `IPX_ROUTE_NO_ROUTER`
- IPX ioctl IDs based on `SIOCPROTOPRIVATE`:
  - `SIOCAIPXITFCRT`, `SIOCAIPXPRISLT`, `SIOCIPXCFGDATA`, `SIOCIPXNCPCONN`.

### Dependencies
- Includes:
  - `<sys/types.h>` for `sa_family_t`/base types.
  - `<stdint.h>` for fixed-width integer fields.
  - `<bits/sockaddr.h>` for socket address ABI support/macros.
- Uses `__BEGIN_DECLS` / `__END_DECLS` for C++ linkage safety.

### Integration role
Defines the user-kernel contract for IPX networking operations in Linux via glibc headers. Code using IPX sockets/ioctls relies on exact field layout, constant values, and ioctl numbers from this file for binary compatibility.

### Risks
- ABI sensitivity: changing struct layout/field widths breaks userspace-kernel interoperability.
- Mixed integer types (`unsigned long` in route/interface structs) can be architecture-width sensitive.
- Legacy and alias fields (`sipx_special`, `struct ipx_route_def`) can cause confusion if new code mixes old/new APIs.
- IPX is legacy; runtime/system support may be absent even when headers exist.

### Study notes
- Treat this as ABI-definition code, not business logic.
- Distinguish clearly:
  - `sockaddr_ipx` (socket address),
  - `ipx_interface_definition` (interface creation/config),
  - `ipx_route_definition` and `ipx_route_def` (new vs old route payloads).
- Track ioctl flows from `SIOCPROTOPRIVATE`-derived constants when mapping call paths.

