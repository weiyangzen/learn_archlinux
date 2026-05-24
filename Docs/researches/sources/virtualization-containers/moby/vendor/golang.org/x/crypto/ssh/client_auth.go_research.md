# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/client_auth.go

Source group: `group-034256-b25a6efe0f0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/buffer.go`
- **Purpose:** Minimal producer/consumer byte buffer (`io.Reader`) using a linked list of externally owned byte slices.
- **Important symbols/config:** `buffer{Cond, head, tail, closed}`, `element`, `newBuffer`, `write`, `eof`, `Read`.
- **Dependencies:** `sync.Cond` from `newCond()` in `common.go`, `io.EOF`.
- **Integration role:** Backing store for channel data paths (`pending`, `extPending` in `channel.go`).
- **Risks:** Unbounded growth if producer outpaces consumer; `write` does not reject writes after `eof`; fairness relies on `Signal`/scheduler behavior.
- **Study notes:** Track all call sites of `eof()`/`write()` to confirm shutdown ordering and absence of post-close writes in higher layers.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/certs.go`
- **Purpose:** OpenSSH certificate model, parsing/marshaling, signing, and verification (`CertChecker` for host/user validation).
- **Important symbols/config:** `Certificate`, `Signature`, cert algo constants, `CertChecker`, `SignCert`, `NewCertSigner`, `underlyingAlgo`, `certificateAlgo`, `certKeyAlgoNames`.
- **Dependencies:** `keys.go` (`PublicKey`, `Signer`, parse/verify), `messages.go` marshal/unmarshal helpers, `net`, `time`, `sort`.
- **Integration role:** Bridges cert handling into host key checks (`client` side) and user auth (`server` side), while mapping cert algos to underlying signature algos.
- **Risks:** `Certificate.Type()` panics on unknown key type; `source-address` critical option explicitly deferred elsewhere; strict lexical-order parsing in options can reject non-compliant certs.
- **Study notes:** Verify where `CheckCert` is called vs. where `source-address` enforcement actually occurs (`serverAuthenticate` path).

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/channel.go`
- **Purpose:** SSH channel implementation (duplex stream + requests + flow control) over muxed transport.
- **Important symbols/config:** `Channel`/`NewChannel` interfaces, `channel` struct, `WriteExtended`/`ReadExtended`, `adjustWindow`, `Accept`/`Reject`, `SendRequest`, `channelWindowSize`, `channelMaxPacket`.
- **Dependencies:** `mux.go`, `buffer.go`, `window` in `common.go`, message structs in `messages.go`.
- **Integration role:** Core per-session stream abstraction used by sessions, forwarding, and subsystem channels.
- **Risks:** If request channels are not drained, peers can block; packet pool reuse + concurrent writers is subtle; outbound request/reply multiplex relies on strict message ordering assumptions.
- **Study notes:** Focus on channel lifecycle transitions (`decided`, EOF, close, remove from `chanList`) to reason about hangs/leaks.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/cipher.go`
- **Purpose:** Packet encryption/decryption implementations for negotiated SSH ciphers (stream+MAC, AEAD GCM, CBC, chacha20-poly1305).
- **Important symbols/config:** `cipherModes`, `maxPacket`, `streamPacketCipher`, `gcmCipher`, `cbcCipher`, `chacha20Poly1305Cipher`, FIPS-conditioned `init()`.
- **Dependencies:** `mac.go` (`macModes`), `common.go` (`DirectionAlgorithms`), Go crypto primitives + x/crypto chacha/poly1305.
- **Integration role:** Transport packet layer used by keying transport after handshake negotiation.
- **Risks:** CBC remains available but insecure; EtM/non-EtM paths are easy to regress; packet size/padding checks are security-sensitive.
- **Study notes:** Review AEAD vs MAC code paths separately; confirm sequence number and IV increment handling during rekey boundaries.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/client.go`
- **Purpose:** Client-facing connection API, dialing, handshake bootstrap, channel-open dispatching.
- **Important symbols/config:** `Client`, `NewClientConn`, `Dial`, `HandleChannelOpen`, `HostKeyCallback`, `ClientConfig`.
- **Dependencies:** `handshake.go`, `connection.go`, `mux.go`, `client_auth.go`.
- **Integration role:** Entry point for SSH client usage and default request/channel management.
- **Risks:** Missing `HostKeyCallback` hard-fails (correct but operationally common); unknown channel types are rejected unless handlers are installed.
- **Study notes:** Map which goroutines own lifecycle (`handleGlobalRequests`, `handleChannelOpens`, forward cleanup) for shutdown behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/client_auth.go`
- **Purpose:** Client authentication state machine for `none`, `password`, `publickey`, `keyboard-interactive`, and GSSAPI-with-MIC.
- **Important symbols/config:** `AuthMethod` interface, `clientAuthenticate`, `pickSignatureAlgorithm`, `validateKey`, `handleAuthResponse`, `RetryableAuthMethod`.
- **Dependencies:** `common.go` algo helpers, `keys.go` signer interfaces, `messages.go` packet message constants/types.
- **Integration role:** Runs immediately after session setup to complete user auth with server extensions (`server-sig-algs`).
- **Risks:** Complex fallback behavior around RSA cert algs/OpenSSH compatibility can be brittle; wrong callback behavior can leak UX/security issues.
- **Study notes:** Trace `extensions["server-sig-algs"]` influence on algo selection; verify fallback semantics when server advertises incomplete capabilities.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/common.go`
- **Purpose:** Shared constants, default/insecure algorithm catalogs, negotiation helpers, global config defaults, and shared sync primitives.
- **Important symbols/config:** algorithm constants/lists (`default*`, `supported*`, `insecure*`), `SupportedAlgorithms`, `InsecureAlgorithms`, `Config.SetDefaults`, `findCommon`, `window`.
- **Dependencies:** `cipher.go`, `kex.go`, `mac.go`, `certs.go` mappings.
- **Integration role:** Central policy and filtering layer shaping handshake negotiation and runtime behavior.
- **Risks:** Silent filtering of unsupported config values can mask misconfiguration; defaults vary under FIPS mode.
- **Study notes:** Treat this as the canonical policy map when auditing negotiated algorithms and compatibility issues.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/connection.go`
- **Purpose:** Core connection interfaces and metadata wrappers used by client/server abstractions.
- **Important symbols/config:** `ConnMetadata`, `Conn`, `AlgorithmsConnMetadata`, `OpenChannelError`, `DiscardRequests`, `sshConn`.
- **Dependencies:** `mux.go` (embedded in `connection`), `common.go` (`NegotiatedAlgorithms`).
- **Integration role:** Contract boundary for upper layers (`Client`, server handlers, session code).
- **Risks:** Minimal logic here; main risk is misuse of interfaces (not servicing request channels causing deadlock).
- **Study notes:** Useful anchor for understanding which methods are safe/public vs transport-internal.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/doc.go`
- **Purpose:** Package-level protocol scope and references, including FIPS mode behavior statement.
- **Important symbols/config:** Documentation of SSH protocol coverage and explicit non-stability guarantee.
- **Dependencies:** None (doc-only).
- **Integration role:** Defines intended API expectations and security posture at package boundary.
- **Risks:** Consumers may overlook the “no Go stability promise” warning.
- **Study notes:** Pair with `common.go`/`init()` behavior to understand practical FIPS effects.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/handshake.go`
- **Purpose:** Thread-safe handshake/rekey orchestration on top of packet transport, including strict KEX mode and extension handling.
- **Important symbols/config:** `handshakeTransport`, `readLoop`, `kexLoop`, `sendKexInit`, `enterKeyExchange`, `maxPendingPackets`, strict-mode constants.
- **Dependencies:** `kex.go`, `cipher/mac` negotiation (`common.go`), host-key verify path (`client.go`/`certs.go`).
- **Integration role:** Security-critical glue between transport packets and negotiated crypto/session state.
- **Risks:** Concurrency complexity (pending queues, condition variables, shutdown races); strict mode sequencing rules are easy to break.
- **Study notes:** Validate first-kex path separately from rekey path; check packet queue backpressure behavior during long KEX.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/kex.go`
- **Purpose:** Key exchange implementations (DH groups, ECDH, curve25519, DH-GEX) and algorithm registry.
- **Important symbols/config:** `kexAlgorithm` interface, `kexResult`, `kexAlgoMap`, DH group constants, `curve25519sha256`, `dhGEXSHA`.
- **Dependencies:** `messages.go` for wire formats, `keys.go` signing path via `signAndMarshal`, `common.go` algorithm names/FIPS selection.
- **Integration role:** Performs secret agreement and handshake hash/signature material for `handshake.go`.
- **Risks:** Parameter validation is security-critical (bounds checks on DH/EC points); GEX request constraints and group selection affect interoperability/security.
- **Study notes:** Compare each KEX’s `H` construction inputs to RFC requirements when auditing interop bugs.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/keys.go`
- **Purpose:** Public/private key parsing, marshaling, verification, signer abstraction, and OpenSSH key format support.
- **Important symbols/config:** `PublicKey`/`Signer`/`AlgorithmSigner`/`MultiAlgorithmSigner`, `ParsePublicKey`, `ParseAuthorizedKey`, `ParseKnownHosts`, `NewSignerFromKey`, `ParsePrivateKey*`, fingerprint helpers.
- **Dependencies:** `certs.go` (`parseCert`), `common.go` hash/algo helpers, `messages.go` marshal/unmarshal.
- **Integration role:** Identity/auth substrate for host key verification, user auth, certificate usage, and key management utilities.
- **Risks:** Broad format support increases parser attack surface; legacy/insecure algorithms still parse for compatibility; nuanced RSA signature compatibility behavior may surprise strict implementations.
- **Study notes:** Separate “key format” vs “signature algorithm” concepts; many subtle checks depend on that distinction.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/mac.go`
- **Purpose:** MAC algorithm registry and constructors, including EtM flags and truncated SHA1 variant.
- **Important symbols/config:** `macMode`, `macModes`, `truncatingMAC`, FIPS-conditioned `init()`.
- **Dependencies:** Used by `cipher.go` stream/CBC packet ciphers.
- **Integration role:** Provides integrity/authentication layer for non-AEAD SSH ciphers.
- **Risks:** Inclusion of insecure SHA1-96 for compatibility; ordering/defaults differ under FIPS.
- **Study notes:** Verify negotiated MAC choices against policy (`common.go`) and peer capabilities.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/messages.go`
- **Purpose:** SSH wire message constants, structs, reflection-based marshal/unmarshal, and decoder dispatch.
- **Important symbols/config:** message type constants, `Marshal`, `Unmarshal`, `decode`, parsing helpers (`parseString`, `parseInt`, etc.).
- **Dependencies:** Used by virtually all transport/auth/channel code paths.
- **Integration role:** Serialization backbone; correctness here is prerequisite for every protocol phase.
- **Risks:** Reflection-based parser is flexible but easy to misuse (`ssh:"rest"`, `sshtype` tags); malformed input handling must stay strict.
- **Study notes:** Keep a mental map of overlapping numeric message IDs by phase (e.g., auth subtype collisions) to avoid misinterpretation.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/mlkem.go`
- **Purpose:** Hybrid post-quantum KEX: ML-KEM768 + X25519 with SHA-256 combiner.
- **Important symbols/config:** `mlkem768WithCurve25519sha256`, hybrid key length checks, secret combiner (`sha256(mlkemSecret || x25519Secret)`).
- **Dependencies:** `crypto/mlkem`, `curve25519`, shared KEX scaffolding from `kex.go`.
- **Integration role:** New default-preferred KEX option via `common.go`/`kexAlgoMap`.
- **Risks:** Interop depends on draft behavior and exact byte layout; strict length checks can reject non-conforming peers.
- **Study notes:** Track Go version/FIPS caveats noted in code comments; this path is comparatively new and worth targeted tests.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/mux.go`
- **Purpose:** SSH connection protocol multiplexer routing global requests and per-channel packets over one packet stream.
- **Important symbols/config:** `mux`, `chanList`, `newMux`, `loop`, `onePacket`, `OpenChannel`, `SendRequest`, `handleChannelOpen`.
- **Dependencies:** `channel.go` for channel objects, `messages.go` decoding, underlying `packetConn` from handshake/transport.
- **Integration role:** Runtime core after handshake: coordinates all channels/requests and propagates connection-level errors.
- **Risks:** Deadlocks if consumers fail to service channels/requests; unknown-channel handling must remain RFC-correct; lifecycle shutdown closes many channels at once.
- **Study notes:** Audit blocking points (`globalResponses`, `incomingChannels`, per-channel `msg`) when diagnosing stalls.

