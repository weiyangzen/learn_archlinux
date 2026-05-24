# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/netrom/netrom.h

Source group: `group-003134-cb8309814f79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/netrom/netrom.h`

### Purpose
Defines GNU libc-exposed Linux NetRom userspace interface constants and data structures for socket options and ioctls. This is a protocol header for configuring/querying NetRom behavior via AF-related socket APIs and `ioctl`.

### Important symbols / configuration
- `SOL_NETROM = 259`: socket option level used with `setsockopt`/`getsockopt`.
- NetRom option keys:
  - `NETROM_T1`, `NETROM_T2`, `NETROM_N2`, `NETROM_PACLEN`, `NETROM_T4`, `NETROM_IDLE`
  - `NETROM_KILL = 99` (control-style option/value marker).
- Route type selectors:
  - `NETROM_NEIGH = 0`
  - `NETROM_NODE = 1`
- Ioctl commands (`SIOCPROTOPRIVATE` offsets):
  - `SIOCNRGETPARMS`, `SIOCNRSETPARMS`, `SIOCNRDECOBS`, `SIOCNRRTCTL`, `SIOCNRCTLCON`
- Data structures:
  - `struct nr_route_struct`: route entry with callsign, device name, quality/obs metrics, neighbor, digi path list.
  - `struct nr_parms_struct`: tunables (`quality`, `ttl`, `timeout`, `ack_delay`, `busy_delay`, `tries`, `window`, `paclen`).
  - `struct nr_ctl_struct`: compact ioctl control message (`index`, `id`, `cmd`, `arg`).

### Dependencies
- Includes `<netax25/ax25.h>`.
- Uses `ax25_address` and `AX25_MAX_DIGIS` from AX.25 definitions.
- Relies on Linux socket/ioctl macro space (`SIOCPROTOPRIVATE`) being available through broader include chains.

### Integration role
- Acts as ABI contract between user programs and Linux NetRom stack.
- Sits in glibc `sysdeps/unix/sysv/linux`, indicating Linux-specific exposure of kernel UAPI-like definitions.
- Enables ham-radio/packet networking tools to inspect/modify NetRom routing and protocol parameters.

### Risks / sharp edges
- Fixed-size buffers (`device[16]`, `mnemonic[7]`) risk truncation/format mistakes in callers.
- ABI sensitivity: struct layout and integer sizes (`unsigned long arg`) vary with architecture/data model; user/kernel compatibility depends on matching definitions.
- Ioctl interface is low-level and easy to misuse (command/value coupling not type-safe).
- Numeric constants must match kernel expectations; divergence would cause silent misconfiguration.

### Study notes
- Cross-check with Linux kernel NetRom headers to confirm constant/struct parity for this glibc version.
- Trace where these structs are consumed in userland tools (`ax25-tools`/NetRom utilities) to understand field semantics (`obs_count`, `quality`, `ttl` policy).
- Verify expected include path order for `SIOCPROTOPRIVATE` visibility in compilation units using this header.

