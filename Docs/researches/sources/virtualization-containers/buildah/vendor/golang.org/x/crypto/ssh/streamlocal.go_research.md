# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/streamlocal.go

Source group: `group-028083-79a0dc501af8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/server.go`

- **Purpose**: Server-side SSH handshake and authentication orchestration (`NewServerConn`, `serverHandshake`, `serverAuthenticate`), including auth method negotiation, callback wiring, and auth failure reporting.
- **Important symbols/configuration**:
  - `ServerConfig`: central auth and handshake config (host keys, auth callbacks, `MaxAuthTries`, `PublicKeyAuthAlgorithms`, banners, pre-auth hook, GSSAPI config).
  - `Permissions`: auth-time data carrier (`CriticalOptions`, `Extensions`, `ExtraData`) passed into `ServerConn`.
  - `PartialSuccessError` + `ServerAuthCallbacks`: supports multi-step auth with dynamically changing allowed methods.
  - `VerifiedPublicKeyCallback`: post-signature verification hook; guarded against incompatible partial-success usage.
  - `maxCachedPubKeys = 1`: intentional API-behavior constraint for public key callback consistency.
  - `ServerAuthError`, `ErrNoAuth`, `BannerError`: structured auth failure/error semantics.
- **Dependencies**: `net`, `io`, `bytes`, `strings`, `slices`, internal SSH transport/marshal/unmarshal/signature helpers, GSS helpers from `ssh_gss.go`.
- **Integration role**: Entry point for server-mode connections; bridges transport layer to authenticated mux/channel layer and exposes callbacks for embedding SSH servers.
- **Risks / edge cases**:
  - Misconfiguration fails hard (`no host keys`, `no auth methods`).
  - Only `source-address` critical option is enforced by library; other cert critical options must be enforced by consumer.
  - Partial success path forbids username changes later; callback chains must be carefully designed.
  - Public key algorithm compatibility checks are strict; unsupported/incorrect algo mapping causes auth rejection.
  - Auth loop behavior around max tries mirrors OpenSSH but can surprise custom clients.
- **Study notes**:
  - Trace auth flow by method: `none` → password/publickey/kbdint/GSSAPI.
  - Note split between key acceptance (`PublicKeyCallback`) and possession proof (`VerifiedPublicKeyCallback`).
  - Useful seam points for custom policy: `PreAuthConnCallback`, `AuthLogCallback`, `BannerCallback`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/session.go`

- **Purpose**: Client-side SSH session abstraction for exec/shell/subsystem/pty plus stdin/stdout/stderr plumbing and exit-status interpretation.
- **Important symbols/configuration**:
  - `Session`: owns channel, stream endpoints, lifecycle flags, copy goroutines, and exit-status channel.
  - `Start`/`Run`/`Shell`/`Wait`: core lifecycle; single-start enforcement.
  - `RequestPty`, `WindowChange`, `Setenv`, `Signal`, `RequestSubsystem`: RFC 4254 request wrappers.
  - `Output`/`CombinedOutput`: convenience capture APIs (`singleWriter` protects combined buffer).
  - `ExitError`, `ExitMissingError`, `Waitmsg`: normalized process-exit reporting.
  - `StdinPipe`/`StdoutPipe`/`StderrPipe`: mutually exclusive with direct `Stdin`/`Stdout`/`Stderr` assignment.
- **Dependencies**: `io`, `bytes`, `encoding/binary`, `sync`, internal `Channel` and SSH request message machinery.
- **Integration role**: High-level consumer API on top of SSH channel type `"session"` for remote command execution and interactive shells.
- **Risks / edge cases**:
  - Shared buffering between stdout/stderr can block remote process if readers/writers are slow.
  - Missing exit-status/signal yields `ExitMissingError`; callers must handle non-`*ExitError` failures.
  - Pipe/setup misuse (e.g., set `Stdout` then call `StdoutPipe`) returns runtime errors.
  - `Wait` drains copy goroutines; caller skipping `Wait` after `Start` can leak expected lifecycle completion.
- **Study notes**:
  - Read `start()` + `stdin/stdout/stderr()` together for goroutine/copy model.
  - `wait(reqs)` handles non-exit channel requests with OpenSSH-like keepalive reply behavior.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/ssh_gss.go`

- **Purpose**: GSSAPI/Kerberos interface contracts and helper encoding/parsing for `gssapi-with-mic` auth.
- **Important symbols/configuration**:
  - `GSSAPIClient` / `GSSAPIServer`: pluggable interfaces for context establishment, MIC generation/verification, and context teardown.
  - `krb5Mesh` + `krb5OID`: Kerberos V5 mechanism identifiers.
  - `parseGSSAPIPayload`: parses mechanism OID list with sanity limits (`maxMechs = 64`).
  - `buildMIC`: constructs MIC payload per RFC 4462.
- **Dependencies**: `encoding/asn1`, `errors`, plus shared SSH parsing helpers.
- **Integration role**: Supporting module consumed by server/client auth paths (server-side use shown in `server.go`).
- **Risks / edge cases**:
  - Only Kerberos V5 mechanism is supported, limiting interoperability.
  - Payload parsing rejects malformed mechanism counts/ASN.1 OIDs.
  - Interface implementers must correctly clean up half-built contexts (`DeleteSecContext`) to avoid leaks.
