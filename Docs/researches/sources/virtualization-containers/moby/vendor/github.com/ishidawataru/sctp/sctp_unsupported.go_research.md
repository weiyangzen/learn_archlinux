# Research: sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/sctp_unsupported.go

Source group: `group-033508-ac5badae93b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/.gitignore`
- **Purpose**: Excludes build/test artifacts for this vendored Go SCTP library.
- **Important symbols/config**: Patterns for platform binaries (`*.exe`, `*.so`, etc.), test binaries (`*.test`), coverage output (`*.out`), Glide cache (`.glide/`), and built example binary (`example/example`).
- **Dependencies**: Implies Go toolchain usage (`go test -c`, coverage tooling) and historical Glide usage.
- **Integration role**: Keeps vendor tree clean/reproducible in source control.
- **Risks**: If this vendor snapshot is edited locally, ignored artifacts may hide local behavior differences.
- **Study notes**: Presence of Glide ignore hints this code predates modern Go modules.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/.travis.yml`
- **Purpose**: CI matrix for test/build validation across Go versions and Linux architectures.
- **Important symbols/config**:
  - Go versions: `1.9.x` through `1.13.x`.
  - Architectures include `amd64`, `ppc64le`.
  - `allow_failures` for some versions on `ppc64le`.
  - Script runs `go test -race ./...` and cross-compiles multiple targets.
- **Dependencies**: Travis CI, Go compiler, Linux cross-build support.
- **Integration role**: Documents intended compatibility envelope for the library snapshot consumed by Moby.
- **Risks**: CI config is legacy/outdated (old Go versions, Travis-specific); may not reflect current kernel/Go SCTP behavior.
- **Study notes**: Explicit note says `386`/`windows` may compile but not function, aligning with unsupported runtime paths.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/GO_LICENSE`
- **Purpose**: BSD-style Go Authors license for code copied/adapted from Go stdlib.
- **Important symbols/config**: Standard 3-clause-style redistribution/disclaimer terms.
- **Dependencies**: Legal dependency for reused Go networking code.
- **Integration role**: Satisfies attribution/compliance for files marked “from https://github.com/golang/go”.
- **Risks**: Compliance risk if this file is removed while retaining borrowed code.
- **Study notes**: Cross-referenced by `NOTICE` and comments in `ipsock_linux.go`.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/LICENSE`
- **Purpose**: Main Apache-2.0 license for the SCTP project.
- **Important symbols/config**: Patent grant, redistribution conditions, NOTICE handling.
- **Dependencies**: Governs most project-authored files (e.g., `sctp.go`, `sctp_linux.go`).
- **Integration role**: Defines legal terms for vendoring into Moby.
- **Risks**: Must preserve license + NOTICE in downstream redistribution.
- **Study notes**: Dual-license situation exists: Apache-2.0 + GO_LICENSE for imported portions.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/NOTICE`
- **Purpose**: Attribution map identifying third-party-origin code.
- **Important symbols/config**: States `ipsock_linux.go` includes Go-authored code under `GO_LICENSE`.
- **Dependencies**: Tied directly to Apache-2.0 NOTICE requirements.
- **Integration role**: Clarifies provenance boundaries inside mixed-origin codebase.
- **Risks**: If additional third-party code exists but is unlisted, attribution may be incomplete.
- **Study notes**: Minimal but sufficient pointer for reviewers performing license audits.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/README.md`
- **Purpose**: High-level package description and quick usage example.
- **Important symbols/config**: Example executable supports `-server`, `-port`, multi-IP input via comma-separated list.
- **Dependencies**: Relies on `example/sctp.go` (not shown here) and Go build tooling.
- **Integration role**: Entry point for developers to understand SCTP multi-homing usage.
- **Risks**: Documentation is sparse; does not describe platform limitations or API details found in code.
- **Study notes**: Build badge points to Travis, consistent with legacy CI setup.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/ipsock_linux.go`
- **Purpose**: IP-family/address capability and socket-family selection helpers, adapted from Go net internals.
- **Important symbols/config**:
  - Capability probing: `ipStackCapabilities`, `supportsIPv4`, `supportsIPv6`, `supportsIPv4map`.
  - Address conversion: `ipToSockaddr`, `sockaddr`.
  - Family selection: `favoriteAddrFamily(network, laddr, raddr, mode)`.
  - SCTP socket defaults: `setDefaultSockopts` sets `IPV6_V6ONLY` and `SO_BROADCAST`.
