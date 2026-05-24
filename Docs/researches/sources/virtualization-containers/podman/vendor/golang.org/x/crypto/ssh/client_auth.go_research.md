# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/client_auth.go

Source group: `group-035812-af2aaff9bc34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/buffer.go`
- **Purpose:** Minimal concurrent FIFO byte buffer (linked-list of `element`) used between SSH producers/consumers.
- **Important symbols:** `buffer` (`head`, `tail`, `closed`, embedded `*sync.Cond`), `write`, `Read`, `eof`, `newBuffer`.
- **Dependencies:** `sync.Cond` via `newCond()` (from `common.go`), `io.EOF`.
- **Integration role:** Backing queue for channel data paths (`channel.pending`, `channel.extPending`).
- **Risks:** Unbounded memory growth if producer outpaces consumer; `write` does not copy `buf` (caller must not mutate after enqueue); designed for blocking semantics and close-to-EOF transition.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/certs.go`
- **Purpose:** OpenSSH certificate model, parsing/marshaling, signing, and verification policy (`CertChecker`).
- **Important symbols:** cert algo constants, `Certificate`, `Signature`, `parseCert`, `SignCert`, `CertChecker` (`CheckCert`, `Authenticate`, `CheckHostKey`), `certKeyAlgoNames`, `underlyingAlgo`.
- **Dependencies:** `keys.go` (`PublicKey`, `Signer`, parsing/verification), `common.go` (algo mapping logic usage), `messages` marshaling helpers.
- **Integration role:** Enables cert-based host/user auth and cert-aware algorithm negotiation/signature validation.
- **Risks:** `Certificate.Type()` panics on unknown key type; strict lexical ordering enforced in option tuples; authority keys cannot themselves be cert keys; time checks convert `uint64` bounds to `int64` (explicit negative/overflow guards present).

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/channel.go`
- **Purpose:** SSH channel abstraction and concrete flow-controlled duplex stream implementation over `mux`.
- **Important symbols:** `Channel`, `NewChannel`, `Request`, `channel` struct, `WriteExtended`, `ReadExtended`, `handlePacket`, `adjustWindow`, `Accept`/`Reject`.
- **Dependencies:** `mux.go`, `messages.go`, `buffer.go`, `window` in `common.go`.
- **Integration role:** Core application data plane (session/stdout/stderr/requests) after transport+auth complete.
- **Risks:** Caller must service request channels or channel can hang; packet payload/window limits must remain consistent with peer behavior; buffer pool reuse and concurrent writers require care.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/cipher.go`
- **Purpose:** Packet cipher implementations (CTR+MAC, GCM, CBC, chacha20-poly1305) and cipher negotiation registry.
- **Important symbols:** `cipherModes`, `streamPacketCipher`, `gcmCipher`, `cbcCipher`, `chacha20Poly1305Cipher`, `maxPacket`.
- **Dependencies:** `mac.go` (`macModes`), `common.go` cipher constants/default lists, Go crypto packages, `chacha20`/`poly1305`.
- **Integration role:** Used by transport layer packet read/write paths during/after key exchange.
- **Risks:** In-place payload encryption mutates buffers; CBC modes retained as insecure compatibility paths; MAC/EtM handling correctness is critical; FIPS mode dynamically prunes allowed algorithms.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/client.go`
- **Purpose:** High-level SSH client wrapper (`Client`), connection bootstrap, channel-open dispatch, session creation.
- **Important symbols:** `Client`, `NewClientConn`, `Dial`, `HandleChannelOpen`, `ClientConfig`, `HostKeyCallback`, `FixedHostKey`, `InsecureIgnoreHostKey`.
- **Dependencies:** `connection.go`, `handshake.go`, `mux.go`, auth stack (`client_auth.go`).
- **Integration role:** Entry point API for consumers; stitches transport/auth/mux into ergonomic client behavior.
- **Risks:** Missing `HostKeyCallback` is hard-fail; `InsecureIgnoreHostKey` is unsafe for production; handler channels must be consumed to avoid backpressure/hangs.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/client_auth.go`
- **Purpose:** Client-side user authentication state machine for RFC 4252/4256/4462 methods.
- **Important symbols:** `clientAuthenticate`, `AuthMethod` interface, `Password*`, `PublicKeys*`, `KeyboardInteractive`, `RetryableAuthMethod`, `GSSAPIWithMICAuthMethod`, `pickSignatureAlgorithm`.
- **Dependencies:** `common.go` (`buildDataSignedForAuth`, algo helpers), `messages.go`, signer interfaces in `keys.go`.
- **Integration role:** Runs immediately after initial KEX/session establishment in `clientHandshake`.
- **Risks:** Auth method ordering/server method lists drive retries and fallback behavior; legacy server quirks handled (RSA cert algo fallback); infinite retries possible when configured (`maxTries <= 0`).

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/common.go`
- **Purpose:** Shared protocol constants, algorithm catalogs/defaults, negotiation helpers, config defaults, window primitive.
- **Important symbols:** algo constants/lists (`default*`, `supported*`, `insecure*`), `SupportedAlgorithms`, `InsecureAlgorithms`, `findCommon`, `Config.SetDefaults`, `window`.
- **Dependencies:** `cipher.go`, `mac.go`, `kex.go` registries, FIPS mode via `crypto/fips140`.
- **Integration role:** Central policy surface for what can be negotiated and how configs are sanitized.
- **Risks:** Unsupported user-specified algorithms are silently dropped in defaults processing; default lists include insecure compatibility entries unless caller constrains them.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/connection.go`
- **Purpose:** Core connection interfaces and metadata plumbing.
- **Important symbols:** `Conn`, `ConnMetadata`, `AlgorithmsConnMetadata`, `OpenChannelError`, `connection`, `sshConn`, `DiscardRequests`.
- **Dependencies:** `mux.go` for channel/global request mechanics; `client.go`/server side wrappers consume interfaces.
- **Integration role:** Stable abstraction boundary between protocol engine and higher-level client/server APIs.
- **Risks:** Callers must continuously drain request channels (`DiscardRequests` helper exists) to avoid stalls.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/doc.go`
- **Purpose:** Package-level documentation and protocol references.
- **Important symbols/config:** Explicit note that API is outside Go compatibility promise; FIPS 140-3 behavior summary.
- **Dependencies:** N/A (documentation).
- **Integration role:** Defines contract expectations and security-mode caveats for users.
- **Risks:** Users may incorrectly assume long-term API stability or broad algorithm availability under FIPS mode.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/handshake.go`
- **Purpose:** Thread-safe handshake/rekey orchestration on top of packet transport.
- **Important symbols:** `handshakeTransport`, `readLoop`, `kexLoop`, `sendKexInit`, `enterKeyExchange`, strict KEX flags (`kex-strict-*`), ext-info handling.
- **Dependencies:** `kex.go`, `common.go` negotiation utilities, `messages.go`, host key verification in `client.go`.
- **Integration role:** Governs initial KEX, rekey thresholds, and packet gating while KEX is in progress.
- **Risks:** Pending packet queue bounded (`maxPendingPackets`) and then writers block; coordination correctness around `sentInitMsg`/`writeCond` is critical; strict-mode packet handling changes early-message tolerance.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/kex.go`
- **Purpose:** Key exchange algorithm implementations (DH groups, ECDH, Curve25519, DH-GEX) and shared result model.
- **Important symbols:** `kexAlgorithm` interface, `kexResult`, `dhGroup`, `ecdh`, `curve25519sha256`, `dhGEXSHA`, `kexAlgoMap`.
- **Dependencies:** `messages.go` packet types, signer path in `keys.go` (`signAndMarshal`), `common.go` algorithm selection.
- **Integration role:** Called by handshake transport to produce shared secret/session hash and signed host proof.
- **Risks:** Security depends on strict parameter validation (many checks are present); DH-GEX server uses fixed predefined groups, not dynamic safe-prime generation.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/keys.go`
- **Purpose:** Public/private key parsing, marshaling, verification, signer wrappers, authorized_keys/known_hosts helpers.
- **Important symbols:** `PublicKey`, `Signer`, `AlgorithmSigner`, `MultiAlgorithmSigner`, `ParsePublicKey`, `NewSignerFromKey`, `ParsePrivateKey*`, key-type parsers/verifiers, OpenSSH private key encode/decode.
- **Dependencies:** `certs.go` (`parseCert`), `common.go` (`hashFunc`, algo helpers), `messages.go` marshalling utils.
- **Integration role:** Cryptographic identity layer used by auth, cert verification, handshake host signatures.
- **Risks:** Legacy/insecure algos still parseable for compatibility; handling of diverse key encodings is complex; passphrase parsing can fail ambiguously with malformed DER/encrypted PEM edge cases.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/mac.go`
- **Purpose:** MAC algorithm registry and constructors, including EtM flags and truncated HMAC variant.
- **Important symbols:** `macMode`, `macModes`, `truncatingMAC`, init-time FIPS filtering.
- **Dependencies:** `cipher.go` packet ciphers consume `macModes`; `common.go` default MAC lists.
- **Integration role:** Supplies integrity primitives for non-AEAD cipher suites.
- **Risks:** `hmac-sha1-96` and SHA1 entries are compatibility-only and weak; algorithm availability changes under FIPS mode.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/messages.go`
- **Purpose:** SSH message IDs, wire struct definitions, reflection-based marshal/unmarshal, low-level parse helpers, dynamic decode dispatch.
- **Important symbols:** message constants (`msg*`), `Marshal`, `Unmarshal`, `decode`, `parseString`, `parseInt`, `marshalInt`.
- **Dependencies:** Used across virtually all protocol files (`handshake`, `mux`, `auth`, `kex`, `channel`).
- **Integration role:** Serialization spine of the entire SSH protocol implementation.
- **Risks:** Reflection-based codec is sensitive to struct/tag correctness; malformed/truncated packets surface as parse/short-read errors; unsupported field kinds in marshal paths panic.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/mlkem.go`
- **Purpose:** Hybrid post-quantum KEX (`mlkem768x25519-sha256`) client/server implementation.
- **Important symbols:** `mlkem768WithCurve25519sha256`, hybrid key construction, encapsulate/decapsulate flow, shared secret hash-combine.
- **Dependencies:** `crypto/mlkem`, `curve25519`, `kex` interfaces and `messages`.
- **Integration role:** New KEX option in `kexAlgoMap`/defaults (subject to mode/runtime support), strengthening forward security posture against quantum risk.
- **Risks:** Strict ciphertext/public-value length checks; compatibility depends on peer and Go runtime support for `crypto/mlkem`; hybrid concatenation/hash logic must remain byte-exact.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/mux.go`
- **Purpose:** SSH connection protocol multiplexer routing packets to channels/global request handlers.
- **Important symbols:** `mux`, `chanList`, `loop`, `onePacket`, `handleChannelOpen`, `SendRequest`, `OpenChannel`.
- **Dependencies:** `channel.go`, `messages.go`, underlying `packetConn` (handshake transport).
- **Integration role:** Runtime dispatcher after encryption/authentication, enabling many logical channels over one transport.
- **Risks:** Consumers must service `incomingChannels`/`incomingRequests` to prevent backpressure; unknown-channel handling is protocol-sensitive; graceful shutdown relies on coordinated channel closure and `Wait()` error propagation.

