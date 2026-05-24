# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/streamlocal.go

Source group: `group-034257-7518955133f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/server.go`
- **Purpose:** Core server-side SSH handshake and authentication loop (`NewServerConn`, `serverHandshake`, `serverAuthenticate`) plus auth policy/config types.
- **Important symbols/config:**
  - `Permissions`: auth-result carrier (`CriticalOptions`, `Extensions`, `ExtraData`).
  - `ServerConfig`: auth callbacks, `PublicKeyAuthAlgorithms`, `MaxAuthTries`, `NoClientAuth`, banners, pre-auth hook, GSSAPI config.
  - `PartialSuccessError` + `ServerAuthCallbacks`: supports multi-step auth by replacing allowed callbacks mid-session.
  - `VerifiedPublicKeyCallback`: post-signature verification hook; ownership of `Permissions` transferred.
  - `maxCachedPubKeys = 1`: deliberate behavior change to force “last offered key” semantics.
- **Dependencies:** net transport (`transport.go`), key parsing/signature verification, RFC4252/4256/4462 message parsing, GSS hooks (`ssh_gss.go`).
- **Integration role:** Entry point for accepting server connections; bridges wire-level auth packets to application policy via callbacks.
- **Risks/edge cases:**
  - Misconfigured callbacks can silently disable auth methods or allow weak flows (`NoClientAuth`, negative `MaxAuthTries`).
  - Only `source-address` critical option is enforced by library; others (like force-command) must be enforced by caller.
  - `PublicKeyCallback` + `VerifiedPublicKeyCallback` contract is strict; partial-success from wrong stage is a hard error.
  - Auth failure counting has nuanced `none` handling; behavior differences can surprise implementers.
- **Study notes:** Trace `userAuthLoop` as a state machine; pay attention to partial-success transitions and method list regeneration.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/session.go`
- **Purpose:** Client-side SSH session abstraction for exec/shell/subsystem, PTY, env, signal, stdio piping, and exit-status handling.
- **Important symbols/config:**
  - `Session` lifecycle: `Start`/`Run`/`Shell` -> `start()` -> `Wait()`.
  - I/O setup helpers: `stdin`, `stdout`, `stderr`; pipe APIs (`StdinPipe`, `StdoutPipe`, `StderrPipe`).
  - Exit reporting: `Waitmsg`, `ExitError`, `ExitMissingError`; `wait(reqs)` parses `exit-status` and `exit-signal`.
  - `TerminalModes` constants and signal constants (RFC 4254 mapping).
- **Dependencies:** SSH `Channel` request/reply plumbing; `io.Copy` goroutines; binary parsing for exit codes.
- **Integration role:** High-level command/session API used by callers instead of manual channel request handling.
- **Risks/edge cases:**
  - Shared buffering between stdout/stderr can block remote process if readers/writers stall.
  - `SetDeadline`/`SetReadDeadline`/`SetWriteDeadline` on `chanConn` are unsupported in lower layer, so timeout expectations can fail.
  - Misuse of `Stdout`/`Stderr` with `Output`/`CombinedOutput` returns immediate errors.
- **Study notes:** Follow `start()` + `Wait()` concurrency pattern to understand when copy errors vs remote exit errors are returned.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/ssh_gss.go`
- **Purpose:** GSSAPI/Kerberos extension interfaces and helpers for `gssapi-with-mic` auth.
- **Important symbols/config:**
  - `GSSAPIClient`, `GSSAPIServer` interfaces define token exchange, MIC creation/verification, context teardown.
  - `krb5Mesh`/`krb5OID`: Kerberos V5 mechanism only.
  - `parseGSSAPIPayload`: bounded mechanism parsing (`maxMechs = 64`).
  - `buildMIC`: constructs RFC4462 MIC payload.