- **Study notes**:
  - Follow RFC mapping comments in interface docs; they directly mirror flow sequencing requirements.
  - `buildMIC` input order matters for successful MIC verification.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/streamlocal.go`

- **Purpose**: OpenSSH streamlocal (Unix socket) forwarding support for SSH client (`streamlocal-forward`, `direct-streamlocal`).
- **Important symbols/configuration**:
  - `Client.ListenUnix`: requests remote Unix socket listener and registers forward entry.
  - `dialStreamLocal`: opens `direct-streamlocal@openssh.com` channel for outbound Unix socket connects.
  - `unixListener` (`Accept`, `Close`, `Addr`): net.Listener wrapper over SSH forwarded channels.
- **Dependencies**: `net`, `io`, `errors`, shared forwarding registry/types from `tcpip.go`, channel request discard helper.
- **Integration role**: Unix-domain-socket counterpart to TCP forwarding APIs, integrated into shared `forwardList` dispatch.
- **Risks / edge cases**:
  - Request denial paths return explicit errors; no fallback.
  - `Close` removes local forward mapping before remote cancel result is known.
  - `reserved` fields in payload structs indicate protocol placeholders; compatibility depends on peer behavior.
- **Study notes**:
  - Read jointly with `tcpip.go` forwarding dispatcher (`handleChannels`) to see full inbound path.
  - Address model uses synthetic `@` UnixAddr for peer side in accepted conns.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/tcpip.go`

- **Purpose**: SSH tunneling primitives for remote listen (`tcpip-forward`), cancel, inbound forwarded channel handling, and outbound dial (`direct-tcpip` + streamlocal).
- **Important symbols/configuration**:
  - `Client.Listen`, `ListenTCP`, `listenTCPInternal`, `ListenUnix`: listener setup APIs by network type.
  - `forwardList`/`forwardEntry`/`forward`: mapping and delivery of inbound forwarded channels.
  - `handleForwards`: lazy goroutine startup for forwarded channel handlers.
  - OpenSSH workaround: `isBrokenOpenSSHVersion`, `autoPortListenWorkaround` for pre-6.0 auto-port bug.
  - `Dial`, `DialContext`, `DialTCP`, `dial`: outbound connect APIs.
  - `chanConn`: `net.Conn` adapter over SSH channel (deadline methods unimplemented).
- **Dependencies**: `net`, `net/netip`, `context`, `sync`, `time`, `math/rand`, `strconv`, `strings`, `io`, shared channel/request machinery and streamlocal payloads.
- **Integration role**: Core port-forwarding/dial layer used by consumers to tunnel TCP/Unix traffic over SSH.
- **Risks / edge cases**:
  - `SetDeadline`/`SetReadDeadline`/`SetWriteDeadline` on `chanConn` always error; callers expecting real deadline support may break.
  - Forward matching requires exact network/address key consistency (`host:port` or socket path); mismatch yields rejected incoming channels.
  - Auto-port workaround is probabilistic (`10` random tries) and may still fail.
  - `handleChannels` panics on unknown channel type (assumes controlled source channels).
- **Study notes**:
  - Inbound path: `HandleChannelOpen(...)` → `forwardList.handleChannels` → listener channel → `Accept`.
  - Outbound path: `Dial*` → `OpenChannel("direct-tcpip"/"direct-streamlocal@openssh.com")` → `chanConn`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/transport.go`

- **Purpose**: Low-level SSH packet transport: buffering, packet cipher/MAC application, sequence numbers, key-change transitions, version exchange.
- **Important symbols/configuration**:
  - `transport` with separate `reader`/`writer` `connectionState` (distinct keys/algorithms per direction).
  - `packetConn` and `packetCipher` interfaces isolate framed encrypted packet IO.
  - `prepareKeyChange`, `setStrictMode`, `setInitialKEXDone`: key rekeying and strict-KEX behavior.
  - `readPacket`/`writePacket`: packet flow with ignore/debug filtering in strict mode pre-initial-KEX.
  - `newPacketCipher`, `generateKeyMaterial`: key derivation and cipher setup from negotiated algorithms.
  - `exchangeVersions`, `readVersion`: banner/version negotiation logic and tolerance for nonconforming peers.
- **Dependencies**: `bufio`, `io`, `bytes`, `errors`, `fmt`, `log`, internal cipher/MAC registries, negotiated algorithm and KEX result types.
- **Integration role**: Foundational transport used by both client and server handshake/auth/channel layers.
- **Risks / edge cases**:
  - Strict mode enforces sequence-number expectations; unexpected state triggers hard errors.
  - `msgNewKeys` handling depends on pending key material; missing material causes error/panic paths.
  - Version reading enforces max length and ASCII safety checks on local version line.
  - Disconnect packets are converted into errors at this layer, affecting upper-layer error handling assumptions.
- **Study notes**:
  - Sequence reset to `0` on key switch under strict mode is a key protocol detail.
  - `readPacket` copies decrypted packet before return to avoid reuse of internal buffers.

