# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_solaris_64bit.go

Source group: `group-034274-a3e97f6a8b6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr.go`
- **Purpose:** Common accessors for ancillary-data header fields on Unix-like targets.
- **Key symbols/config:** `(*cmsghdr).len/lvl/typ`; build tag includes `aix,darwin,dragonfly,freebsd,linux,netbsd,openbsd,solaris,zos`.
- **Dependencies/integration:** Relies on OS-specific `cmsghdr` layout from `zsys_*`; used by `ControlMessage.ParseHeader/Parse`.
- **Risks/study notes:** Correctness depends on per-OS `Len` field width in generated structs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_bsd.go`
- **Purpose:** BSD-family setter for control-message header fields.
- **Key symbols/config:** `set(l,lvl,typ)` writes `Len uint32`, `Level int32`, `Type int32`; BSD/aix build tag.
- **Dependencies/integration:** Coupled to BSD `zsys_*` `cmsghdr`.
- **Risks/study notes:** Length truncation if `l` exceeds `uint32` range (theoretical).

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_linux_32bit.go`
- **Purpose:** Linux 32-bit `cmsghdr` setter.
- **Key symbols/config:** `Len uint32`; build tag `(arm|mips|mipsle|386|ppc)&&linux`.
- **Dependencies/integration:** Used by `ControlMessage.Marshal*`.
- **Risks/study notes:** Must match 32-bit Linux ABI exactly.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_linux_64bit.go`
- **Purpose:** Linux 64-bit `cmsghdr` setter.
- **Key symbols/config:** `Len uint64`; wide arch build tag.
- **Dependencies/integration:** Matches 64-bit Linux `zsys_*` `cmsghdr`.
- **Risks/study notes:** Cross-arch portability relies on this split.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_solaris_64bit.go`
- **Purpose:** Solaris amd64 control header setter.
- **Key symbols/config:** Writes `Len` as `uint32` despite 64-bit platform.
- **Dependencies/integration:** Mirrors Solaris ABI in `zsys_solaris_amd64.go`.
- **Risks/study notes:** Non-intuitive width; easy regression if “normalized” accidentally.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_stub.go`
- **Purpose:** Non-supported-OS stub implementations.
- **Key symbols/config:** `control*` return `0`; empty `cmsghdr`; no-op methods.
- **Dependencies/integration:** Enables compile on unsupported targets.
- **Risks/study notes:** Runtime functionality intentionally absent; callers should handle `errNotImplemented` paths.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_unix.go`
- **Purpose:** Control-message size helpers using kernel-compatible alignment rules.
- **Key symbols/config:** `controlHeaderLen`, `controlMessageLen`, `controlMessageSpace` via `unix.CmsgLen/CmsgSpace`.
- **Dependencies/integration:** Depends on `golang.org/x/sys/unix`; used by `ControlMessage` APIs.
- **Risks/study notes:** Correct ancillary parsing/marshalling hinges on these functions.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/cmsghdr_zos_s390x.go`
- **Purpose:** z/OS-specific control header setter.
- **Key symbols/config:** `Len` stored as `int32`.
- **Dependencies/integration:** Matches `zsys_zos_s390x.go` `cmsghdr`.
- **Risks/study notes:** Signed length field is unusual; avoid assumptions of unsigned length.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/complete_dontwait.go`
- **Purpose:** Decide RawConn callback completion when `MSG_DONTWAIT` exists.
- **Key symbols/config:** `ioComplete(flags,operr)` returns `false` on `EAGAIN/EWOULDBLOCK` unless caller set `MSG_DONTWAIT`.
- **Dependencies/integration:** Uses `syscall`; consumed by `recvmsg/sendmsg` and mmsg syscaller callbacks.
- **Risks/study notes:** Prevents busy loops while honoring explicit non-blocking intent.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/complete_nodontwait.go`
- **Purpose:** Completion logic for OSes without `MSG_DONTWAIT` handling in this package split.
- **Key symbols/config:** Retries only on `EAGAIN/EWOULDBLOCK`.
- **Dependencies/integration:** Used on `aix/windows/zos`.
- **Risks/study notes:** Behavior differs subtly from `complete_dontwait.go`; platform-specific test coverage matters.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/empty.s`
- **Purpose:** Darwin assembly placeholder to support `linkname` usage.
- **Key symbols/config:** No executable logic; build tag `darwin`.
- **Dependencies/integration:** Build/link plumbing only.
- **Risks/study notes:** Deleting can break linkage despite appearing unused.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/error_unix.go`
- **Purpose:** Reuse boxed common `syscall.Errno` values to reduce allocations.
- **Key symbols/config:** `errEAGAIN/errEINVAL/errENOENT`, `errnoErr`.
- **Dependencies/integration:** Used by low-level syscall wrappers.
- **Risks/study notes:** Keep mapping synchronized with frequently returned errno values.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/error_windows.go`
- **Purpose:** Windows errno boxing helper.
- **Key symbols/config:** caches `ERROR_IO_PENDING`, `EINVAL`; `errnoErr`.
- **Dependencies/integration:** Used by Windows syscall wrappers.
- **Risks/study notes:** Narrow mapping; unknown errors return raw errno.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/iovec_32bit.go`
- **Purpose:** Populate 32-bit `iovec`.
- **Key symbols/config:** `(*iovec).set([]byte)` sets `Base` and `Len uint32`; guards zero-length.
- **Dependencies/integration:** `unsafe`; used by `msghdr.pack`.
- **Risks/study notes:** Pointer to `b[0]` requires non-empty guard (present).

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/iovec_64bit.go`
- **Purpose:** Populate 64-bit `iovec`.
- **Key symbols/config:** `Len uint64`; broad 64-bit Unix/zos build tag.
- **Dependencies/integration:** Used across send/recv packing.
- **Risks/study notes:** Same lifetime assumptions on backing slices.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/iovec_solaris_64bit.go`
- **Purpose:** Solaris amd64 `iovec` setter.
- **Key symbols/config:** `Base *int8` (ABI difference), `Len uint64`.
- **Dependencies/integration:** Matches Solaris generated struct.
- **Risks/study notes:** Type mismatch with other OSes is intentional ABI detail.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/iovec_stub.go`
- **Purpose:** Unsupported-OS `iovec` stub.
- **Key symbols/config:** Empty `iovec`, no-op setter.
- **Dependencies/integration:** Compile-time portability scaffold.
- **Risks/study notes:** No real I/O support on these targets.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/mmsghdr_stub.go`
- **Purpose:** Stub for platforms without `mmsghdr` support.
- **Key symbols/config:** Empty `mmsghdr`; `pack/unpack` no-op.
- **Dependencies/integration:** `RecvMsgs/SendMsgs` path stays unsupported or inert.
- **Risks/study notes:** Silent no-op pack/unpack is only safe because higher layers gate by platform.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/mmsghdr_unix.go`
- **Purpose:** Core batched message machinery (`recvmmsg/sendmmsg`) plus reusable alloc-reduction helpers.
- **Key symbols/config:** `mmsghdrs.unpack`, `mmsghdrsPacker`, `syscaller`, `mmsgTmpsPool`.
- **Dependencies/integration:** Depends on `Message`, `msghdr.pack`, `iovec`, `recvmmsg/sendmmsg`, `ioComplete`, `sync.Pool`.
- **Risks/study notes:** Critical hot path; watch slice reuse/zeroing correctness and callback reentrancy assumptions.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_bsd.go`
- **Purpose:** BSD-family `msghdr` pack/read helpers.
- **Key symbols/config:** `pack`, `name`, `controllen`, `flags`.
- **Dependencies/integration:** Uses `iovec.set`, `setIov`, raw `unsafe` pointers.
- **Risks/study notes:** Requires caller-managed buffer lifetimes until syscall completes.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_bsdvar.go`
- **Purpose:** BSD-varied `setIov` field typing helper.
- **Key symbols/config:** `Iovlen int32`.
- **Dependencies/integration:** Called by BSD `pack`.
- **Risks/study notes:** Must align with generated `msghdr` per target.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_linux.go`
- **Purpose:** Linux `msghdr` pack plus standard getters.
- **Key symbols/config:** `pack` delegates to `setIov` and `setControl`; `name/controllen/flags`.
- **Dependencies/integration:** Combined with Linux 32/64 helper files.
- **Risks/study notes:** Control pointer handling is split across ABI-specific helpers.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_linux_32bit.go`
- **Purpose:** Linux 32-bit field-width setters.
- **Key symbols/config:** `setIov`/`setControl` use `uint32`.
- **Dependencies/integration:** Used by `msghdr_linux.go`.
- **Risks/study notes:** Truncation risk only at extreme lengths.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_linux_64bit.go`
- **Purpose:** Linux 64-bit field-width setters.
- **Key symbols/config:** `Iovlen`/`Controllen` as `uint64`.
- **Dependencies/integration:** Used by Linux pack path.
- **Risks/study notes:** ABI split must stay in sync with generated zsys files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_openbsd.go`
- **Purpose:** OpenBSD-specific `setIov`.
- **Key symbols/config:** `Iovlen uint32` on OpenBSD.
- **Dependencies/integration:** Overrides BSD-var behavior.
- **Risks/study notes:** OpenBSD struct differences justify standalone file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_solaris_64bit.go`
- **Purpose:** Solaris-specific message header handling with legacy control fields.
- **Key symbols/config:** uses `Accrights/Accrightslen`; flags read from `Pad_cgo_2` via `binary.NativeEndian`.
- **Dependencies/integration:** Solaris `zsys` ABI adaptation.
- **Risks/study notes:** Nonstandard flags/control encoding is fragile; high-value target for regression tests.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_stub.go`
- **Purpose:** Unsupported-OS `msghdr` stub.
- **Key symbols/config:** no-op `pack`, zero-value getters.
- **Dependencies/integration:** Compile scaffold.
- **Risks/study notes:** Functional behavior intentionally absent.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/msghdr_zos_s390x.go`
- **Purpose:** z/OS `msghdr` packing/getters.
- **Key symbols/config:** direct field assignment; `Iovlen int32`, `Controllen uint32`.
- **Dependencies/integration:** Used by z/OS syscall wrappers.
- **Risks/study notes:** z/OS struct field ordering differs; avoid cross-OS assumptions.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/norace.go`
- **Purpose:** No-op race hooks in non-`race` builds.
- **Key symbols/config:** `Message.raceRead/raceWrite` empty.
- **Dependencies/integration:** Call sites always invoke hooks; build tag decides behavior.
- **Risks/study notes:** Zero runtime overhead in production builds.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/race.go`
- **Purpose:** Inform race detector about direct syscall buffer access.
- **Key symbols/config:** `runtime.RaceReadRange/RaceWriteRange` over `Buffers` and `OOB`.
- **Dependencies/integration:** activated only with `-race`.
- **Risks/study notes:** Prevents false negatives from kernel-mediated memory access.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/rawconn.go`
- **Purpose:** Wrap `net.Conn` as raw socket connection and expose option get/set internals.
- **Key symbols/config:** `Conn`, interfaces `tcpConn/udpConn/ipConn`, `NewConn`, `Option.get/set`.
- **Dependencies/integration:** Uses `SyscallConn`, `getsockopt/setsockopt` backends.
- **Risks/study notes:** Type assertion gate means unsupported custom conns fail with `"unknown connection type"`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/rawconn_mmsg.go`
- **Purpose:** Linux batched send/recv API implementations.
- **Key symbols/config:** `Conn.recvMsgs/sendMsgs`; race hooks; `defaultMmsgTmpsPool`; addr parse/marshal function selection by network.
- **Dependencies/integration:** Depends heavily on `mmsghdr_unix.go` machinery.
- **Risks/study notes:** Shared pooled temporaries are performance-critical; ensure proper reset to avoid data bleed.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/rawconn_msg.go`
- **Purpose:** Cross-platform single-message send/recv wrappers around raw syscalls.
- **Key symbols/config:** `recvMsg` and `sendMsg` with `RawConn.Read/Write` callbacks and `ioComplete`.
- **Dependencies/integration:** uses platform `recvmsg/sendmsg`.
- **Risks/study notes:** Retries on EAGAIN behavior delegated to `ioComplete` variant.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/rawconn_nommsg.go`
- **Purpose:** Non-Linux `RecvMsgs/SendMsgs` unsupported implementation.
- **Key symbols/config:** returns `errNotImplemented`.
- **Dependencies/integration:** public API behavior gate for mmsg.
- **Risks/study notes:** callers must feature-detect or handle this error.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/rawconn_nomsg.go`
- **Purpose:** Full sendmsg/recvmsg stubs for unsupported OSes.
- **Key symbols/config:** `recvMsg/sendMsg` return `errNotImplemented`.
- **Dependencies/integration:** paired with `sys_stub.go`.
- **Risks/study notes:** expected behavior for unsupported build targets.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/socket.go`
- **Purpose:** Package API surface for socket options, control messages, and message I/O.
- **Key symbols/config:** `Option`, `ControlMessage` methods (`Marshal/Parse`), `Message`, `Conn.{RecvMsg,SendMsg,RecvMsgs,SendMsgs}`, `errNotImplemented`.
- **Dependencies/integration:** Orchestrates all OS-specific backends; central abstraction layer.
- **Risks/study notes:** `unsafe` cmsghdr casting + platform-specific header math are core correctness hotspots.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_bsd.go`
- **Purpose:** Explicitly marks `recvmmsg/sendmmsg` unsupported on listed BSD-like targets.
- **Key symbols/config:** both return `errNotImplemented`.
- **Dependencies/integration:** complements mmsg API behavior outside Linux/NetBSD/AIX.
- **Risks/study notes:** Avoid assuming mmsg support from Unix-ness alone.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_const_unix.go`
- **Purpose:** OS constants and sockaddr sizes sourced from `x/sys/unix`.
- **Key symbols/config:** `sysAF_*`, `sysSOCK_RAW`, `sizeofSockaddrInet4/6`.
- **Dependencies/integration:** used across marshal/parse and socket setup code.
- **Risks/study notes:** Central constant source reduces drift from kernel headers.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux.go`
- **Purpose:** Linux generic `recvmmsg/sendmmsg` syscall invocations for most arches.
- **Key symbols/config:** `syscall.Syscall6` with `sysRECVMMSG/sysSENDMMSG`.
- **Dependencies/integration:** Uses arch constants files and `errnoErr`.
- **Risks/study notes:** Assumes non-empty `hs` slice (`&hs[0]`); upstream callers must enforce.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_386.go`
- **Purpose:** Linux/386 `socketcall`-based mmsg syscalls.
- **Key symbols/config:** `sysRECVMMSG=0x13`, `sysSENDMMSG=0x14`, assembly-linked `socketcall` shims.
- **Dependencies/integration:** used instead of direct syscall numbers on 386 path.
- **Risks/study notes:** Old ABI path; less commonly exercised.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_386.s`
- **Purpose:** Assembly trampolines to `syscall.socketcall/rawsocketcall`.
- **Key symbols/config:** `TEXT ·socketcall`, `TEXT ·rawsocketcall`.
- **Dependencies/integration:** backing symbols for `sys_linux_386.go`.
- **Risks/study notes:** Minimal but architecture-sensitive linkage.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_amd64.go`
- **Purpose:** amd64 syscall numbers for mmsg.
- **Key symbols/config:** `sysRECVMMSG=0x12b`, `sysSENDMMSG=0x133`.
- **Dependencies/integration:** consumed by Linux syscall wrappers.
- **Risks/study notes:** Constant drift with kernel ABI would break functionality.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_arm.go`
- **Purpose:** ARM syscall numbers for mmsg.
- **Key symbols/config:** `0x16d`, `0x176`.
- **Dependencies/integration:** used by `sys_linux.go`.
- **Risks/study notes:** Arch table maintenance file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_arm64.go`
- **Purpose:** ARM64 syscall numbers for mmsg.
- **Key symbols/config:** `0xf3`, `0x10d`.
- **Dependencies/integration:** used by Linux generic wrapper.
- **Risks/study notes:** shared numbers with loong64/riscv64 in this codebase.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_loong64.go`
- **Purpose:** Loong64 syscall-number mapping.
- **Key symbols/config:** `sysRECVMMSG=0xf3`, `sysSENDMMSG=0x10d`; build tag `loong64`.
- **Dependencies/integration:** used by generic Linux syscall path.
- **Risks/study notes:** newer arch; test availability may be limited.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_mips.go`
- **Purpose:** MIPS syscall-number mapping.
- **Key symbols/config:** `0x10ef`, `0x10f7`.
- **Dependencies/integration:** Linux mmsg wrapper constants.
- **Risks/study notes:** endian/ABI variants handled by separate files where needed.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_mips64.go`
- **Purpose:** MIPS64 syscall-number mapping.
- **Key symbols/config:** `0x14ae`, `0x14b6`.
- **Dependencies/integration:** mmsg constants.
- **Risks/study notes:** constants-only maintenance file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_mips64le.go`
- **Purpose:** MIPS64LE syscall-number mapping.
- **Key symbols/config:** same numbers as MIPS64.
- **Dependencies/integration:** constants source.
- **Risks/study notes:** keep parity with mips64 file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_mipsle.go`
- **Purpose:** MIPSLE syscall-number mapping.
- **Key symbols/config:** same numbers as MIPS32.
- **Dependencies/integration:** constants source.
- **Risks/study notes:** constants drift risk.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_ppc.go`
- **Purpose:** PPC syscall-number mapping.
- **Key symbols/config:** `0x157`, `0x15d`.
- **Dependencies/integration:** constants for Linux wrapper.
- **Risks/study notes:** new-ish file date suggests backfilled arch support.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_ppc64.go`
- **Purpose:** PPC64 syscall-number mapping.
- **Key symbols/config:** `0x157`, `0x15d`.
- **Dependencies/integration:** constants for Linux wrapper.
- **Risks/study notes:** keep synchronized with ppc/ppc64le variants.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_ppc64le.go`
- **Purpose:** PPC64LE syscall-number mapping.
- **Key symbols/config:** `0x157`, `0x15d`.
- **Dependencies/integration:** constants source.
- **Risks/study notes:** constants-only.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_riscv64.go`
- **Purpose:** RISC-V syscall-number mapping.
- **Key symbols/config:** `0xf3`, `0x10d`; build tag `riscv64`.
- **Dependencies/integration:** used by generic Linux syscall wrapper.
- **Risks/study notes:** arch support relies on this and matching zsys structs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_s390x.go`
- **Purpose:** s390x `socketcall`-based mmsg syscalls.
- **Key symbols/config:** constants `0x13/0x14`; declared `socketcall/rawsocketcall`.
- **Dependencies/integration:** special-case from generic Linux path.
- **Risks/study notes:** different syscall mechanism vs most 64-bit Linux arches.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_linux_s390x.s`
- **Purpose:** s390x assembly trampolines for socketcall functions.
- **Key symbols/config:** jumps to `syscall.socketcall/rawsocketcall`.
- **Dependencies/integration:** enables `sys_linux_s390x.go`.
- **Risks/study notes:** ABI-sensitive glue.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_netbsd.go`
- **Purpose:** NetBSD mmsg syscall wrappers.
- **Key symbols/config:** syscall numbers `0x1db/0x1dc`; `syscall.Syscall6`.
- **Dependencies/integration:** feeds `mmsghdr_unix` syscaller path.
- **Risks/study notes:** unlike many BSDs, NetBSD has explicit mmsg support here.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_posix.go`
- **Purpose:** Cross-platform sockaddr marshaling/parsing and IPv6 zone cache.
- **Key symbols/config:** `marshalInetAddr`, `marshalSockaddr`, `parseInetAddr`, `ipv6ZoneCache` (`update/name/index`).
- **Dependencies/integration:** used by mmsg pack/unpack and z/OS path; depends on `net`, `runtime`, endianness, interface lookup.
- **Risks/study notes:** subtle OS-specific sockaddr family encoding and 60s cache freshness behavior are key.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_stub.go`
- **Purpose:** Full syscall/address stubs for unsupported targets.
- **Key symbols/config:** fallback constants; all socket operations return `errNotImplemented`.
- **Dependencies/integration:** compile portability when no real backend exists.
- **Risks/study notes:** signature differences vs POSIX helpers are harmless due to mutually exclusive build tags.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_unix.go`
- **Purpose:** Unix backend for getsockopt/setsockopt/sendmsg/recvmsg and addr conversions.
- **Key symbols/config:** `go:linkname` to internal `syscall` sockopt funcs, `unix.RecvmsgBuffers/SendmsgBuffers`, `addrToSockaddr`, `sockaddrToAddr`.
- **Dependencies/integration:** major runtime backend for non-Windows, non-z/OS supported Unix.
- **Risks/study notes:** `linkname` is fragile across Go runtime/internal changes; conversion paths must preserve IPv6 zone IDs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_windows.go`
- **Purpose:** Windows constants and sockopt wrappers; message syscalls unimplemented.
- **Key symbols/config:** `probeProtocolStack`, `getsockopt/setsockopt`, AF constants.
- **Dependencies/integration:** uses `syscall` and `x/sys/windows`.
- **Risks/study notes:** `recvmsg/sendmsg/mmsg` return `errNotImplemented`, limiting feature parity.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_zos_s390x.go`
- **Purpose:** z/OS syscall backend, including custom recvmsg/sendmsg struct packing.
- **Key symbols/config:** syscall trampolines declarations, `probeProtocolStack`, `getsockopt/setsockopt`, `recvmsg/sendmsg` using `msghdr/iovec`.
- **Dependencies/integration:** uses `syscall_syscall/_syscall6` assembly wrappers, `marshalInetAddr/parseInetAddr`.
- **Risks/study notes:** platform-specific syscalls (`SYS___RECVMSG_A/SENDMSG_A`) and manual header packing are high-risk areas.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/sys_zos_s390x.s`
- **Purpose:** Assembly jump stubs to z/OS syscall entry points.
- **Key symbols/config:** `syscall_syscall`, `syscall_syscall6`.
- **Dependencies/integration:** required by z/OS Go wrappers.
- **Risks/study notes:** minimal but critical linkage.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_aix_ppc64.go`
- **Purpose:** Generated AIX ABI struct definitions (`iovec/msghdr/mmsghdr/cmsghdr`) and sizes.
- **Key symbols/config:** `sizeofIovec=0x10`, `sizeofMsghdr=0x30`.
- **Dependencies/integration:** consumed by packing/setter/accessor files.
- **Risks/study notes:** generated file; edit via `godefs` source, not manually.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_darwin_amd64.go`
- **Purpose:** Generated Darwin/amd64 socket ABI structs.
- **Key symbols/config:** padded `msghdr` layout, `cmsghdr.Len uint32`.
- **Dependencies/integration:** backing types for Darwin build.
- **Risks/study notes:** padding fields are essential ABI alignment.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_darwin_arm64.go`
- **Purpose:** Generated Darwin/arm64 ABI structs.
- **Key symbols/config:** same effective sizes as amd64 Darwin in this package.
- **Dependencies/integration:** used by darwin arm64 builds.
- **Risks/study notes:** no manual edits; verify with `godefs` on ABI updates.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_dragonfly_amd64.go`
- **Purpose:** Generated DragonFly BSD ABI structs.
- **Key symbols/config:** padded `msghdr`, `Len uint64` in `iovec`.
- **Dependencies/integration:** platform-specific type backend.
- **Risks/study notes:** generated layout must stay authoritative.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_freebsd_386.go`
- **Purpose:** Generated FreeBSD/386 ABI structs.
- **Key symbols/config:** 32-bit `iovec.Len`, compact `msghdr`, `sizeofMsghdr=0x1c`.
- **Dependencies/integration:** drives 32-bit FreeBSD packing behavior.
- **Risks/study notes:** 32-bit width differences justify separate helpers.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_freebsd_amd64.go`
- **Purpose:** Generated FreeBSD/amd64 ABI structs.
- **Key symbols/config:** padded `msghdr`, `iovec.Len uint64`.
- **Dependencies/integration:** used with BSD packers.
- **Risks/study notes:** maintain with generated source only.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_freebsd_arm.go`
- **Purpose:** Generated FreeBSD/arm ABI structs.
- **Key symbols/config:** 32-bit lengths and compact header.
- **Dependencies/integration:** supports FreeBSD ARM builds.
- **Risks/study notes:** alignment differs from 64-bit siblings.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_freebsd_arm64.go`
- **Purpose:** Generated FreeBSD/arm64 ABI structs.
- **Key symbols/config:** 64-bit iovec plus padded header.
- **Dependencies/integration:** arm64 FreeBSD backend.
- **Risks/study notes:** generated ABI truth source.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_freebsd_riscv64.go`
- **Purpose:** Generated FreeBSD/riscv64 ABI structs.
- **Key symbols/config:** `Iovlen int32` with padded 64-bit layout.
- **Dependencies/integration:** riscv64 FreeBSD platform support.
- **Risks/study notes:** less-common arch; watch drift.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_386.go`
- **Purpose:** Generated Linux/386 ABI structs including `mmsghdr`.
- **Key symbols/config:** 32-bit `msghdr` fields and `cmsghdr.Len uint32`.
- **Dependencies/integration:** used by Linux 386 syscalls and packers.
- **Risks/study notes:** tight coupling with `sys_linux_386*` path.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_amd64.go`
- **Purpose:** Generated Linux/amd64 ABI structs.
- **Key symbols/config:** `msghdr` with 64-bit `Iovlen/Controllen`, `cmsghdr.Len uint64`.
- **Dependencies/integration:** canonical 64-bit Linux type layout.
- **Risks/study notes:** padding fields must be preserved.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_arm.go`
- **Purpose:** Generated Linux/arm ABI structs.
- **Key symbols/config:** 32-bit `iovec/msghdr` lengths.
- **Dependencies/integration:** used by linux arm helpers.
- **Risks/study notes:** 32-bit-specific cast/set files depend on this.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_arm64.go`
- **Purpose:** Generated Linux/arm64 ABI structs.
- **Key symbols/config:** 64-bit lengths and padded header.
- **Dependencies/integration:** arm64 Linux backend.
- **Risks/study notes:** generated file; no hand edits.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_loong64.go`
- **Purpose:** Generated Linux/loong64 ABI structs.
- **Key symbols/config:** build-tagged file; 64-bit struct widths.
- **Dependencies/integration:** loong64 Linux support.
- **Risks/study notes:** relatively new architecture support path.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_mips.go`
- **Purpose:** Generated Linux/mips ABI structs.
- **Key symbols/config:** 32-bit layout.
- **Dependencies/integration:** mips-specific pack/set and syscall constants.
- **Risks/study notes:** endian/arch variants split across sibling files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_mips64.go`
- **Purpose:** Generated Linux/mips64 ABI structs.
- **Key symbols/config:** 64-bit layout with padding.
- **Dependencies/integration:** mips64 path.
- **Risks/study notes:** constants/type alignment must match kernel ABI.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_mips64le.go`
- **Purpose:** Generated Linux/mips64le ABI structs.
- **Key symbols/config:** same widths as mips64.
- **Dependencies/integration:** little-endian variant backend.
- **Risks/study notes:** generated parity with mips64 expected.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_mipsle.go`
- **Purpose:** Generated Linux/mipsle ABI structs.
- **Key symbols/config:** 32-bit header/iovec.
- **Dependencies/integration:** mipsle support path.
- **Risks/study notes:** relies on mipsle syscall constants file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_ppc.go`
- **Purpose:** Generated Linux/ppc ABI structs.
- **Key symbols/config:** 32-bit `msghdr` widths.
- **Dependencies/integration:** ppc Linux backend.
- **Risks/study notes:** older arch path, likely lower test frequency.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_ppc64.go`
- **Purpose:** Generated Linux/ppc64 ABI structs.
- **Key symbols/config:** 64-bit with padding.
- **Dependencies/integration:** ppc64 backend.
- **Risks/study notes:** keep in sync with ppc64le where applicable.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_ppc64le.go`
- **Purpose:** Generated Linux/ppc64le ABI structs.
- **Key symbols/config:** 64-bit layout matching ppc64 shape.
- **Dependencies/integration:** ppc64le backend.
- **Risks/study notes:** generated-only maintenance.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_riscv64.go`
- **Purpose:** Generated Linux/riscv64 ABI structs.
- **Key symbols/config:** build-tagged `riscv64`; 64-bit fields.
- **Dependencies/integration:** riscv64 Linux backend.
- **Risks/study notes:** ensure consistency with riscv64 syscall constants.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_linux_s390x.go`
- **Purpose:** Generated Linux/s390x ABI structs.
- **Key symbols/config:** 64-bit layout with padding; includes `mmsghdr`.
- **Dependencies/integration:** paired with socketcall-based s390x syscall path.
- **Risks/study notes:** special syscall path plus this layout is a coupling point.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_netbsd_386.go`
- **Purpose:** Generated NetBSD/386 ABI structs.
- **Key symbols/config:** 32-bit `iovec`, `Iovlen int32`, includes `mmsghdr`.
- **Dependencies/integration:** NetBSD mmsg and msg backend types.
- **Risks/study notes:** mixed signed/unsigned widths require careful setters.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_netbsd_amd64.go`
- **Purpose:** Generated NetBSD/amd64 ABI structs.
- **Key symbols/config:** padded 64-bit `iovec`, `Iovlen int32`.
- **Dependencies/integration:** NetBSD amd64 backend.
- **Risks/study notes:** atypical `Iovlen int32` on 64-bit worth remembering.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_netbsd_arm.go`
- **Purpose:** Generated NetBSD/arm ABI structs.
- **Key symbols/config:** 32-bit layout; `Iovlen int32`.
- **Dependencies/integration:** NetBSD ARM support.
- **Risks/study notes:** generated ABI source of truth.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_netbsd_arm64.go`
- **Purpose:** Generated NetBSD/arm64 ABI structs.
- **Key symbols/config:** padded 64-bit `iovec` and `mmsghdr`.
- **Dependencies/integration:** NetBSD arm64 backend.
- **Risks/study notes:** keep with NetBSD syscall wrappers.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_386.go`
- **Purpose:** Generated OpenBSD/386 ABI structs.
- **Key symbols/config:** `Iovlen uint32`, compact struct.
- **Dependencies/integration:** supports OpenBSD-specific `setIov`.
- **Risks/study notes:** OpenBSD differs from other BSD `Iovlen` typing.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_amd64.go`
- **Purpose:** Generated OpenBSD/amd64 ABI structs.
- **Key symbols/config:** padded header but `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD amd64 backend.
- **Risks/study notes:** unusual 32-bit `Iovlen` on 64-bit.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_arm.go`
- **Purpose:** Generated OpenBSD/arm ABI structs.
- **Key symbols/config:** 32-bit layout, `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD ARM support.
- **Risks/study notes:** generated-only file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_arm64.go`
- **Purpose:** Generated OpenBSD/arm64 ABI structs.
- **Key symbols/config:** padded 64-bit iovec, `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD arm64 backend.
- **Risks/study notes:** ensure helpers use uint32 for `Iovlen` (they do).

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_mips64.go`
- **Purpose:** Generated OpenBSD/mips64 ABI structs.
- **Key symbols/config:** 64-bit iovec, `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD mips64 backend.
- **Risks/study notes:** same OpenBSD `Iovlen` quirk.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_ppc64.go`
- **Purpose:** Generated OpenBSD/ppc64 ABI structs.
- **Key symbols/config:** 64-bit iovec, `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD ppc64 support.
- **Risks/study notes:** generated ABI contract.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_openbsd_riscv64.go`
- **Purpose:** Generated OpenBSD/riscv64 ABI structs.
- **Key symbols/config:** 64-bit iovec, `Iovlen uint32`.
- **Dependencies/integration:** OpenBSD riscv64 path.
- **Risks/study notes:** less common arch; regression risk from low coverage.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_solaris_amd64.go`
- **Purpose:** Generated Solaris amd64 ABI structs.
- **Key symbols/config:** `iovec.Base *int8`; `msghdr` uses `Accrights` fields and padding with `Pad_cgo_2`.
- **Dependencies/integration:** consumed by Solaris-specialized pack/getter code.
- **Risks/study notes:** Solaris ABI is notably distinct from Linux/BSD.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/socket/zsys_zos_s390x.go`
- **Purpose:** Hand-maintained z/OS s390x ABI structs/constants.
- **Key symbols/config:** reordered `msghdr` fields; `cmsghdr.Len int32`; `sizeofCmsghdr=12`.
- **Dependencies/integration:** used by z/OS pack/set/syscall code.
- **Risks/study notes:** not marked generated; higher maintenance burden and drift risk versus other `zsys_*` files.