- **Dependencies:** ASN.1 OID parsing (`encoding/asn1`), shared SSH payload parsers (`parseUint32`, `parseString`).
- **Integration role:** Plug-in boundary used by server/client auth flows; concrete crypto mech is provided by caller implementation.
- **Risks/edge cases:**
  - Mechanism negotiation is intentionally narrow (Kerberos-only), so broader GSSAPI expectations may fail.
  - Payload parsing is strict; malformed OID vectors fail fast.
- **Study notes:** Read alongside `server.go` GSS path (`gssExchangeToken`) for end-to-end packet order.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/streamlocal.go`
- **Purpose:** OpenSSH streamlocal (Unix socket) forwarding: remote listen (`streamlocal-forward`) and direct dialing (`direct-streamlocal`).
- **Important symbols/config:**
  - `Client.ListenUnix`, `dialStreamLocal`.
  - `unixListener` implementing `net.Listener` over SSH channels.
  - Wire payload structs for streamlocal open/forward/cancel messages.
- **Dependencies:** Forward registry and channel handling from `tcpip.go` (`forwards`, `forward`), SSH global/channel requests.
- **Integration role:** Unix-domain equivalent of TCP forwarding in the same forwarding subsystem.
- **Risks/edge cases:**
  - Listener bookkeeping is removed locally before remote cancel confirmation; remote failure can leave mismatch.
  - Remote peer policy controls acceptance; request denial surfaces as runtime errors.
- **Study notes:** Compare with TCP listener flow in `tcpip.go`; structure is parallel with different payload types.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/tcpip.go`
- **Purpose:** SSH TCP/Unix forwarding and dialing implementation (`tcpip-forward`, `direct-tcpip`, streamlocal forwarding integration).
- **Important symbols/config:**
  - `Client.Listen`, `ListenTCP`, `Dial`, `DialContext`, `DialTCP`.
  - OpenSSH<6 workaround: `isBrokenOpenSSHVersion` + `autoPortListenWorkaround` for port `0`.
  - `forwardList`/`forwardEntry`: synchronized mapping of remote forward targets to listener channels.
  - `parseTCPAddr`: strict origin IP parsing for forwarded connections.
  - `chanConn`: `net.Conn` wrapper over SSH `Channel`.
- **Dependencies:** Global/channel request APIs, `streamlocal.go` payload type, connection multiplexing.
- **Integration role:** Main port-forwarding layer for tunneling features; shared by both TCP and Unix forwarding paths.
- **Risks/edge cases:**
  - `DialContext` uses goroutine + cancellation close; race-safe but adds async complexity.
  - `chanConn` deadlines are unsupported (returns errors), which can break callers assuming full `net.Conn` deadline semantics.
  - Forward matching requires exact network/address key; mismatches reject incoming channels as prohibited.
- **Study notes:** Track lifecycle: add forward entry -> accept forwarded channel -> listener `Accept` -> remove on `Close`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/transport.go`
- **Purpose:** Low-level SSH packet transport: buffered IO, cipher/MAC application, key-change transitions, version exchange.
- **Important symbols/config:**
  - `transport` with independent read/write `connectionState` (separate seq nums/keys).
  - `prepareKeyChange`, `msgNewKeys` handling, strict KEX toggles (`setStrictMode`, `setInitialKEXDone`).
  - `newPacketCipher` + `generateKeyMaterial` implement RFC4253 key derivation.
  - `exchangeVersions`/`readVersion` implement SSH identification exchange.
- **Dependencies:** Cipher/MAC registries (`cipherModes`, `macModes`, `aeadCiphers`), negotiated algorithm structs, KEX result.
- **Integration role:** Foundation under both client and server handshake/auth/channel layers; all packet IO passes here.
- **Risks/edge cases:**
  - Strict mode requires exact sequence state; wrong ordering yields hard errors.
  - Missing pending key material on outbound `msgNewKeys` panics.
  - Version parsing is lenient for interoperability, which may admit nonconforming banners.
- **Study notes:** Best read in order: `newTransport` -> `readPacket/writePacket` -> `connectionState` key-switch behavior.