- **Dependencies**: `net`, `syscall`, `sync`, `os`; relies on `SCTPAddr` type from `sctp.go`.
- **Integration role**: Core decision layer used by listen/dial paths to choose AF_INET vs AF_INET6 and dual-stack behavior.
- **Risks**:
  - Zone handling for IPv6 intentionally simplified (`ZoneId: 0` in one path).
  - Uses runtime probing via bind/socket behavior; kernel differences can change outcomes.
  - `setDefaultSockopts` enabling broadcast may be unnecessary for SCTP and potentially surprising.
- **Study notes**: Comments explicitly mark divergences from Go stdlib (“for SCTP only”, wildcard handling based on first IP in list).

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/sctp.go`
- **Purpose**: Main protocol/API layer: constants, address handling, connection/listener abstractions, sockopt helpers, and high-level SCTP operations.
- **Important symbols/config**:
  - Protocol/socket constants (`SOL_SCTP`, `SCTP_*` opt names, event flags).
  - Core types: `SCTPAddr`, `SCTPConn`, `SCTPListener`, `SocketConfig`, `SndRcvInfo`, `Status`, `PeerAddrinfo`.
  - Address parsing/serialization: `ResolveSCTPAddr`, `ToRawSockAddrBuf`, `resolveFromRawAddr`.
  - Multi-address ops: `SCTPBind`, `SCTPConnect` (`CONNECTX3` fallback to `CONNECTX`).
  - Event API: `SubscribeEvents`, `SubscribedEvents`, `NotificationHandler`.
- **Dependencies**: `syscall`, `unsafe`, `net`, `encoding/binary`, atomics, plus OS-specific implementations in `sctp_linux.go`/`sctp_unsupported.go`.
- **Integration role**: Shared cross-platform API surface consumed by Linux-specific transport code; provides net.Conn-like wrappers and SCTP-specific controls.
- **Risks**:
  - Heavy `unsafe` + raw syscall structs; sensitive to ABI/layout assumptions.
  - Potential bug risk in raw address sizing/counting (e.g., `AddrNum` set from byte length in `SCTPConnect` path).
  - Deadline methods return `EOPNOTSUPP`, so users expecting full `net.Conn` semantics may mis-handle timeouts.
  - Endianness handling for `PPID` is manual and easy to misuse outside provided methods.
- **Study notes**: `SocketConfig.Control` mirrors Go net dialer/listener control hooks, useful integration seam for advanced socket setup.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/sctp_linux.go`
- **Purpose**: Linux (non-386) concrete implementation for SCTP syscalls, read/write paths, dial/listen, and fd lifecycle.
- **Important symbols/config**:
  - Build tags: `linux && !386`.
  - Direct syscall wrappers: `setsockopt`, `getsockopt` using `SYS_*SOCKOPT`.
  - I/O: `SCTPWrite` with SCTP cmsg, `SCTPRead` with notification handling and ancillary parsing.
  - Connection setup: `listenSCTPExtConfig`, `dialSCTPExtConfig`, `FileListener`, `AcceptSCTP`.
  - Close behavior sends `SCTP_EOF` then shutdown/close.
- **Dependencies**: Linux kernel SCTP support, `syscall`, runtime arch checks (`s390x` optlen special case), helpers from `ipsock_linux.go` and `sctp.go`.
- **Integration role**: Operational backend behind the public API; where actual socket semantics are enforced.
- **Risks**:
  - Raw syscalls bypass higher-level Go net safety; portability and future Go syscall changes are concerns.
  - Notification handler runs inline in read loop; handler errors or heavy logic directly affect data path.
  - `rawConn` only implements `Control`; `Read`/`Write` panic if used.
- **Study notes**: 386 exclusion is explicit due to missing syscall constants; matches unsupported stub file.

### `sources/virtualization-containers/moby/vendor/github.com/ishidawataru/sctp/sctp_unsupported.go`
- **Purpose**: Stub implementation for unsupported platforms (`!linux` or `linux/386`).
- **Important symbols/config**:
  - Build tag: `!linux linux,386`.
  - Central error: `ErrUnsupported` with GOOS/GOARCH in message.
  - All operations (`Dial`, `Listen`, read/write, sockopts) return `ErrUnsupported`.
- **Dependencies**: `runtime` for platform string; mirrors API signatures from supported implementation.
- **Integration role**: Preserves compile-time API availability while failing fast at runtime on unsupported targets.
- **Risks**: Consumers may compile successfully on unsupported targets and only fail at runtime if not guarded.
- **Study notes**: Useful for cross-platform builds in large repos (like Moby) where SCTP is optional/conditional.

