# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/halfconn/ciphersuite.go

Source group: `group-033448-396874f84bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/halfconn/ciphersuite.go`

- **Purpose**: Defines the ciphersuite abstraction used by half-connection logic to derive key/nonce material and construct AEAD encrypt/decrypt primitives.
- **Important symbols/config**:
  - `type ciphersuite interface`: contract for `keySize`, `nonceSize`, `trafficSecretSize`, `hashFunction`, `aeadCrypter`.
  - `newCiphersuite(...)`: maps protobuf enum (`s2apb.Ciphersuite_*`) to concrete implementations.
  - Concrete suite types:
    - `aesgcm128sha256`
    - `aesgcm256sha384`
    - `chachapolysha256`
- **Dependencies**:
  - `s2apb` (ciphersuite enum source).
  - `aeadcrypter` (key-size constants + AEAD constructors).
  - `crypto/sha256`, `crypto/sha512` (HKDF hash selection).
- **Integration role**: Acts as the suite-specific policy layer for `halfconn.New` and key update/derivation paths in `halfconn.go`.
- **Risks / caveats**:
  - Unsupported enum returns hard error.
  - Adding a new suite requires updates here plus compatible constants/constructors in `aeadcrypter`.
- **Study notes**:
  - Hash choice here directly controls HKDF expansion behavior throughout key schedule.
  - `trafficSecretSize()` enforces expected secret length before connection starts.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/halfconn/counter.go`

- **Purpose**: Provides sequence-number state management for TLS record nonces.
- **Important symbols/config**:
  - `counter{val uint64, hasOverflowed bool}`
  - `value()` returns error once overflow occurred.
  - `increment()` wraps detection (`val == 0` after increment means overflow).
  - `reset()` sets back to `0`, clears overflow flag.
- **Dependencies**: only stdlib `errors`.
- **Integration role**: Used by `S2AHalfConnection` to allocate per-record sequence numbers and stop operation after wraparound.
- **Risks / caveats**:
  - Not thread-safe alone; caller must synchronize (done in `halfconn` via mutex).
  - Overflow is terminal until reset; this is intentional safety behavior.
- **Study notes**:
  - Design allows using `2^64-1` once, then failing all later `value()` calls.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/halfconn/expander.go`

- **Purpose**: Encapsulates HKDF-Expand so halfconn can derive key/nonce/next traffic secret from a selected hash.
- **Important symbols/config**:
  - `type hkdfExpander interface { expand(...) }`
  - `defaultHKDFExpander{h func() hash.Hash}`
  - `newDefaultHKDFExpander(...)`
  - `expand(...)` uses `hkdf.Expand(...).Read(outBuf)`
- **Dependencies**:
  - `golang.org/x/crypto/hkdf`
  - stdlib `hash`, `fmt`
- **Integration role**: Called by `deriveSecret` in `halfconn.go` after TLS 1.3 HKDF label construction.
- **Risks / caveats**:
  - Errors are wrapped but generic; no suite-specific context unless caller adds it.
  - Short-read check is defensive; HKDF reader should normally satisfy exact length.
- **Study notes**:
  - Interface makes this path testable/mocks-friendly if injected in tests.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/halfconn/halfconn.go`

- **Purpose**: Core TLS 1.3 half-connection state machine for one direction (inbound or outbound): encrypt/decrypt, sequence tracking, nonce masking, and key updates.
- **Important symbols/config**:
  - TLS 1.3 labels: `tls13Key`, `tls13Nonce`, `tls13Update`.
  - `S2AHalfConnection` fields: ciphersuite, HKDF expander, mutex-protected `aeadCrypter`, `sequence`, `trafficSecret`, `nonce`.
  - `New(...)`: validates traffic secret length and initializes crypter/nonce from secret.
  - `Encrypt` / `Decrypt`: fetch+increment sequence, build masked nonce, call AEAD.
  - `UpdateKey()`: derives next traffic secret (`tls13 traffic upd`), refreshes key/nonce, resets sequence.
  - `deriveSecret(...)`: builds HKDF label using `cryptobyte` (length, label, empty context).
- **Dependencies**:
  - Internal: `ciphersuite.go`, `counter.go`, `expander.go`, `aeadcrypter`.
  - External: `s2apb`, `golang.org/x/crypto/cryptobyte`.
- **Integration role**: This is the operational record-protection component used by the higher-level S2A record layer for TLS 1.3 traffic.
- **Risks / caveats**:
  - `TagSize()` reads `aeadCrypter` without locking; concurrent `UpdateKey()` could cause a data race in strict race-checking contexts.
  - Error wrapping in `New` on ciphersuite creation uses enum value instead of original `err`, reducing diagnosability.
  - `maskedNonce` indexes using `aeadcrypter.NonceSize` constant, assuming suite nonce size matches that constant.
- **Study notes**:
  - Sequence increments even if AEAD operation fails (explicit behavior).
  - HKDF label includes empty context, matching stated TLS 1.3 usage for this component.
  - Mutex scope is minimal: state captured under lock, crypto operation done unlocked for throughput.

