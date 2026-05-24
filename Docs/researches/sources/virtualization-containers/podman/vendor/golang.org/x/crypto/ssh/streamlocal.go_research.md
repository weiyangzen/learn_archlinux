# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/streamlocal.go

Source group: `group-035813-5ca570e210e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/server.go`

- **Purpose**: Core server-side SSH handshake/authentication flow (`NewServerConn`, `serverHandshake`, `serverAuthenticate`) plus server auth policy/config types.
- **Important symbols/config**
  - `ServerConfig`: central auth and handshake policy (host keys, `NoClientAuth`, callbacks, `MaxAuthTries`, `PublicKeyAuthAlgorithms`, banners, GSSAPI).
  - `Permissions`: auth-result carrier (`CriticalOptions`, `Extensions`, `ExtraData`) passed into `ServerConn`.
  - `VerifiedPublicKeyCallback`: post-signature verification hook; enforces stricter split between key acceptance and proof-of-possession.
  - `PartialSuccessError` + `ServerAuthCallbacks`: multi-step auth orchestration (e.g., MFA-like flows).
  - `pubKeyCache` with `maxCachedPubKeys = 1`: intentionally constrained to align callback behavior with actually-used key.
- **Dependencies**
  - Internal SSH transport/mux/message marshal/unmarshal.
  - `net`, `io`, `slices`, `strings`, plus GSSAPI interfaces from `ssh_gss.go`.
- **Integration role**
  - Entry point for any consumer constructing SSH servers from this vendored package; bridges low-level transport to authenticated `ServerConn` + channels/requests.
- **Risks / edge cases**
  - Misconfiguration failures are explicit (no host keys, no auth methods).
  - `CriticalOptions` enforcement is partial in-library (`source-address` only); callers must enforce others (e.g., `force-command`).
  - Partial-success state forbids user switching and changes auth method set mid-session; misuse can break clients.
  - Auth failure counting has nuanced exceptions (`none` first try), easy to misunderstand during hardening.
- **Study notes**
  - Read auth loop as a state machine: request parse → method dispatch → callback result normalization → failure method advertisement.
  - Track where errors are protocol errors vs auth errors (`ServerAuthError.Errors`).
  - Verify banner behavior (`BannerCallback`, `BannerError`) relative to client UX/security messaging.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/session.go`

- **Purpose**: High-level SSH session API for remote command/shell execution, pipes, PTY/subsystem/signal control, and exit status handling.
- **Important symbols/config**
  - `Session` lifecycle: `Start`/`Run`/`Shell` (single-start guarded by `started`), then `Wait`.
  - I/O wiring: `stdin/stdout/stderr` setup via `copyFuncs` goroutines; optional `StdinPipe`, `StdoutPipe`, `StderrPipe`.
  - Control requests: `Setenv`, `RequestPty`, `RequestSubsystem`, `WindowChange`, `Signal`.
  - Exit modeling: `Waitmsg`, `ExitError`, `ExitMissingError`.
- **Dependencies**
  - SSH `Channel` + request channel semantics; `io`, `sync`, `encoding/binary`.
- **Integration role**
  - Client-facing abstraction on top of channel protocol (`exec`, `shell`, `pty-req`, `exit-status`, etc.).
- **Risks / edge cases**
  - Shared buffering between stdout/stderr can block remote process if readers/writers stall.
  - If server omits both exit-status and exit-signal, caller gets `ExitMissingError` (not success).
  - Pipe API exclusivity rules (`Stdout` vs `StdoutPipe`, etc.) are strict; misuse errors early.
  - Deadline methods on channel-backed `net.Conn` are unsupported elsewhere (`tcpip.go`), so timeout handling must be external.
- **Study notes**
  - Follow `start()` + `Wait()` together to understand goroutine/error synchronization.
  - Review RFC 4254 mappings for each request type for interoperability debugging.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/ssh_gss.go`

- **Purpose**: GSSAPI (Kerberos V5-focused) auth interfaces and payload helpers for SSH `gssapi-with-mic`.
- **Important symbols/config**
  - `GSSAPIClient` / `GSSAPIServer` interfaces define token exchange, MIC generation/verification, and context cleanup.
  - `krb5Mesh` / `krb5OID`: only Kerberos V5 mechanism is modeled.
  - `parseGSSAPIPayload`: validates mechanism count and ASN.1 OID parsing.
  - `buildMIC`: constructs MIC input bytes per RFC 4462.
- **Dependencies**
  - `encoding/asn1`; shared parse helpers from SSH package.
- **Integration role**
  - Used by server auth path (`server.go`) and corresponding client flows to plug external Kerberos/GSS implementations.
