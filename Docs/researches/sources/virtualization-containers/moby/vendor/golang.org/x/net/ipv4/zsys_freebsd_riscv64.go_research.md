# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_riscv64.go

Source group: `group-034276-5a0348cddcef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/batch.go`
- Purpose: Implements batched read/write APIs (`ReadBatch`, `WriteBatch`) for payload and raw IPv4 handlers.
- Important symbols/config: `Message = socket.Message`; Linux fast-path via `RecvMsgs`/`SendMsgs`; non-Linux fallback processes only `ms[0]`.
- Dependencies: `runtime.GOOS`, `net.OpError`, `internal/socket`, `compatFreeBSD32` adjustment.
- Integration role: Shared high-throughput I/O entrypoint for `PacketConn`/`RawConn`; wraps low-level errors with network context.
- Risks/study notes: Caller must ensure `ms` is non-empty on fallback paths; Windows explicitly unsupported; Linux/non-Linux behavior differs semantically (batch vs single).

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control.go`
- Purpose: Defines control-message model and encode/decode logic for per-packet IPv4 ancillary data.
- Important symbols/config: `ControlFlags`, `ControlMessage`, `rawOpt` lock+bitset, `NewControlMessage`, `ctlOpts` dispatch table.
- Dependencies: `internal/socket` control-message parser/builder, `internal/iana.ProtocolIP`, platform-populated `ctlOpts`.
- Integration role: Core abstraction used by `ReadFrom`/`WriteTo` and `SetControlMessage` across packet/raw handlers.
- Risks/study notes: Actual support depends on per-OS `ctlOpts`; partial flags can silently allocate no OOB buffer if option absent.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_bsd.go`
- Purpose: BSD-family marshal/parse helpers for destination address and receive-interface ancillary data.
- Important symbols/config: `marshalDst`, `parseDst`, `marshalInterface`, `parseInterface`, `sockoptReceiveInterface`.
- Dependencies: `syscall.SockaddrDatalink`, `unsafe`, `unix` constants.
- Integration role: Plugged into BSD `ctlOpts` tables for control-message parsing.
- Risks/study notes: Uses raw struct copy via `unsafe`; correctness depends on exact kernel struct layout.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_pktinfo.go`
- Purpose: Marshal/parse `IP_PKTINFO` control data for darwin/linux/solaris builds.
- Important symbols/config: `marshalPacketInfo`, `parsePacketInfo`, `inetPktinfo`, `sizeofInetPktinfo`.
- Dependencies: `unsafe`, `internal/socket`, OS-specific `inetPktinfo` layout from `zsys_*`.
- Integration role: Enables source selection (`cm.Src`/ifindex on send) and destination/interface extraction on receive.
- Risks/study notes: ABI-sensitive; pointer casting requires exact struct definitions per platform.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_stub.go`
- Purpose: Stub for unsupported platforms.
- Important symbols/config: `setControlMessage` always returns `errNotImplemented`.
- Dependencies: `internal/socket`.
- Integration role: Keeps API compilable where ancillary control is unavailable.
- Risks/study notes: Feature probes must handle runtime `errNotImplemented`.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_unix.go`
- Purpose: Unix implementation of enabling/disabling receive control options and TTL ancillary parsing.
- Important symbols/config: `setControlMessage`, `marshalTTL`, `parseTTL`; flag bookkeeping in `rawOpt`.
- Dependencies: `sockOpts` map, `internal/socket`, `unix` constants.
- Integration role: Called by `PacketConn.SetControlMessage` and `RawConn.SetControlMessage`.
- Risks/study notes: Option enablement varies by OS table; partial success semantics depend on available options.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_windows.go`
- Purpose: Windows placeholder for control-message setup.
- Important symbols/config: `setControlMessage` TODO returning `errNotImplemented`.
- Dependencies: `internal/socket`.
- Integration role: Explicitly blocks control-message feature on Windows.
- Risks/study notes: API exists but functionality absent, easy portability trap.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/control_zos.go`
- Purpose: z/OS control-message implementation combining packet-info marshal/parse with control option toggling.
- Important symbols/config: z/OS-specific `marshalPacketInfo` (uses `pi.Addr`), `setControlMessage`.
- Dependencies: `unsafe`, `sockOpts`, z/OS `inetPktinfo` layout.
- Integration role: z/OS equivalent of unix control path.
- Risks/study notes: Different `inetPktinfo` field semantics from Linux/Darwin; cross-platform assumptions can break.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/dgramopt.go`
- Purpose: Implements datagram-level socket option APIs (multicast, SSM, ICMP filter, BPF).
- Important symbols/config: `MulticastTTL/Interface/Loopback`, `Join/LeaveGroup`, source-specific group methods, `SetBPF`.
- Dependencies: `sockOpts` capability map, `netAddrToIP4`, `bpf.RawInstruction`.
- Integration role: User-facing control surface for `PacketConn`/`RawConn` multicast and filtering behavior.
- Risks/study notes: Heavy OS variance; many methods can return `errNotImplemented`; nil/invalid addresses return `errMissingAddress`.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/doc.go`
- Purpose: Package-level documentation and usage patterns.
- Important symbols/config: Explains `Conn`, `PacketConn`, `RawConn`, control-message and multicast workflows.
- Dependencies: RFC references and `net` examples.
- Integration role: Primary guidance for intended API semantics.
- Risks/study notes: Mentions platform caveats and fallback behavior; examples assume correct OS/socket support.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/endpoint.go`
- Purpose: Defines endpoint wrapper types and constructors (`Conn`, `PacketConn`, `RawConn`).
- Important symbols/config: `genericOpt`, `dgramOpt`, `payloadHandler`, `packetHandler`; `NewRawConn` sets `IP_HDRINCL`.
- Dependencies: `internal/socket.NewConn`, `sockOpts[ssoHeaderPrepend]`, `net` concrete conn types.
- Integration role: Entrypoint wiring that composes option logic with transport-specific I/O handlers.
- Risks/study notes: Uses type assertions (`c.(net.Conn)`, `c.(*net.IPConn)`); wrong underlying type panics/errors.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/genericopt.go`
- Purpose: Basic unicast socket options for TOS and TTL.
- Important symbols/config: `TOS/SetTOS`, `TTL/SetTTL`, `sockOpts[ssoTOS|ssoTTL]`.
- Dependencies: `sockOpts` and `socket.Option` methods.
- Integration role: Shared by all endpoint wrappers through `genericOpt`.
- Risks/study notes: Fails with `errNotImplemented` if platform table omits option.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/header.go`
- Purpose: IPv4 header representation plus marshal/parse logic.
- Important symbols/config: `Header`, `HeaderFlags`, `Marshal`, `Parse`, OS-specific endian/length handling.
- Dependencies: `encoding/binary`, `runtime.GOOS`, `freebsdVersion`.
- Integration role: Used by raw packet path (`packetHandler`) for direct IPv4 datagram handling.
- Risks/study notes: Format is “raw socket local format,” not always wire format; FreeBSD version branches are subtle.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/helper.go`
- Purpose: Shared errors and small utility helpers.
- Important symbols/config: `err*` vars, `adjustFreeBSD32`, `boolint`, `netAddrToIP4`, `opAddr`.
- Dependencies: `runtime`, `internal/socket`, `net`.
- Integration role: Centralizes cross-file behavior and compatibility fixups.
- Risks/study notes: `adjustFreeBSD32` is version-specific workaround; easy to regress if FreeBSD logic changes.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/iana.go`
- Purpose: Generated ICMP type constants and display-name map.
- Important symbols/config: `ICMPType*` constants, `icmpTypes` map.
- Dependencies: Consumed by `icmp.go`.
- Integration role: Human-readable ICMP type support and stable numeric IDs.
- Risks/study notes: Generated snapshot (2018 update); may lag newer registry entries.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/icmp.go`
- Purpose: ICMP type wrapper and filter API surface.
- Important symbols/config: `ICMPType`, `Protocol()`, `ICMPFilter` methods forwarding to internal `icmpFilter`.
- Dependencies: `internal/iana.ProtocolICMP`, platform-specific `icmpFilter` implementation.
- Integration role: Public abstraction used with datagram ICMP socket option calls.
- Risks/study notes: Behavior is no-op/stub on non-Linux builds.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/icmp_linux.go`
- Purpose: Linux bitmask implementation of ICMP filtering.
- Important symbols/config: `icmpFilter.Data` bit operations (`accept`, `block`, `setAll`, `willBlock`).
- Dependencies: Linux `icmpFilter` struct from generated `zsys_linux_*`.
- Integration role: Backing logic for `ICMPFilter` API when `ssoICMPFilter` exists.
- Risks/study notes: Masks by `typ & 31`, so only low 32 ICMP types represented by this kernel filter format.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/icmp_stub.go`
- Purpose: Non-Linux stub ICMP filter definitions.
- Important symbols/config: `sizeofICMPFilter=0`, empty `icmpFilter` methods.
- Dependencies: None significant.
- Integration role: Compile-time compatibility where kernel filter unsupported.
- Risks/study notes: API appears available but has no effect unless guarded by `errNotImplemented` from socket option path.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/packet.go`
- Purpose: Raw IPv4 datagram I/O with header parsing/marshalling and control-message support.
- Important symbols/config: `packetHandler`, `ReadFrom`, `WriteTo`, `slicePacket`.
- Dependencies: `Header` marshal/parse, `socket.Message`, `ControlMessage`, `compatFreeBSD32`.
- Integration role: Implements `RawConn` transport semantics for protocols atop raw IP.
- Risks/study notes: Requires caller to supply/understand raw headers; partial buffer/header sizing issues can surface as parse errors.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/payload.go`
- Purpose: Defines `payloadHandler` structure for payload-oriented packet I/O.
- Important symbols/config: embeds `net.PacketConn`, `*socket.Conn`, and `rawOpt`.
- Dependencies: `net`, `internal/socket`.
- Integration role: Core shared state for `PacketConn` read/write/control paths.
- Risks/study notes: Windows BUG note: control message in payload read/write not implemented.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/payload_cmsg.go`
- Purpose: Ancillary-aware payload read/write implementation on supported Unix-like OSes.
- Important symbols/config: `ReadFrom` builds OOB via `NewControlMessage`; `WriteTo` sends OOB from `cm.Marshal()`.
- Dependencies: `socket.Message`, `ControlMessage.Parse`, `net` type switch (`UDPConn` vs `IPConn`).
- Integration role: Main `PacketConn` data path when control messages are supported.
- Risks/study notes: `IPConn` path manually strips IPv4 header; header-length edge cases can shift payload bytes.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/payload_nocmsg.go`
- Purpose: Fallback payload I/O without ancillary control data.
- Important symbols/config: Pass-through `ReadFrom`/`WriteTo`; ignores `cm`.
- Dependencies: `net.PacketConn` standard methods.
- Integration role: Keeps `PacketConn` functional on limited platforms.
- Risks/study notes: No control-message visibility; callers relying on `cm` fields receive nil.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sockopt.go`
- Purpose: Defines internal socket-option IDs and type hints.
- Important symbols/config: `sso*` constants, `ssoType*`, `sockOpt` struct wrapping `socket.Option`.
- Dependencies: `internal/socket`.
- Integration role: Canonical index space mapping high-level methods to per-OS option tables.
- Risks/study notes: Typos/ordering changes would break map lookups package-wide.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sockopt_posix.go`
- Purpose: POSIX helper dispatch for socket option encoding paths.
- Important symbols/config: `get/setMulticastInterface`, `get/setICMPFilter`, `setGroup`, `setSourceGroup`, `setBPF`.
- Dependencies: `sockOpt.typ`, OS-specific helper methods (`setIPMreqn`, `setGroupReq`, etc.).
- Integration role: Normalizes differing kernel APIs behind one call site.
- Risks/study notes: Uses `unsafe` for ICMP filter pointer casting; `sizeofICMPFilter` mismatch yields `errNotImplemented`.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sockopt_stub.go`
- Purpose: Unsupported-platform socket option stubs.
- Important symbols/config: All methods return `errNotImplemented`.
- Dependencies: minimal.
- Integration role: Compile-time fallback when no OS implementation exists.
- Risks/study notes: Must be handled by caller feature detection.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_aix.go`
- Purpose: AIX-specific control/option tables and interface-option constant override.
- Important symbols/config: `ctlOpts`, `sockOpts`, `sockoptReceiveInterface = IP_RECVINTERFACE`.
- Dependencies: `unix`, `iana`, `socket`.
- Integration role: Platform binding layer mapping generic `sso*`/`ctl*` to real kernel options.
- Risks/study notes: Comment notes `IP_RECVIF` broken on AIX, so portability assumptions around interface ancillary differ.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_asmreq.go`
- Purpose: Generic asmreq helpers (mostly non-Linux) for multicast interface/group encoding via `ip_mreq`.
- Important symbols/config: `setIPMreq`, `get/setMulticastIf`, `setIPMreqInterface`, address/interface conversion helpers.
- Dependencies: `net.Interface` address enumeration, `unsafe`, `ipMreq` layout.
- Integration role: Backend used when `sockOpt.typ == ssoTypeIPMreq`.
- Risks/study notes: Picks first IPv4 on interface; multi-address interfaces may yield surprising selection.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_asmreq_stub.go`
- Purpose: Stub for platforms without asmreq helpers.
- Important symbols/config: `setIPMreq/getMulticastIf/setMulticastIf` return `errNotImplemented`.
- Dependencies: minimal.
- Integration role: Fallback compile target.
- Risks/study notes: Multicast operations unavailable through this path.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_asmreqn.go`
- Purpose: `IPMreqn` helpers for Darwin/FreeBSD/Linux.
- Important symbols/config: `getIPMreqn`, `setIPMreqn`, `unix.IPMreqn`.
- Dependencies: `unsafe`, `net.InterfaceByIndex`.
- Integration role: Preferred multicast interface path where kernel supports ifindex-aware request struct.
- Risks/study notes: `Ifindex==0` maps to nil interface; caller must interpret default-route behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_asmreqn_stub.go`
- Purpose: Stub `IPMreqn` helpers for other platforms.
- Important symbols/config: methods return `errNotImplemented`.
- Dependencies: minimal.
- Integration role: Build compatibility.
- Risks/study notes: Option tables should avoid selecting `ssoTypeIPMreqn` on unsupported OS.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_bpf.go`
- Purpose: Linux implementation for attaching classic BPF socket filter.
- Important symbols/config: `setAttachFilter`, builds `unix.SockFprog` from `[]bpf.RawInstruction`.
- Dependencies: `unsafe`, `unix.SO_ATTACH_FILTER`.
- Integration role: Backend for `dgramOpt.SetBPF`.
- Risks/study notes: Assumes non-empty filter slice (`&f[0]`); empty filter would panic if not guarded upstream.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_bpf_stub.go`
- Purpose: Non-Linux BPF attach stub.
- Important symbols/config: `setAttachFilter` returns `errNotImplemented`.
- Dependencies: minimal.
- Integration role: platform fallback.
- Risks/study notes: `SetBPF` API is Linux-only in practice.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_bsd.go`
- Purpose: NetBSD/OpenBSD option/control mappings.
- Important symbols/config: `ctlOpts` for TTL/DST/interface; `sockOpts` for unicast/multicast/group ops.
- Dependencies: `unix` constants, `socket.Option`.
- Integration role: OS binding table consumed by generic option/control code.
- Risks/study notes: No packet-info control path here; destination/interface extraction uses separate ancillary options.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_darwin.go`
- Purpose: Darwin-specific mappings plus struct field setters for packet/group source requests.
- Important symbols/config: includes `ctlPacketInfo`, `ssoStripHeader`, SSM `MCAST_*` options, `inetPktinfo.setIfindex`.
- Dependencies: `unsafe`, `syscall`, `unix`.
- Integration role: Enables full-feature set (packet info + SSM) on Darwin.
- Risks/study notes: Uses pointer arithmetic offsets into generated structs; brittle if layout drifts.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_dragonfly.go`
- Purpose: DragonFly BSD option/control mapping table.
- Important symbols/config: TTL/DST/interface ancillary and basic multicast group options.
- Dependencies: `unix`, `socket`.
- Integration role: Platform wiring for shared APIs.
- Risks/study notes: Lacks packet-info and SSM options compared with Linux/Darwin/FreeBSD.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_freebsd.go`
- Purpose: FreeBSD mapping table with runtime compatibility initialization.
- Important symbols/config: `init()` sets `freebsdVersion`, adjusts `ssoMulticastInterface` type, detects `compatFreeBSD32`.
- Dependencies: `syscall.Sysctl*`, `runtime`, `strings`, `unsafe`.
- Integration role: Critical for FreeBSD-specific marshal/parse and padding workaround behavior.
- Risks/study notes: Multiple version gates affect header parsing and ancillary/message sizing; regression-prone across FreeBSD releases.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_linux.go`
- Purpose: Linux control/option mapping and address-struct setters.
- Important symbols/config: `ctlTTL` (`IP_TTL`) + `ctlPacketInfo`; `ssoICMPFilter`, `ssoAttachFilter`, SSM options.
- Dependencies: `unix`, `syscall`, `unsafe`, generated Linux structs.
- Integration role: Richest feature backend (batch I/O, pktinfo, ICMP filter, BPF).
- Risks/study notes: Linux-specific semantics differ from BSD (e.g., TTL ancillary type/length handling).

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_solaris.go`
- Purpose: Solaris option/control mappings and struct setters.
- Important symbols/config: TTL ancillary length 4; packet info; SSM options; `sockOpts` map declared as values then pointer-like usage elsewhere.
- Dependencies: `unix`, `unsafe`, `syscall`.
- Integration role: Solaris platform backend.
- Risks/study notes: Distinct sockaddr storage sizes and pointer offsets; careful ABI matching required.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_ssmreq.go`
- Purpose: Shared helpers to encode group/ssm requests (`groupReq`, `groupSourceReq`) for supported OSes.
- Important symbols/config: `setGroupReq`, `setGroupSourceReq`, FreeBSD 32-bit compat padding branch.
- Dependencies: `unsafe`, `compatFreeBSD32`, OS-specific `setGroup`/`setSourceGroup` methods.
- Integration role: Backend for join/leave/block/unblock multicast source APIs.
- Risks/study notes: Manual byte shuffling for FreeBSD compat is delicate and architecture-sensitive.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_ssmreq_stub.go`
- Purpose: Stub SSM request helpers for unsupported OSes.
- Important symbols/config: methods return `errNotImplemented`.
- Dependencies: minimal.
- Integration role: fallback compile path.
- Risks/study notes: SSM APIs may exist at type level but fail at runtime.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_stub.go`
- Purpose: Default empty control/option registries for unsupported builds.
- Important symbols/config: `ctlOpts` zeroed, `sockOpts` empty map.
- Dependencies: none.
- Integration role: Ensures package compiles while all feature checks fail gracefully.
- Risks/study notes: Any code assuming non-empty `sockOpts` will misbehave.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_windows.go`
- Purpose: Windows option table and Windows-specific mreq struct definitions.
- Important symbols/config: `sockOpts` includes basic unicast/multicast/join/leave only; `ctlOpts` empty.
- Dependencies: `x/sys/windows`, `internal/socket`.
- Integration role: Enables limited IPv4 socket options on Windows while disabling control-message features.
- Risks/study notes: No ancillary control pipeline; SSM/control message gaps are explicit.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/sys_zos.go`
- Purpose: z/OS option/control mapping and sockaddr setters.
- Important symbols/config: only `ctlPacketInfo`; multicast+SSM `sockOpts`; custom `sockaddrInet4` usage.
- Dependencies: `unix`, `syscall`, `unsafe`.
- Integration role: z/OS backend matching local ABI and option names.
- Risks/study notes: No TOS/TTL sticky options in table; feature coverage differs substantially from Linux.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_aix_ppc64.go`
- Purpose: Generated AIX ABI definitions for `ipMreq` and size constants.
- Important symbols/config: `sizeofIPMreq`, `ipMreq`.
- Dependencies: Used by `sys_aix`/asmreq helper logic.
- Integration role: Compile-time struct layout contract with kernel ABI.
- Risks/study notes: Generated artifact; manual edits should be avoided.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_darwin.go`
- Purpose: Generated Darwin ABI structs/constants for sockaddr, pktinfo, group requests.
- Important symbols/config: `sizeof*` constants, `inetPktinfo`, `groupReq`, `groupSourceReq`.
- Dependencies: Consumed by `sys_darwin`, `control_pktinfo`, SSM helpers.
- Integration role: Foundation for unsafe casts and offset math on Darwin.
- Risks/study notes: ABI drift would break marshal/parse and group operations.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_dragonfly.go`
- Purpose: Generated DragonFly `ipMreq` layout.
- Important symbols/config: `sizeofIPMreq`, `ipMreq`.
- Dependencies: `sys_dragonfly` multicast helpers.
- Integration role: Kernel struct contract for membership operations.
- Risks/study notes: Minimal file but critical for binary correctness.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_386.go`
- Purpose: Generated FreeBSD/386 ABI structs and sizes.
- Important symbols/config: `groupReq`/`groupSourceReq` sizes (`0x84/0x104`) and sockaddr layouts.
- Dependencies: FreeBSD sys+SSM/helper code.
- Integration role: Drives compat behavior and padding expectations.
- Risks/study notes: 32-bit size differences motivate `compatFreeBSD32` logic elsewhere.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_amd64.go`
- Purpose: Generated FreeBSD/amd64 ABI definitions.
- Important symbols/config: padded `groupReq`/`groupSourceReq` (`0x88/0x108`), `Pad_cgo_0`.
- Dependencies: `sys_freebsd`, SSM helpers.
- Integration role: Reference layout for native amd64 path.
- Risks/study notes: Cross-arch differences with 386 are a known fragility point.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_arm.go`
- Purpose: Generated FreeBSD/arm ABI definitions.
- Important symbols/config: same key group sizes as amd64 with padding field.
- Dependencies: FreeBSD option helpers.
- Integration role: Arch-specific unsafe casting contract.
- Risks/study notes: Must remain synced with kernel/userland headers.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_arm64.go`
- Purpose: Generated FreeBSD/arm64 ABI definitions.
- Important symbols/config: group sizes and sockaddr structs with uint8 padding fields.
- Dependencies: FreeBSD sys helpers.
- Integration role: Arm64 layout binding.
- Risks/study notes: Field signedness differences (`uint8` vs `int8`) matter for exact copying semantics.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_freebsd_riscv64.go`
- Purpose: Generated FreeBSD/riscv64 ABI definitions.
- Important symbols/config: mirrors arm64 sizes/structs for multicast and sockaddr storage.
- Dependencies: FreeBSD-specific runtime code.
- Integration role: RISC-V layout support.
- Risks/study notes: Low-usage arch; regressions may go unnoticed without explicit tests.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_386.go`
- Purpose: Generated Linux/386 ABI structs/constants for IPv4 options, pktinfo, SSM, ICMP filter.
- Important symbols/config: `inetPktinfo`, `groupReq` sizes (`0x84/0x104`), `icmpFilter`.
- Dependencies: Linux sys/control/BPF/ICMP code paths.
- Integration role: Core binary layout definitions for 32-bit Linux.
- Risks/study notes: 32-bit struct sizes differ from 64-bit and affect unsafe conversions.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_amd64.go`
- Purpose: Generated Linux/amd64 ABI definitions.
- Important symbols/config: padded `groupReq` (`0x88`) and `groupSourceReq` (`0x108`), `inetPktinfo`, `icmpFilter`.
- Dependencies: Linux implementation files.
- Integration role: Primary layout on common Linux targets.
- Risks/study notes: Padding bytes must match kernel expectations exactly.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_arm.go`
- Purpose: Generated Linux/arm ABI definitions.
- Important symbols/config: 32-bit `groupReq` sizes (`0x84/0x104`).
- Dependencies: Linux helpers.
- Integration role: Arm 32-bit struct contract.
- Risks/study notes: Same functional code as amd64 but different packing.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_arm64.go`
- Purpose: Generated Linux/arm64 ABI definitions.
- Important symbols/config: 64-bit group sizes with padding fields.
- Dependencies: Linux control/group code.
- Integration role: Arm64 kernel ABI mapping.
- Risks/study notes: Cross-compilation correctness depends on selecting this exact file.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_loong64.go`
- Purpose: Generated Linux/loong64 ABI definitions.
- Important symbols/config: loong64 build tag; standard 64-bit Linux sizes.
- Dependencies: Linux backend code.
- Integration role: Enables loong64 support for same high-level APIs.
- Risks/study notes: Emerging architecture; less ecosystem validation.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_mips.go`
- Purpose: Generated Linux/mips (32-bit) ABI definitions.
- Important symbols/config: 32-bit group struct sizes and packet info structs.
- Dependencies: Linux backend.
- Integration role: MIPS 32-bit compatibility.
- Risks/study notes: Endianness/packing issues are easy to miss on MIPS targets.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_mips64.go`
- Purpose: Generated Linux/mips64 ABI definitions.
- Important symbols/config: 64-bit group sizes with pad field.
- Dependencies: Linux backend.
- Integration role: MIPS64 support.
- Risks/study notes: Should be validated alongside mips64le for endian-sensitive code.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_mips64le.go`
- Purpose: Generated Linux/mips64le ABI definitions.
- Important symbols/config: same logical structs as mips64 with little-endian target.
- Dependencies: Linux backend.
- Integration role: Little-endian MIPS64 layout contract.
- Risks/study notes: Shared code assumes struct compatibility across endian variants.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_mipsle.go`
- Purpose: Generated Linux/mipsle (32-bit) ABI definitions.
- Important symbols/config: 32-bit group sizes, packet info, icmp filter.
- Dependencies: Linux backend.
- Integration role: MIPS LE 32-bit support.
- Risks/study notes: Same risk pattern as other 32-bit ports: packing mismatches.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_ppc.go`
- Purpose: Generated Linux/ppc ABI definitions.
- Important symbols/config: `kernelSockaddrStorage` uses `[126]uint8` here, rest analogous to 32-bit Linux.
- Dependencies: Linux backend.
- Integration role: PowerPC 32-bit layout.
- Risks/study notes: Minor type-shape differences (`uint8` vs `int8`) can matter with unsafe reinterpretation.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_ppc64.go`
- Purpose: Generated Linux/ppc64 ABI definitions.
- Important symbols/config: 64-bit group sizes with explicit padding.
- Dependencies: Linux backend.
- Integration role: PowerPC64 support.
- Risks/study notes: As with other 64-bit ports, padding alignment is critical.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_ppc64le.go`
- Purpose: Generated Linux/ppc64le ABI definitions.
- Important symbols/config: mirrors ppc64 struct shapes for LE variant.
- Dependencies: Linux backend.
- Integration role: PPC64LE compatibility.
- Risks/study notes: Ensure endian assumptions stay in kernel APIs, not manual byte ops.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_riscv64.go`
- Purpose: Generated Linux/riscv64 ABI definitions.
- Important symbols/config: riscv64 build tag; standard 64-bit Linux sizes/structs.
- Dependencies: Linux backend.
- Integration role: RISC-V64 support path.
- Risks/study notes: Newer architecture; broader testing may be limited.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_linux_s390x.go`
- Purpose: Generated Linux/s390x ABI definitions.
- Important symbols/config: 64-bit group sizes, packet structs, icmp filter.
- Dependencies: Linux backend.
- Integration role: IBM Z Linux support.
- Risks/study notes: Big-endian platform should receive dedicated verification for binary parsing paths.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_netbsd.go`
- Purpose: Generated NetBSD `ipMreq` ABI definition.
- Important symbols/config: `sizeofIPMreq`, `ipMreq`.
- Dependencies: NetBSD multicast helper path.
- Integration role: Membership request encoding.
- Risks/study notes: Minimal but required for correct socket opt payload sizing.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_openbsd.go`
- Purpose: Generated OpenBSD `ipMreq` ABI definition.
- Important symbols/config: `sizeofIPMreq`, `ipMreq`.
- Dependencies: OpenBSD backend paths.
- Integration role: Supports join/leave membership payload structure.
- Risks/study notes: Same minimal ABI-binding caveat as NetBSD.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_solaris.go`
- Purpose: Generated Solaris ABI structs/constants for pktinfo and group requests.
- Important symbols/config: larger `sockaddrStorage` and group request sizes (`0x104/0x204`), `inetPktinfo`.
- Dependencies: `sys_solaris`, control pktinfo code.
- Integration role: Solaris unsafe-cast contract.
- Risks/study notes: Larger sockaddr storage and offset arithmetic increase chance of subtle memory-layout bugs.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/ipv4/zsys_zos_s390x.go`
- Purpose: Hand-edited (not auto-generated) z/OS s390x ABI definitions.
- Important symbols/config: `sockaddrInet4`, `inetPktinfo` (8-byte), `groupReq/groupSourceReq` with `reserved` field.
- Dependencies: `sys_zos`, `control_zos`, SSM helpers.
- Integration role: Critical struct bridge for z/OS-specific socket options.
- Risks/study notes: Manual maintenance is high risk versus generated files; drift against system headers is the main concern.

