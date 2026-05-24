# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/client_auth.go

Source group: `group-028082-260e3d20fca2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/buffer.go`
- **Purpose:** Lock/condition-backed linked-list byte buffer for producer/consumer exchange between SSH internals.
- **Key symbols:** `buffer` (`head`, `tail`, `closed`, embedded `*sync.Cond`), `element`, `newBuffer`, `write`, `eof`, `Read`.
- **Dependencies:** `sync.Cond` for blocking/wakeup, `io.EOF` signaling.
- **Integration role:** Used by channel read paths to decouple packet arrival from application reads.
- **Risks/study notes:** Unlimited logical growth (no internal backpressure); correctness depends on callers honoring “do not mutate after write”; careful EOF behavior (returns buffered data before EOF).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/certs.go`
- **Purpose:** OpenSSH certificate model, parsing/marshaling, signing, and verification (`CertChecker`).
- **Key symbols:** cert algo constants, `Certificate`, `Signature`, `parseCert`, `SignCert`, `CheckCert`, `CheckHostKey`, `Authenticate`, `certKeyAlgoNames`, `underlyingAlgo`.
- **Dependencies:** `keys.go` key parsing/verify interfaces, `common.go` algo mapping helpers, time/network libs.
- **Integration role:** Bridges cert auth into client host-key verification and server user-auth flows.
- **Risks/study notes:** `Type()` panics for unknown key type; strict lexical ordering for options; authority must not be a cert key; callback misconfiguration (`IsHostAuthority`/`IsUserAuthority`) can silently weaken trust policy.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/channel.go`
- **Purpose:** SSH channel abstraction and implementation with flow control, multiplexed requests, stderr extended stream.
- **Key symbols:** `Channel`, `NewChannel`, `Request`, `channel` struct, `WriteExtended`, `handleData`, `adjustWindow`, `SendRequest`, `Accept`/`Reject`.
- **Dependencies:** `buffer` + `window` (`common.go`), message types (`messages.go`), `mux`.
- **Integration role:** Core per-stream transport above packet mux, used by sessions/forwarding.
- **Risks/study notes:** Must service request channels to avoid hangs; `sentRequestMu` enforces one outstanding want-reply request; window/accounting bugs would cause stalls or protocol errors; close/EOF ordering is subtle.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/cipher.go`
- **Purpose:** Packet encryption/decryption implementations for SSH transport (CTR+MAC, EtM, GCM, CBC, chacha20-poly1305).
- **Key symbols:** `cipherModes`, `streamPacketCipher`, `gcmCipher`, `cbcCipher`, `chacha20Poly1305Cipher`, `maxPacket`, init-time FIPS filtering.
- **Dependencies:** Go crypto primitives, `macModes` (`mac.go`), negotiated `DirectionAlgorithms`.
- **Integration role:** Bound into transport after KEX; enforces framing, padding, MAC/tag verification.
- **Risks/study notes:** CBC retained but insecure (disabled by default); RC4/CBC are legacy/insecure; packet size checks defend memory/protocol abuse; EtM vs non-EtM logic is easy to misread and security-sensitive.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/client.go`
- **Purpose:** High-level SSH client construction, dialing, session open, host key callback plumbing, channel-open dispatch.
- **Key symbols:** `Client`, `NewClientConn`, `clientHandshake`, `verifyHostKeySignature`, `HandleChannelOpen`, `Dial`, `ClientConfig`.
- **Dependencies:** `handshakeTransport`, `mux`, auth and key verification helpers.
- **Integration role:** Entry point for consumers; wires network conn -> handshake -> mux -> channel/session APIs.
- **Risks/study notes:** `HostKeyCallback` is mandatory; insecure callback helper exists (`InsecureIgnoreHostKey`); duplicate `HandleChannelOpen` registrations return `nil`.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/client_auth.go`
- **Purpose:** Client-side RFC 4252 auth orchestration (`none`, password, publickey, keyboard-interactive, GSSAPI-with-MIC, retry wrapper).
- **Key symbols:** `AuthMethod`, `clientAuthenticate`, `pickSignatureAlgorithm`, `validateKey`, `confirmKeyAck`, `handleAuthResponse`, `RetryableAuthMethod`.
- **Dependencies:** transport packet I/O, algorithm helpers (`common.go`/`certs.go`), signer interfaces (`keys.go`).
- **Integration role:** Final phase of client handshake before normal channel use.
- **Risks/study notes:** Method ordering and fallback logic can hide server quirks; `server-sig-algs` interoperability handling (notably RSA cert edge case) is complex; incorrect callback behavior can dead-end auth UX.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/common.go`
- **Purpose:** Shared constants, algorithm sets/defaults, negotiation utilities, config defaults, window flow-control primitive.
- **Key symbols:** cipher/kex/mac constants, `SupportedAlgorithms`, `InsecureAlgorithms`, `findCommon`, `AlgorithmNegotiationError`, `Config.SetDefaults`, `window`.
- **Dependencies:** `cipherModes`/`macModes`/`kexAlgoMap` initialization; FIPS mode filtering.
- **Integration role:** Central policy/config layer used by handshake, auth, key handling, channels.
- **Risks/study notes:** Unsupported configured algos are silently dropped; default lists include insecure compatibility entries in some paths; window overflow/closure handling is critical for channel liveness.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/connection.go`
- **Purpose:** Core connection interfaces and metadata types shared by client/server, plus thin concrete `connection`/`sshConn`.
- **Key symbols:** `Conn`, `ConnMetadata`, `AlgorithmsConnMetadata`, `OpenChannelError`, `DiscardRequests`, `sshConn` getters.
- **Dependencies:** `mux` for protocol behavior; `NegotiatedAlgorithms` from `common.go`.
- **Integration role:** Stable abstraction boundary for higher-level client/server APIs.
- **Risks/study notes:** `DiscardRequests` rejects all want-reply requests (safe default, but may hide needed control-plane handling).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/doc.go`
- **Purpose:** Package-level documentation and protocol references.
- **Key symbols/config:** Explicit references to OpenSSH PROTOCOL docs, SSH-CERTS draft, FIPS 140-3 behavior statement.
- **Dependencies:** None (doc only).
- **Integration role:** Defines expectations: API stability caveat and FIPS behavior constraints.
- **Risks/study notes:** Important for compliance posture; clarifies that supported/negotiated algorithms can vary by Go/FIPS module version.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/handshake.go`
- **Purpose:** Thread-safe handshake/rekey state machine around packet transport.
- **Key symbols:** `handshakeTransport`, `readLoop`, `kexLoop`, `sendKexInit`, `enterKeyExchange`, strict-KEX constants, thresholds, pending packet queue.
- **Dependencies:** `kex.go`, `common.go` negotiation, host key verification (`client.go`), packet conn/ciphers.
- **Integration role:** Converts raw transport into authenticated encrypted session with periodic rekey.
- **Risks/study notes:** Concurrency-heavy; pending queue caps memory during KEX (`maxPendingPackets`); strict KEX mode impacts message tolerance; wrong sequencing can deadlock writers/readers.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/kex.go`
- **Purpose:** Implements key exchange algorithms (DH groups, ECDH, Curve25519, DH-GEX) and KEX registry.
- **Key symbols:** `kexAlgorithm`, `kexResult`, `kexAlgoMap`, `dhGroup`, `ecdh`, `curve25519sha256`, `dhGEXSHA`.
- **Dependencies:** crypto math/primitives, handshake magics, signer interfaces.
- **Integration role:** Produces shared secret/session hash and host-key signature material consumed by handshake transport.
- **Risks/study notes:** Bounds checks on DH/ECDH peer values are security-critical; DH-GEX uses fixed Oakley groups based on requested size; FIPS mode prunes map/defaults.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/keys.go`
- **Purpose:** Public/private key parsing, marshaling, verification, signer adaptation, fingerprinting, OpenSSH key format support.
- **Key symbols:** `PublicKey`, `Signer`, `AlgorithmSigner`, `MultiAlgorithmSigner`, `ParsePublicKey`, `ParseAuthorizedKey`, `ParseKnownHosts`, `NewSignerFromKey`, `ParseRawPrivateKey*`, OpenSSH private-key marshal/parse helpers.
- **Dependencies:** `certs.go` cert parsing/signature mapping, `common.go` hash/algo helpers, `messages.go` marshal/unmarshal, bcrypt PBKDF.
- **Integration role:** Foundation for host keys, client auth keys, cert keys, and key file interoperability.
- **Risks/study notes:** Broad parser surface (PEM/OpenSSH/known_hosts) is input-sensitive; some insecure algos retained for compatibility; careful distinction between key format vs signature algorithm avoids subtle protocol bugs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/mac.go`
- **Purpose:** MAC algorithm registry and constructors, including EtM metadata.
- **Key symbols:** `macMode`, `macModes`, `truncatingMAC`, init-time FIPS filtering.
- **Dependencies:** HMAC/SHA families and `common.go` defaults.
- **Integration role:** Consumed by packet ciphers for integrity/authentication in non-AEAD modes.
- **Risks/study notes:** SHA1/96-bit truncation kept only outside FIPS for compatibility; algorithm availability mutates with runtime FIPS mode.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/messages.go`
- **Purpose:** SSH wire message constants, structs, generic reflection-based marshal/unmarshal, packet decoding helpers.
- **Key symbols:** message IDs, `Unmarshal`, `Marshal`, `decode`, parse/marshal primitives (`parseString`, `parseInt`, etc.).
- **Dependencies:** reflection, big ints; used by nearly every subsystem.
- **Integration role:** Serialization backbone across handshake/auth/channel/mux paths.
- **Risks/study notes:** Reflection-based codec trades performance for flexibility; strict type-tag validation prevents cross-message confusion; malformed input must be handled carefully (`errShortRead`, `parseError`).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/mlkem.go`
- **Purpose:** Hybrid post-quantum KEX `mlkem768x25519-sha256`.
- **Key symbols:** `mlkem768WithCurve25519sha256` client/server methods, hybrid key layout, secret combiner (`SHA-256(mlkemSecret || x25519Secret)`).
- **Dependencies:** `crypto/mlkem`, `curve25519`, shared KEX structs from `kex.go`.
- **Integration role:** Registered in `kexAlgoMap` and preferred in defaults (subject to FIPS/runtime support notes).
- **Risks/study notes:** Strict ciphertext/public-value length checks are essential; draft-based algorithm identifier implies evolving interop/spec maturity considerations.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/mux.go`
- **Purpose:** SSH connection protocol multiplexer: routes packets to channels, global requests, and control messages.
- **Key symbols:** `mux`, `chanList`, `loop`, `onePacket`, `OpenChannel`, `SendRequest`, `handleChannelOpen`, `handleUnknownChannelPacket`.
- **Dependencies:** `channel.go` channel objects, `messages.go` codecs, underlying `packetConn`.
- **Integration role:** Core dispatcher between transport and logical channels/requests.
- **Risks/study notes:** Backpressure depends on buffered chans (`chanSize`); unknown-channel handling follows RFC failure semantics for requests; shutdown path closes all channel/request pipes, so consumers must handle closure cleanly.

