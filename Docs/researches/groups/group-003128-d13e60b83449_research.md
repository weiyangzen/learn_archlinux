## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netax25/ax25.h`

### Purpose
Linux/glibc userspace header for AX.25 amateur packet-radio networking interfaces. It defines socket-level constants, ioctl numbers, and C structs used to configure/query AX.25 behavior via `setsockopt`, `ioctl`, and AX.25-specific socket addresses.

### Important Symbols and Configuration
- Protocol/socket layer:
  - `SOL_AX25` (`257`): `setsockopt` level for AX.25 options.
- Socket options/flags:
  - `AX25_WINDOW`, `AX25_T1`, `AX25_T2`, `AX25_T3`, `AX25_N2`, `AX25_BACKOFF`, `AX25_EXTSEQ`, `AX25_PIDINCL`, `AX25_IDLE`, `AX25_PACLEN`, `AX25_IPMAXQUEUE`, `AX25_IAMDIGI`, `AX25_KILL`.
- AX.25 ioctls (derived from `SIOCPROTOPRIVATE`):
  - e.g., `SIOCAX25GETUID`, `SIOCAX25SETPARMS`, `SIOCAX25GETINFO`, `SIOCAX25ADDFWD`, etc.
- Digipeating:
  - `AX25_DIGI_INBAND`, `AX25_DIGI_XBAND`.
  - `AX25_MAX_DIGIS` = `8` (fixed max digipeater hops in arrays).
- Parameter indices for `ax25_parms_struct.values[]`:
  - `AX25_VALUES_*` constants (mode, timers, window, queueing, etc.), max size `AX25_MAX_VALUES` = `20`.
- Addressing/data structs:
  - `ax25_address` (`char[7]`: callsign+SSID encoded format).
  - `sockaddr_ax25`, `full_sockaddr_ax25`.
  - Route/control/info/fwd/params structs (`ax25_routes_struct`, `ax25_ctl_struct`, `ax25_info_struct`, `ax25_fwd_struct`, `ax25_route_opt_struct`, `ax25_bpqaddr_struct`, `ax25_parms_struct`).
- Compatibility alias:
  - `#define sax25_uid sax25_ndigis` (field aliasing, context-dependent meaning).

### Dependencies
- Includes:
  - `<features.h>` for glibc feature/test macro plumbing.
  - `<bits/sockaddr.h>` for `sa_family_t`.
- Implicit dependency on Linux kernel AX.25 ABI values (numeric constants and struct layouts must stay aligned).

### Integration Role
- Acts as ABI contract between userspace applications/tools and kernel AX.25 subsystem.
- Used by networking code that:
  - binds/connects AX.25 sockets (`sockaddr_ax25` variants),
  - configures link behavior (`setsockopt` with `SOL_AX25` + `AX25_*`),
  - manages routing/forwarding/control and retrieves link state via `ioctl` + struct payloads.

### Risks and Gotchas
- ABI fragility: changing numeric constants or struct layout breaks userspace/kernel interoperability.
- Fixed-size arrays (`AX25_MAX_DIGIS`, `AX25_MAX_VALUES`) require strict bounds handling by callers.
- `ax25_address` uses protocol-specific shifted ASCII/SSID encoding; treating it as plain C string is unsafe.
- `sax25_uid` macro alias can obscure intent and cause misuse if code assumes unique semantic fields.
- `struct` field widths (`int`, `unsigned long`) may have cross-arch implications if code serializes data outside ioctl ABI expectations.

### Study Notes
- Cross-check this header against corresponding Linux UAPI AX.25 header when auditing compatibility.
- Trace usage in glibc tests or AX.25 userspace tools (`ax25-tools`) to understand practical ioctl flows.
- Pay attention to timer/window/backoff parameter semantics (`AX25_VALUES_*`) since index-based `values[]` is easy to mis-map.

