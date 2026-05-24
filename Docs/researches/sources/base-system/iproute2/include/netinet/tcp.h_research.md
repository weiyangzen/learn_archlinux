# Research: sources/base-system/iproute2/include/netinet/tcp.h

Source group: `group-003323-2fef1f579bcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/include/netinet/tcp.h`

**Purpose**
- Provides user-space TCP constants and structs used by socket APIs (`setsockopt`/`getsockopt`) and packet/header interpretation.
- Mirrors classic BSD/glibc-style `netinet/tcp.h` interfaces for portability in the bundled `iproute2` source tree.

**Important symbols / configuration**
- Socket options: `TCP_NODELAY`, `TCP_MAXSEG`, `TCP_CORK`, keepalive tunables (`TCP_KEEPIDLE`, `TCP_KEEPINTVL`, `TCP_KEEPCNT`), `TCP_INFO`, `TCP_CONGESTION`, etc.
- `struct tcphdr` has two layouts selected by `__FAVOR_BSD`:
  - BSD field names (`th_sport`, `th_seq`, `th_flags`, `TH_*` flags).
  - Linux-style bitfield layout (`source`, `dest`, `seq`, per-flag bitfields).
- Endianness-sensitive bitfields depend on `__BYTE_ORDER` (`__LITTLE_ENDIAN` vs `__BIG_ENDIAN`).
- TCP state enums: connection states (`TCP_ESTABLISHED`…`TCP_CLOSING`) and congestion-avoidance states (`enum tcp_ca_state`).
- TCP option constants: `TCPOPT_*`, `TCPOLEN_*`, timestamp header macro `TCPOPT_TSTAMP_HDR`.
- `struct tcp_info`: kernel-exported per-connection telemetry consumed via `TCP_INFO`.
- Misc constants: `TCP_MSS`, `TCP_MAXWIN`, `TCP_MAX_WINSHIFT`, `SOL_TCP`, `TCPI_OPT_*`.

**Dependencies**
- Includes `<features.h>` and conditionally `<sys/types.h>` (inside `__USE_MISC`).
- Relies on libc feature macros (`__USE_MISC`, `__FAVOR_BSD`) and endian defines from system headers.

**Integration role**
- Acts as a compatibility contract between user-space tools and kernel TCP interfaces.
- Used by networking utilities/libraries to configure TCP behavior and inspect runtime TCP metrics (`tcp_info`).

**Risks / pitfalls**
- Bitfield layout in `struct tcphdr` is compiler/ABI/endian sensitive; unsafe for raw serialization assumptions.
- API drift risk: header exposes an older option set; newer kernel TCP options may be missing.
- `struct tcp_info` is version-sensitive across kernels; consumers must handle field/semantic differences carefully.
- Dual layout under `__FAVOR_BSD` can cause subtle field-name/packing mismatches across build environments.

**Study notes**
- Distinguish control-plane constants (`TCP_*` sockopts) from wire-format definitions (`struct tcphdr`, `TCPOPT_*`).
- For runtime diagnostics, prioritize understanding `tcp_info` fields and their units/interpretation in the consuming code.
- When auditing portability, check compile-time macro environment first (`__USE_MISC`, `__FAVOR_BSD`, endian macros).

