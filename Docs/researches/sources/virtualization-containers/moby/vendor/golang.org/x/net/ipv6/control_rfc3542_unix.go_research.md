# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv6/control_rfc3542_unix.go

Source group: `group-034277-9aa1f04ea8bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `batch.go`
- **Purpose:** Implements batched datagram I/O wrappers for IPv6 `PacketConn` payload paths.
- **Important symbols/config:** `type Message = socket.Message`; `ReadBatch`, `WriteBatch`; Linux fast path via `RecvMsgs`/`SendMsgs`, non-Linux single-message fallback; Windows explicitly unimplemented (package bug note).
- **Dependencies:** `net`, `runtime`, `golang.org/x/net/internal/socket`.
- **Integration role:** Used by `payloadHandler` to expose higher-throughput packet send/recv where kernel supports mmsg APIs.
- **Risks/study notes:** Non-Linux path assumes `ms[0]` exists (caller must pass non-empty slice). Behavior differs by OS (batch vs single), so throughput expectations and tests must be platform-aware.

### `control.go`
- **Purpose:** Defines IPv6 per-packet control-message model and marshal/parse logic for ancillary data.
- **Important symbols/config:** `ControlFlags`, `ControlMessage`, `rawOpt` lock state, `NewControlMessage`, `ctlOpt` table (`ctlTrafficClass`, `ctlHopLimit`, `ctlPacketInfo`, `ctlNextHop`, `ctlPathMTU`).
- **Dependencies:** `net`, `sync`, `fmt`, `internal/iana`, `internal/socket`; global `ctlOpts` provided by OS-specific files.
- **Integration role:** Core glue between user-facing per-packet metadata and OS-specific cmsg encoding/decoding.
- **Risks/study notes:** Feature availability is dynamic (`ctlOpts[*].name > 0`); silently omits unsupported fields. IPv6-only checks (`To16` and not `To4`) are critical for correctness.

### `control_rfc2292_unix.go`
- **Purpose:** Darwin-only RFC2292 ancillary-data marshalling helpers (legacy compatibility).
- **Important symbols/config:** Build tag `darwin`; `marshal2292HopLimit`, `marshal2292PacketInfo`, `marshal2292NextHop`; uses `IPV6_2292*` constants.
- **Dependencies:** `binary`, `unsafe`, `internal/socket`, `internal/iana`, `x/sys/unix`.
- **Integration role:** Supplies legacy cmsg builders where RFC2292 socket API variants are needed.
- **Risks/study notes:** `unsafe.Pointer` overlays require exact struct sizing from `zsys_*`; any drift breaks wire layout.

### `control_rfc3542_unix.go`
- **Purpose:** RFC3542 cmsg marshal/parse for most Unix-like targets.
- **Important symbols/config:** `marshal/parseTrafficClass`, `HopLimit`, `PacketInfo`, `NextHop`, `PathMTU`; build tag includes major Unix + `zos`.
- **Dependencies:** `binary`, `net`, `unsafe`, `internal/socket`, `internal/iana`, `x/sys/unix`.
- **Integration role:** Main ancillary codec path used by `ControlMessage.Marshal/Parse`.
- **Risks/study notes:** `parseNextHop` intentionally empty; downstream code must not assume parsed next-hop availability. `parsePathMTU` mutates `Dst`, `IfIndex`, `MTU`.

### `control_stub.go`
- **Purpose:** Fallback `setControlMessage` for unsupported OSes.
- **Important symbols/config:** Build tag excludes supported Unix/Windows/zos; returns `errNotImplemented`.
- **Dependencies:** `internal/socket`.
- **Integration role:** Keeps API compiling cross-platform with explicit runtime failure.
- **Risks/study notes:** Callers must handle `errNotImplemented` cleanly.

### `control_unix.go`
- **Purpose:** Enables/disables receiving specific IPv6 ancillary fields via socket options on Unix-like systems.
- **Important symbols/config:** `setControlMessage`; toggles `ssoReceive*` options and mirrors state into `rawOpt.cflags`.
- **Dependencies:** `internal/socket`, global `sockOpts`.
- **Integration role:** Runtime switch controlling what `ReadFrom` allocates/parses for OOB data.
- **Risks/study notes:** Partial success can occur if a later option set fails; state is lock-protected but caller sees first error only.

### `control_windows.go`
- **Purpose:** Windows placeholder for ancillary control-message configuration.
- **Important symbols/config:** `setControlMessage` TODO; returns `errNotImplemented`.
- **Dependencies:** `internal/socket`.
- **Integration role:** Explicit platform gap.
- **Risks/study notes:** Any feature depending on control messages on Windows is unavailable.

### `dgramopt.go`
- **Purpose:** Exposes datagram-level IPv6 socket options: multicast, group membership, SSM, checksum, ICMP filter, BPF attach.
- **Important symbols/config:** Methods on `dgramOpt` (`JoinGroup`, `JoinSourceSpecificGroup`, `ExcludeSourceSpecificGroup`, `Checksum`, `SetBPF`, etc.); uses `sockOpts` keys like `ssoJoinGroup`, `ssoAttachFilter`.
- **Dependencies:** `net`, `x/net/bpf`, helper `netAddrToIP16`.
- **Integration role:** High-level API layer for `PacketConn` policy and group management.
- **Risks/study notes:** Many methods return `errNotImplemented` per OS capability map. Address validation is strict IPv6-only.

### `doc.go`
- **Purpose:** Package documentation and usage patterns for unicast/multicast/SSM control.
- **Important symbols/config:** Describes APIs (`NewConn`, `NewPacketConn`, `SetControlMessage`, group join/leave, SSM modes); notes Darwin minimum version and platform bugs.
- **Dependencies:** RFC references (8200/3493/3542/3678/2710/3810/4607) in comments.
- **Integration role:** Contract-level guidance for intended behavior and portability caveats.
- **Risks/study notes:** Examples imply platform-dependent behavior; bug notes warn about unsupported targets (JS/NaCl/Plan9, Windows gaps).

### `endpoint.go`
- **Purpose:** Defines endpoint wrappers `Conn` and `PacketConn` over `socket.Conn` + `net` conns.
- **Important symbols/config:** `genericOpt`, `dgramOpt`, `payloadHandler`; constructors `NewConn`, `NewPacketConn`; deadline/close passthroughs; `PathMTU`.
- **Dependencies:** `net`, `time`, `internal/socket`.
- **Integration role:** Entry point constructing composed capability objects used by callers.
- **Risks/study notes:** `NewPacketConn` casts `net.PacketConn` to `net.Conn` (`c.(net.Conn)`), so nonstandard implementations can panic.

### `genericopt.go`
- **Purpose:** Getter/setter APIs for sticky unicast header fields.
- **Important symbols/config:** `TrafficClass`, `SetTrafficClass`, `HopLimit`, `SetHopLimit`.
- **Dependencies:** `sockOpts` map entries `ssoTrafficClass`, `ssoHopLimit`.
- **Integration role:** Shared option surface for both `Conn` and `PacketConn` through embedding.
- **Risks/study notes:** Pure runtime capability checks; unsupported OS/options return `errNotImplemented`.

### `header.go`
- **Purpose:** IPv6 base header struct and parser.
- **Important symbols/config:** `Version=6`, `HeaderLen=40`, `Header`, `ParseHeader`.
- **Dependencies:** `encoding/binary`, `net`, `fmt`.
- **Integration role:** Utility parsing path for raw IPv6 packet header analysis.
- **Risks/study notes:** Parser only handles fixed base header (no extension-header traversal).

### `helper.go`
- **Purpose:** Shared errors and small helpers.
- **Important symbols/config:** `errInvalidConn`, `errMissingAddress`, `errNotImplemented` (includes `GOOS/GOARCH`), `boolint`, `netAddrToIP16`, `opAddr`.
- **Dependencies:** `errors`, `net`, `runtime`.
- **Integration role:** Common validation and normalization used across APIs.
- **Risks/study notes:** `netAddrToIP16` rejects IPv4-mapped/IPv4 addresses by design.

### `iana.go`
- **Purpose:** Generated ICMPv6 type constants and display map.
- **Important symbols/config:** `ICMPType*` constants (IANA snapshot 2018-03-09), `icmpTypes` map.
- **Dependencies:** None beyond package types.
- **Integration role:** Backing data for `ICMPType.String()`.
- **Risks/study notes:** Generated snapshot may lag newer IANA assignments.

### `icmp.go`
- **Purpose:** Public ICMPv6 type/filter API.
- **Important symbols/config:** `ICMPType`, `Protocol()`, `ICMPFilter` methods (`Accept`, `Block`, `SetAll`, `WillBlock`); Windows bug note.
- **Dependencies:** `internal/iana`; platform-specific `icmpv6Filter` impls.
- **Integration role:** High-level filter control, delegating bit semantics to OS-specific backends.
- **Risks/study notes:** Behavior differs across backend representations but API is normalized.

### `icmp_bsd.go`
- **Purpose:** BSD-family ICMP filter bit operations.
- **Important symbols/config:** `icmpv6Filter.Filt` semantics: bit set means accepted.
- **Dependencies:** Build-tagged BSD targets.
- **Integration role:** Backend for `ICMPFilter` on BSD-like systems.
- **Risks/study notes:** Semantics are inverse of Linux backend; abstraction hides this but maintenance must preserve mapping.

### `icmp_linux.go`
- **Purpose:** Linux ICMP filter bit operations.
- **Important symbols/config:** `icmpv6Filter.Data` semantics: bit set means blocked.
- **Dependencies:** Linux struct layout from `zsys_linux_*`.
- **Integration role:** Backend for Linux `ICMPFilter`.
- **Risks/study notes:** Opposite polarity to BSD/Solaris; easy source of cross-platform bugs if bypassing API.

### `icmp_solaris.go`
- **Purpose:** Solaris ICMP filter bit operations.
- **Important symbols/config:** uses `X__icmp6_filt` field; BSD-like polarity (set => accept).
- **Dependencies:** Solaris generated structs.
- **Integration role:** Solaris backend for filter API.
- **Risks/study notes:** Field naming is platform-specific generated artifact; brittle if upstream type defs change.

### `icmp_stub.go`
- **Purpose:** No-op ICMP filter backend for unsupported systems.
- **Important symbols/config:** empty `icmpv6Filter`; methods are no-op/false.
- **Dependencies:** build-tag exclusion set.
- **Integration role:** Compile-time fallback.
- **Risks/study notes:** API calls may appear to succeed but have no effect unless guarded by socket-option availability checks elsewhere.

### `icmp_windows.go`
- **Purpose:** Windows placeholder ICMP filter methods.
- **Important symbols/config:** TODO methods return default behavior.
- **Dependencies:** Windows `icmpv6Filter` stub type in `sys_windows.go`.
- **Integration role:** Explicitly marks unimplemented feature area.
- **Risks/study notes:** Callers should expect nonfunctional filtering on Windows.

### `icmp_zos.go`
- **Purpose:** z/OS ICMP filter bit operations.
- **Important symbols/config:** `icmpv6Filter.Filt`; BSD-like polarity.
- **Dependencies:** z/OS generated types.
- **Integration role:** z/OS backend for `ICMPFilter`.
- **Risks/study notes:** Minor style artifact (blank lines) only; logic straightforward bitmask ops.

### `payload.go`
- **Purpose:** Defines `payloadHandler` composition and validity check.
- **Important symbols/config:** embeds `net.PacketConn`, `*socket.Conn`, `rawOpt`; Windows control-message bug note.
- **Dependencies:** `net`, `internal/socket`.
- **Integration role:** Core transport object used by payload read/write APIs and batch methods.
- **Risks/study notes:** Requires both high-level and raw socket handles to be non-nil.

### `payload_cmsg.go`
- **Purpose:** Unix-like implementation of `ReadFrom`/`WriteTo` with IPv6 control-message support.
- **Important symbols/config:** allocates OOB via `NewControlMessage(rawOpt.cflags)`; parses into `ControlMessage`; wraps errors in `net.OpError`.
- **Dependencies:** `net`, `internal/socket`.
- **Integration role:** Primary per-packet metadata path for UDP/IP packet conns.
- **Risks/study notes:** Type-switch only allows `*net.UDPConn` or `*net.IPConn`; other `PacketConn` impls fail with `errInvalidConnType`.

### `payload_nocmsg.go`
- **Purpose:** Fallback payload read/write without ancillary data.
- **Important symbols/config:** build tags for unsupported cmsg systems; ignores `cm` on write; returns nil `cm` on read.
- **Dependencies:** `net`.
- **Integration role:** Functional baseline where cmsg is unavailable.
- **Risks/study notes:** Feature regression vs cmsg path is intentional; callers must tolerate missing control data.

### `sockopt.go`
- **Purpose:** Enumerates internal socket option IDs and option value-type hints.
- **Important symbols/config:** `sso*` constants for sticky options; `ssoType*`; `sockOpt` struct wrapping `socket.Option`.
- **Dependencies:** `internal/socket`.
- **Integration role:** Canonical keyspace connecting high-level methods to OS-specific option tables.
- **Risks/study notes:** Comment typo (“incbound”) is harmless; option ID ordering is ABI-internal but must stay consistent across files.

### `sockopt_posix.go`
- **Purpose:** Shared helpers for POSIX-like socket-option marshalling and interpretation.
- **Important symbols/config:** `get/setMulticastInterface`, `get/setICMPFilter`, `getMTUInfo`, `setGroup`, `setSourceGroup`, `setBPF`.
- **Dependencies:** `net`, `runtime`, `unsafe`, `bpf`, `internal/socket`.
- **Integration role:** Reduces duplicated OS code by centralizing common gets/sets.
- **Risks/study notes:** `unsafe` casts to fixed-size structs depend on correct `so.Len`; AIX MTU address quirk explicitly handled.

### `sockopt_stub.go`
- **Purpose:** Unsupported-OS stubs for socket-option helpers.
- **Important symbols/config:** all methods return `errNotImplemented`.
- **Dependencies:** `net`, `bpf`, `internal/socket`.
- **Integration role:** Cross-platform compile safety.
- **Risks/study notes:** Explicitly nonfunctional path.

### `sys_aix.go`
- **Purpose:** AIX-specific option/control tables and sockaddr/group struct setters.
- **Important symbols/config:** `ctlOpts`, `sockOpts` maps; `setSockaddr`, `setIfindex`, group pointer arithmetic setters.
- **Dependencies:** `net`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Binds generic APIs to AIX constants and memory layouts.
- **Risks/study notes:** Unsafe offset math in `setGroup`/`setSourceGroup` is architecture-sensitive and tied to generated sizes.

### `sys_asmreq.go`
- **Purpose:** Common IP multicast request (`ipv6Mreq`) setter for many OSes.
- **Important symbols/config:** `setIPMreq`; copies group and optional interface index.
- **Dependencies:** `net`, `unsafe`, `internal/socket`.
- **Integration role:** Backend for `ssoTypeIPMreq` join/leave operations.
- **Risks/study notes:** Assumes caller pre-validates IPv6 group address.

### `sys_asmreq_stub.go`
- **Purpose:** Stub `setIPMreq` for unsupported targets.
- **Important symbols/config:** always `errNotImplemented`.
- **Dependencies:** `net`, `internal/socket`.
- **Integration role:** fallback compile path.
- **Risks/study notes:** none beyond unsupported behavior.

### `sys_bpf.go`
- **Purpose:** Linux-only BPF program attach via `SO_ATTACH_FILTER`.
- **Important symbols/config:** `setAttachFilter` builds `unix.SockFprog` from `[]bpf.RawInstruction`.
- **Dependencies:** `unsafe`, `bpf`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Implements `dgramOpt.SetBPF`.
- **Risks/study notes:** `f[0]` dereference requires non-empty filter slice; caller should avoid empty program.

### `sys_bpf_stub.go`
- **Purpose:** Non-Linux BPF attach stub.
- **Important symbols/config:** returns `errNotImplemented`.
- **Dependencies:** `bpf`, `internal/socket`.
- **Integration role:** portability fallback.
- **Risks/study notes:** none.

### `sys_bsd.go`
- **Purpose:** DragonFly/NetBSD/OpenBSD-specific option/control tables and setters.
- **Important symbols/config:** `ctlOpts`, `sockOpts`, sockaddr/ifindex setters.
- **Dependencies:** `net`, `syscall`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Platform binding layer.
- **Risks/study notes:** No SSM `groupReq` helpers here (these targets use simpler group API set in this file).

### `sys_darwin.go`
- **Purpose:** Darwin-specific option/control binding, including SSM multicast APIs.
- **Important symbols/config:** `sockOpts` includes `MCAST_*` join/leave/source/block/unblock; pointer-arithmetic group setters.
- **Dependencies:** `net`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Enables full multicast/SSM option surface on Darwin.
- **Risks/study notes:** RFC2292 compatibility exists elsewhere; mixing RFC2292/3542 can be problematic per package note.

### `sys_freebsd.go`
- **Purpose:** FreeBSD binding with compat handling for 32-bit emulation.
- **Important symbols/config:** `sockOpts` as value map (not pointer map); `init()` sets `compatFreeBSD32` via `kern.supported_archs`; group setters use struct fields directly.
- **Dependencies:** `net`, `runtime`, `strings`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Full option/control + SSM support with ABI compatibility logic.
- **Risks/study notes:** Compat mode affects request byte layout; crucial for mixed 386-on-amd64 environments.

### `sys_linux.go`
- **Purpose:** Linux binding for control/socket options and struct setters.
- **Important symbols/config:** `ctlOpts` lacks `ctlNextHop`; `sockOpts` includes `ssoAttachFilter`; checksum uses `iana.ProtocolReserved`.
- **Dependencies:** `net`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Main production path for containers/servers; enables batch I/O + BPF attach + SSM.
- **Risks/study notes:** Missing next-hop cmsg support on Linux is explicit design in `ctlOpts`; callers should not expect `NextHop` ancillary send on Linux path.

### `sys_solaris.go`
- **Purpose:** Solaris-specific option/control bindings and struct setters.
- **Important symbols/config:** `ctlOpts` includes `ctlNextHop`; `sockOpts` includes full SSM set; pointer arithmetic offset `+260` for source sockaddr in `groupSourceReq`.
- **Dependencies:** `net`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** Solaris platform enablement.
- **Risks/study notes:** Hardcoded offsets depend on generated struct layout.

### `sys_ssmreq.go`
- **Purpose:** Shared setters for `groupReq`/`groupSourceReq` based multicast operations.
- **Important symbols/config:** `compatFreeBSD32` rewrite path pads/realigns buffer for 32-bit compatibility.
- **Dependencies:** `net`, `unsafe`, `internal/socket`.
- **Integration role:** Backend for SSM-capable `sockOpt` types.
- **Risks/study notes:** Byte-copy repacking is subtle; high regression risk if struct sizes/constants change.

### `sys_ssmreq_stub.go`
- **Purpose:** Stub SSM request setters where unsupported.
- **Important symbols/config:** both methods return `errNotImplemented`.
- **Dependencies:** `net`, `internal/socket`.
- **Integration role:** portability fallback.
- **Risks/study notes:** none.

### `sys_stub.go`
- **Purpose:** Empty control/socket option registries for unsupported targets.
- **Important symbols/config:** zeroed `ctlOpts`, empty `sockOpts`.
- **Dependencies:** none.
- **Integration role:** lets package compile while naturally disabling features.
- **Risks/study notes:** Any option lookup fails gracefully via `ok` checks.

### `sys_windows.go`
- **Purpose:** Windows-specific type definitions and limited socket-option map.
- **Important symbols/config:** defines `sockaddrInet6`, `ipv6Mreq`, `ipv6Mtuinfo`, empty `icmpv6Filter`; `ctlOpts` empty; `sockOpts` only basic multicast/hop/group join-leave.
- **Dependencies:** `net`, `syscall`, `internal/iana`, `internal/socket`, `x/sys/windows`.
- **Integration role:** Partial IPv6 option support on Windows without ancillary/ICMP filter support.
- **Risks/study notes:** Significant feature gap vs Unix; many higher-level APIs return `errNotImplemented`.

### `sys_zos.go`
- **Purpose:** z/OS-specific binding for control/socket options and setters.
- **Important symbols/config:** `ctlOpts` omits traffic class marshal entry; full multicast/SSM sock options.
- **Dependencies:** `net`, `syscall`, `unsafe`, `internal/iana`, `internal/socket`, `x/sys/unix`.
- **Integration role:** z/OS platform support with custom sockaddr length handling.
- **Risks/study notes:** Mixed presence of features (e.g., traffic class in `sockOpts` but not `ctlOpts`) implies asymmetric sticky vs per-packet support.

---

### `zsys_aix_ppc64.go`
- **Purpose:** Generated AIX/ppc64 ABI constants and struct layouts.
- **Important symbols/config:** `sizeof*` constants; definitions for `sockaddrInet6`, `inet6Pktinfo`, `ipv6Mreq`, `icmpv6Filter`, `groupReq`, `groupSourceReq`.
- **Dependencies:** Used by AIX-specific sys/control code.
- **Integration role:** Source of truth for unsafe casts/length checks.
- **Risks/study notes:** Generated file; manual edits prohibited.

### `zsys_darwin.go`
- **Purpose:** Generated Darwin ABI layouts.
- **Important symbols/config:** includes padded `groupReq`/`groupSourceReq` placeholder structs matching kernel ABI.
- **Dependencies:** Darwin sys/control marshalling.
- **Integration role:** backs pointer arithmetic in Darwin setters.
- **Risks/study notes:** Padding fields are intentional ABI placeholders, not unused junk.

### `zsys_dragonfly.go`
- **Purpose:** Generated DragonFly ABI constants/types.
- **Important symbols/config:** base IPv6 structs and `icmpv6Filter`.
- **Dependencies:** DragonFly runtime code.
- **Integration role:** type sizes for socket option buffers.
- **Risks/study notes:** no groupReq types here (matches feature set used).

### `zsys_freebsd_386.go`
- **Purpose:** Generated FreeBSD 386 ABI layouts.
- **Important symbols/config:** `sizeofGroupReq=0x84`, `sizeofGroupSourceReq=0x104`; explicit `groupReq/groupSourceReq` with `sockaddrStorage`.
- **Dependencies:** FreeBSD/386 code paths and compatibility logic.
- **Integration role:** used in SSM request packing.
- **Risks/study notes:** differs from amd64 layout; directly tied to `compatFreeBSD32`.

### `zsys_freebsd_amd64.go`
- **Purpose:** Generated FreeBSD amd64 ABI layouts.
- **Important symbols/config:** padded group structs (`Pad_cgo_0`) and larger `sizeofGroupReq=0x88`.
- **Dependencies:** FreeBSD amd64 runtime.
- **Integration role:** baseline layout for native amd64 requests.
- **Risks/study notes:** mismatch with 386 emulation necessitates manual repacking in `sys_ssmreq.go`.

### `zsys_freebsd_arm.go`
- **Purpose:** Generated FreeBSD ARM ABI layouts.
- **Important symbols/config:** group structs include alignment padding.
- **Dependencies:** ARM-specific builds.
- **Integration role:** ensures correct unsafe marshaling on ARM.
- **Risks/study notes:** alignment-sensitive; do not infer from amd64 sizes.

### `zsys_freebsd_arm64.go`
- **Purpose:** Generated FreeBSD ARM64 ABI layouts.
- **Important symbols/config:** similar to amd64-size group structs; unsigned padding fields.
- **Dependencies:** ARM64 build path.
- **Integration role:** ABI source for struct overlay.
- **Risks/study notes:** architecture-specific byte types differ (`uint8` vs `int8`) but semantic equivalent for raw bytes.

### `zsys_freebsd_riscv64.go`
- **Purpose:** Generated FreeBSD RISC-V64 ABI layouts.
- **Important symbols/config:** group/source req sizes `0x88/0x108`.
- **Dependencies:** riscv64 FreeBSD builds.
- **Integration role:** ABI correctness for SSM marshalling.
- **Risks/study notes:** same alignment class as other 64-bit FreeBSD variants.

### `zsys_linux_386.go`
- **Purpose:** Generated Linux 386 ABI layouts.
- **Important symbols/config:** kernel sockaddr storage, flowlabel req, group req sizes `0x84/0x104`, `icmpv6Filter.Data`.
- **Dependencies:** Linux runtime code including filters and SSM.
- **Integration role:** base for unsafe struct casts and length constants.
- **Risks/study notes:** 32-bit alignment differs from 64-bit; impacts request packing.

### `zsys_linux_amd64.go`
- **Purpose:** Generated Linux amd64 ABI layouts.
- **Important symbols/config:** `sizeofGroupReq=0x88`, padded group structs, `icmpv6Filter.Data`.
- **Dependencies:** Linux amd64 path.
- **Integration role:** default container/server architecture layout.
- **Risks/study notes:** must match kernel ABI exactly for socket option syscalls.

### `zsys_linux_arm.go`
- **Purpose:** Generated Linux ARM ABI layouts.
- **Important symbols/config:** group req sizes `0x84/0x104`; no pad in group structs.
- **Dependencies:** Linux ARM builds.
- **Integration role:** raw type/size source.
- **Risks/study notes:** architecture variant matters for cross-compilation testing.

### `zsys_linux_arm64.go`
- **Purpose:** Generated Linux ARM64 ABI layouts.
- **Important symbols/config:** padded group structs, `0x88/0x108` sizes.
- **Dependencies:** Linux ARM64 path.
- **Integration role:** supports safe marshalling on ARM64.
- **Risks/study notes:** same family as amd64 alignment-wise.

### `zsys_linux_loong64.go`
- **Purpose:** Generated Linux loong64 ABI layouts.
- **Important symbols/config:** build tag `loong64`; 64-bit aligned group req sizes.
- **Dependencies:** Linux loong64 builds.
- **Integration role:** architecture enablement.
- **Risks/study notes:** niche architecture, so test coverage may be lower.

### `zsys_linux_mips.go`
- **Purpose:** Generated Linux mips ABI layouts.
- **Important symbols/config:** 32-bit style group sizes `0x84/0x104`.
- **Dependencies:** mips builds.
- **Integration role:** ABI basis for syscalls.
- **Risks/study notes:** endianness/arch variance can expose hidden unsafe assumptions.

### `zsys_linux_mips64.go`
- **Purpose:** Generated Linux mips64 ABI layouts.
- **Important symbols/config:** padded group structs, `0x88/0x108`.
- **Dependencies:** mips64 path.
- **Integration role:** 64-bit ABI source.
- **Risks/study notes:** keep paired with matching `x/sys/unix` constants.

### `zsys_linux_mips64le.go`
- **Purpose:** Generated Linux mips64le ABI layouts.
- **Important symbols/config:** same size class as other 64-bit Linux layouts.
- **Dependencies:** mips64le builds.
- **Integration role:** little-endian variant support.
- **Risks/study notes:** binary endianness matters in manual header parsing elsewhere.

### `zsys_linux_mipsle.go`
- **Purpose:** Generated Linux mipsle ABI layouts.
- **Important symbols/config:** 32-bit request sizes.
- **Dependencies:** mipsle builds.
- **Integration role:** ABI for little-endian 32-bit MIPS.
- **Risks/study notes:** lower-common-path architecture; regression risk higher without CI coverage.

### `zsys_linux_ppc.go`
- **Purpose:** Generated Linux ppc ABI layouts.
- **Important symbols/config:** uses `uint8` backing in kernel storage data array.
- **Dependencies:** ppc builds.
- **Integration role:** ABI contract for ppc.
- **Risks/study notes:** signedness differences in padding fields should be treated as raw bytes only.

### `zsys_linux_ppc64.go`
- **Purpose:** Generated Linux ppc64 ABI layouts.
- **Important symbols/config:** 64-bit request sizes + pad field.
- **Dependencies:** ppc64 builds.
- **Integration role:** architecture support.
- **Risks/study notes:** same unsafe layout caveats as other 64-bit variants.

### `zsys_linux_ppc64le.go`
- **Purpose:** Generated Linux ppc64le ABI layouts.
- **Important symbols/config:** 64-bit padded group layouts.
- **Dependencies:** ppc64le path.
- **Integration role:** little-endian ppc64 support.
- **Risks/study notes:** verify parity with ppc64 when troubleshooting cross-endian bugs.

### `zsys_linux_riscv64.go`
- **Purpose:** Generated Linux riscv64 ABI layouts.
- **Important symbols/config:** build tag `riscv64`; 64-bit size class.
- **Dependencies:** riscv64 builds.
- **Integration role:** ABI source for riscv64 socket ops.
- **Risks/study notes:** relatively newer target; potential ecosystem drift.

### `zsys_linux_s390x.go`
- **Purpose:** Generated Linux s390x ABI layouts.
- **Important symbols/config:** 64-bit padded group structs; `icmpv6Filter.Data`.
- **Dependencies:** s390x builds.
- **Integration role:** IBM mainframe Linux support.
- **Risks/study notes:** endian and alignment differences require strict reliance on generated definitions.

### `zsys_netbsd.go`
- **Purpose:** Generated NetBSD ABI layouts.
- **Important symbols/config:** base IPv6 structs + `icmpv6Filter.Filt`; no SSM group structs.
- **Dependencies:** NetBSD runtime.
- **Integration role:** supports NetBSD option operations present in `sys_bsd.go`.
- **Risks/study notes:** feature surface narrower than Linux/FreeBSD SSM set.

### `zsys_openbsd.go`
- **Purpose:** Generated OpenBSD ABI layouts.
- **Important symbols/config:** similar to NetBSD: basic IPv6 and ICMP filter structs.
- **Dependencies:** OpenBSD runtime.
- **Integration role:** ABI data for OpenBSD socket options.
- **Risks/study notes:** limited struct set matches reduced multicast API bindings.

### `zsys_solaris.go`
- **Purpose:** Generated Solaris ABI layouts.
- **Important symbols/config:** larger sockaddr storage, Solaris-specific `sockaddrInet6` with extra `X__sin6_src_id`, `groupReq` placeholder buffers.
- **Dependencies:** Solaris sys/control code.
- **Integration role:** required for pointer-offset-based group setters and path MTU parsing.
- **Risks/study notes:** Solaris layout diverges significantly from BSD/Linux; unsafe offsets must stay synchronized.

### `zsys_zos_s390x.go`
- **Purpose:** Hand-edited z/OS s390x ABI definitions (not auto-generated yet).
- **Important symbols/config:** size constants and structs for sockaddr/group/filter with explicit `reserved` fields in group requests.
- **Dependencies:** z/OS sys code.
- **Integration role:** temporary ABI authority for z/OS support.
- **Risks/study notes:** Manual maintenance risk is higher than generated files; TODO indicates future auto-generation needed.