- **Risks / edge cases**
  - Mechanism parsing is bounded (`maxMechs`) but malformed ASN.1 still surfaces runtime parse errors.
  - Security depends heavily on correct external GSS implementation of `AcceptSecContext`/`VerifyMIC`.
- **Study notes**
  - Cross-read with `server.go:gssExchangeToken` for full handshake sequencing.
  - Pay attention to cleanup guarantees (`DeleteSecContext`) for half-built contexts.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/streamlocal.go`

- **Purpose**: OpenSSH streamlocal (Unix socket) forwarding support over SSH (`streamlocal-forward`, `direct-streamlocal`).
- **Important symbols/config**
  - `Client.ListenUnix`: requests remote Unix socket listener and returns `net.Listener`.
  - `dialStreamLocal`: opens `direct-streamlocal@openssh.com` channels.
  - `unixListener`: adapts forwarded channels to `net.Conn` (`chanConn`) with Unix addrs.
- **Dependencies**
  - Relies on forwarding registry and channel plumbing implemented in `tcpip.go` (`forwardList`, `forward`).
- **Integration role**
  - Extends generic forwarding to Unix domain sockets for client-side API symmetry (`Listen("unix", ...)`, `Dial("unix", ...)`).
- **Risks / edge cases**
  - Uses OpenSSH protocol extensions, not pure RFC baseline; peer compatibility required.
  - Address semantics are synthetic (`raddr.Name = "@"`), so callers should not over-interpret remote endpoint identity.
- **Study notes**
  - Trace alongside `tcpip.go` `handleForwards` to see shared dispatch path for `forwarded-streamlocal@openssh.com`.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/tcpip.go`

- **Purpose**: SSH TCP/Unix forwarding and remote dialing implementation; adapts SSH channels to `net.Listener`/`net.Conn`.
- **Important symbols/config**
  - Listener APIs: `Listen`, `ListenTCP`, `listenTCPInternal`, `ListenUnix` integration.
  - Forward registry: `forwardList` (`add/remove/forward/closeAll`) and channel dispatcher `handleChannels`.
  - Connection APIs: `Dial`, `DialContext`, `DialTCP`, internal `dial`.
  - OpenSSH workaround: `isBrokenOpenSSHVersion` + `autoPortListenWorkaround` for pre-6.0 auto-port bug.
- **Dependencies**
  - `context`, `net`, `netip`, `strconv`, `sync`, `time`, plus streamlocal payload types.
- **Integration role**
  - Core transport bridge for port forwarding/tunneling features in this SSH library; underpins higher-level consumers needing reverse forwards and proxied outbound connects.
- **Risks / edge cases**
  - `DialContext` uses goroutine + channel race pattern; cancellation closes late-arriving conn, but still incurs goroutine overhead per call.
  - Deadlines on `chanConn` are not implemented (`SetReadDeadline`/`SetWriteDeadline` error).
  - `parseTCPAddr` now requires parseable IP for originator fields; non-IP peers in violation of RFC will be rejected.
  - `handleChannels` panics on unknown forwarded channel type (assumes controlled source channel set).
- **Study notes**
  - Read with `streamlocal.go` to understand dual network support (`tcp` and `unix`) through one forward dispatcher.
  - Check address placeholders (`IPv4zero`) to avoid confusion in observability/logging.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/transport.go`

- **Purpose**: Lowest-level SSH packet transport: version exchange, encrypted packet read/write, sequence numbers, and key rekey transitions.
- **Important symbols/config**
  - `transport` + `connectionState`: separate read/write cipher state, independent seqnums, pending key changes.
  - `packetConn` / `packetCipher` interfaces define transport/cipher contracts.
  - Strict KEX handling: `setStrictMode`, `initialKEXDone`, filtering logic in `readPacket`.
  - `prepareKeyChange` + `newPacketCipher` + `generateKeyMaterial`: key derivation and cipher swap pipeline.
  - Version negotiation: `exchangeVersions`, `readVersion`, `packageVersion`.
- **Dependencies**
  - `bufio`, `io`, crypto primitives abstracted via cipher/mode maps elsewhere in package.
- **Integration role**
  - Foundation under both client and server transports; every higher-layer handshake/auth/channel action depends on this packet layer.
- **Risks / edge cases**
  - Key-change synchronization errors are fatal (`bogus newkeys`, panic if writer lacks pending key material).
  - Strict mode sequence resets are sensitive; incorrect sequencing can desync peers.
  - `exchangeVersions` is intentionally lenient with nonconforming peers; improves compatibility but broadens accepted inputs.
- **Study notes**
  - Best read order: `newTransport` → `readPacket/writePacket` → `connectionState` handlers → key setup helpers.
  - Distinguish protocol-level disconnect conversion (`msgDisconnect` to error) from generic I/O failures.

