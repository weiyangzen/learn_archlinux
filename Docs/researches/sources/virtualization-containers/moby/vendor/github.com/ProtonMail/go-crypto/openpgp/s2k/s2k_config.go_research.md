# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/s2k/s2k_config.go

Source group: `group-032952-afe7e969c249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/s2k/s2k.go`
- **Purpose**: Core OpenPGP S2K implementation for deriving keys from passphrases, including RFC 4880 modes (`Simple`, `Salted`, `IteratedSalted`) plus Argon2 mode from crypto-refresh/RFC9580-era spec.
- **Important symbols/config**
  - `Mode` constants: `0,1,3,4,101` (`GnuS2K` used for GNU dummy private-key marker).
  - `Params`: canonical parsed/serialized S2K descriptor (`mode`, `hashId`, `saltBytes`, count/Argon2 params).
  - KDF functions: `Simple`, `Salted`, `Iterated`, `Argon2`.
  - Encoding helpers: `encodeCount/decodeCount` (iterated count), `encodeMemory/decodeMemory` (Argon2 memory exponent).
  - Flow APIs: `Generate`, `Parse`, `ParseIntoParams`, `(*Params).Function`, `(*Params).Serialize`, top-level `Serialize`.
  - Validation: `validateArgon2Params` enforces nonzero `passes/parallelism` and memory bounds.
- **Dependencies**
  - `github.com/ProtonMail/go-crypto/openpgp/internal/algorithm`: hash-ID mapping.
  - `github.com/ProtonMail/go-crypto/openpgp/errors`: structured/unsupported/dummy-key errors.
  - `golang.org/x/crypto/argon2`: Argon2id derivation.
  - Standard `crypto`, `hash`, `io`, `strconv`.
- **Integration role**
  - Bridges wire-format S2K descriptors in OpenPGP packets and executable KDF closures used to derive symmetric keys for encrypted private key material/passphrase-protected data.
  - `Generate` enforces safer defaults: iterated-salted unless explicitly Argon2, and only allows plain salted for high-entropy passphrases.
- **Risks / gotchas**
  - `encodeCount` comment says `1024..65011712` but code enforces `65536..65011712`; comment/spec drift risk.
  - `Generate` mutates caller config (`c.S2KMode = IteratedSaltedS2K`) in fallback path; side-effect may surprise callers.
  - Argon2 parameter uses exponent encoding; misconfigured values can sharply change memory usage.
- **Study notes**
  - Read `Function()` + `ParseIntoParams()` together to understand parse→validate→derive path.
  - GNU S2K mode is intentionally treated as dummy-key indicator, not a normal KDF.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/s2k/s2k_cache.go`
- **Purpose**: Cache derived keys for repeated use of same passphrase + identical S2K params.
- **Important symbols/config**
  - `type Cache map[Params][]byte`.
  - `GetOrComputeDerivedKey(passphrase, params, expectedKeySize)`.
- **Dependencies**
  - Relies on `Params.Function()` from `s2k.go` for actual derivation.
- **Integration role**
  - Performance optimization layer for repeated packet/key operations under same KDF settings.
- **Risks / gotchas**
  - **Likely bug**: on cache miss, it stores `(*c)[*params] = key` instead of `derivedKey`; this writes old/nil value and defeats caching.
  - Map key is full `Params` value; any param variation (count/salt/memory exponent) causes misses by design.
- **Study notes**
  - Verify call sites initialize cache map before use (`make(Cache)`), otherwise nil-map write panic.
  - Fixing the assignment bug is high-value and low-risk.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/s2k/s2k_config.go`
- **Purpose**: User-facing/default configuration layer for selecting S2K mode and tuning iteration/Argon2 parameters.
- **Important symbols/config**
  - `Config`: `S2KMode`, `Hash`, `Argon2Config`, `S2KCount`, `PassphraseIsHighEntropy`.
  - `Argon2Config`: `NumberOfPasses`, `DegreeOfParallelism`, `Memory` (KiB).
  - Defaulting helpers: `Mode`, `hash`, `Argon2`, `EncodedCount`, `Passes`, `Parallelism`, `EncodedMemory`.
- **Dependencies**
  - Uses `crypto.Hash` enum and local encoders `encodeCount`/`encodeMemory`.
- **Integration role**
  - Normalizes caller input into valid on-wire encoded values consumed by `Generate` in `s2k.go`.
  - Encodes policy defaults: SHA-256, iterated-salted mode, count byte `224` (~16,777,216), Argon2 defaults (passes 3, parallelism 4, memory exp 16).
- **Risks / gotchas**
  - Compatibility tradeoff: Argon2 strongest but may fail with older OpenPGP stacks.
  - `PassphraseIsHighEntropy` gate is security-critical; wrong setting can allow weaker salted mode for human passwords.
  - Memory is clamped and exponent-encoded, so effective memory may be higher than requested.
- **Study notes**
  - This file is policy/default logic; cryptographic mechanics remain in `s2k.go`.
  - `EncodedCount` and `EncodedMemory` are the key translation points between intuitive config and protocol fields.

