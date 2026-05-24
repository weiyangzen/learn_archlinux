# Research: sources/virtualization-containers/qemu/include/crypto/tls-cipher-suites.h

Source group: `group-036365-98f40607012b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/crypto/aes-round.h`
- **Purpose:** Declares low-level AES round fragment APIs and dispatch helpers that choose accelerated vs generic implementations.
- **Important symbols/config:** `AESStateVec` (16-byte vector), `AESState` union view (`b/w/d/v`), inline dispatchers like `aesenc_MC(...)`, `aesdec_ISB_ISR_IMC_AK(...)`, feature flags `HAVE_AES_ACCEL`, `HOST_BIG_ENDIAN`, runtime `be`.
- **Dependencies:** `host/crypto/aes-round.h` for accel entry points/macros; fixed-size integer types and `bool`.
- **Integration role:** Core building block for cipher backends/emulation paths that need round-level AES transforms with endian-aware fallbacks.
- **Risks:** Endianness mismatch (`be` vs host) can silently produce wrong crypto output; union/vector assumptions rely on compiler behavior and alignment expectations.
- **Study notes:** Map each declared transform to AES round stages; verify where `*_gen` vs `*_genrev` are implemented and how `be` is set by callers.

## `sources/virtualization-containers/qemu/include/crypto/aes.h`
- **Purpose:** Public AES key schedule/block encrypt/decrypt API and lookup-table exports.
- **Important symbols/config:** `AES_MAXNR=14`, `AES_BLOCK_SIZE=16`, `AES_KEY { rd_key, rounds }`; symbol-renaming macros (`AES_encrypt` -> `QEMU_AES_encrypt`) to avoid OpenSSL/FreeBSD collisions.
- **Dependencies:** QEMU AES implementation units providing these symbols; consumers using 128-bit block primitives.
- **Integration role:** Shared AES primitive for QEMU crypto modules and any code requiring direct AES block ops.
- **Risks:** Namespace-avoidance macros can surprise external code if include ordering is poor; callers must pass correct key sizes via `bits`.
- **Study notes:** Track who consumes `AES_sbox/AES_Te0` etc. to understand software fast paths.

## `sources/virtualization-containers/qemu/include/crypto/afsplit.h`
- **Purpose:** API for anti-forensic split/merge (LUKS-style key striping).
- **Important symbols/config:** `qcrypto_afsplit_encode/decode(hash, blocklen, stripes, ...)`.
- **Dependencies:** `crypto/hash.h` (`QCryptoHashAlgo`) and QEMU `Error` handling.
- **Integration role:** Used by encrypted volume metadata handling (notably LUKS key material protection).
- **Risks:** Incorrect `stripes/blocklen` handling can cause data loss or unrecoverable keys; callers must preallocate exact buffer sizes.
- **Study notes:** Review LUKS references in comments plus implementation to confirm byte-ordering and failure semantics.

## `sources/virtualization-containers/qemu/include/crypto/akcipher.h`
- **Purpose:** Asymmetric crypto abstraction (encrypt/decrypt/sign/verify + key import/export).
- **Important symbols/config:** Opaque `QCryptoAkCipher`; lifecycle `new/free`; capability probe `qcrypto_akcipher_supports`; size query helpers (`max_*_len`); PKCS#8 export `qcrypto_akcipher_export_p8info`.
- **Dependencies:** `qapi/qapi-types-crypto.h` for algorithm/options enums/structs.
- **Integration role:** Backend-neutral interface for RSA/other asymmetric operations in subsystems needing signatures or key wrapping.
- **Risks:** Buffer sizing errors if `max_*` helpers ignored; API returns `int` lengths so negative error checks are mandatory.
- **Study notes:** Inspect concrete backend(s) to see supported algorithms/padding and exact `QCryptoAkCipherOptions` mapping.

## `sources/virtualization-containers/qemu/include/crypto/block.h`
- **Purpose:** High-level encrypted block-volume API (open/create/amend/probe/encrypt/decrypt/info).
- **Important symbols/config:** `QCryptoBlock`; I/O callbacks (`Read/Init/WriteFunc`); open/create flags (`NO_IO`, `DETACHED`); metadata getters (`payload_offset`, `sector_size`, `kdf_hash`).
- **Dependencies:** `crypto/cipher.h`, `crypto/ivgen.h`, qapi crypto option structs.
- **Integration role:** Glue between storage backends and cryptographic engines for LUKS-like encrypted images.
- **Risks:** Sector-alignment requirements are strict; wrong callbacks/offset semantics can corrupt payload; `NO_IO` mode yields metadata-only object (easy misuse).
- **Study notes:** Follow per-format implementations to understand header parsing, keyslot handling, and amend safety checks.

## `sources/virtualization-containers/qemu/include/crypto/cipher.h`
- **Purpose:** Unified symmetric cipher abstraction across built-in and external crypto backends.
- **Important symbols/config:** `QCryptoCipher { alg, mode, driver }`; support/key/block/IV length queries; `new/free`, `encrypt/decrypt`, `setiv`.
- **Dependencies:** `qapi/qapi-types-crypto.h` for algorithm/mode enums.
- **Integration role:** Foundational primitive used by block crypto, IV generation workflows, and other modules.
- **Risks:** `len` must match mode/block constraints; IV size mismatch is a common failure path; caller manages key material lifecycle.
- **Study notes:** Compare driver implementations for mode coverage and error behavior consistency.

## `sources/virtualization-containers/qemu/include/crypto/clmul.h`
- **Purpose:** Carry-less multiply API with optional host acceleration.
- **Important symbols/config:** Byte/word-lane helpers (`clmul_8x8_low`, `clmul_16x2_even`, etc.); `clmul_64()` inline dispatcher over `HAVE_CLMUL_ACCEL`.
- **Dependencies:** `qemu/int128.h`, `host/crypto/clmul.h`.
- **Integration role:** Supports Galois-field arithmetic used by crypto code (e.g., GHASH-like operations).
- **Risks:** Lane semantics (even/odd/packed) are easy to misuse; accel vs generic parity must be tested for bit-exact output.
- **Study notes:** Validate test vectors across all helpers and both paths (`*_accel` and `*_gen`).

## `sources/virtualization-containers/qemu/include/crypto/desrfb.h`
- **Purpose:** Minimal DES API used for VNC authentication compatibility.
- **Important symbols/config:** `deskey`, `usekey`, `des`; mode constants `EN0`, `DE1`.
- **Dependencies:** Legacy d3des implementation source.
- **Integration role:** Backward-compatible legacy crypto path, likely isolated to VNC/RFB auth flow.
- **Risks:** DES is cryptographically weak; should be strictly compatibility-only.
- **Study notes:** Confirm call sites are constrained to protocol-required legacy use and not reused elsewhere.

## `sources/virtualization-containers/qemu/include/crypto/hash.h`
- **Purpose:** Hash API supporting one-shot and incremental workflows, plus hex/base64/bytes outputs.
- **Important symbols/config:** Digest length constants; `QCryptoHash` context; `supports`, `digest_len`, `new/update/finalize_*`, and one-shot helpers (`bytes*`, `digest*`, `base64*`).
- **Dependencies:** `qapi/qapi-types-crypto.h`, `struct iovec`, QEMU error handling.
- **Integration role:** Shared primitive for PBKDF/HMAC/AFSplit/metadata fingerprinting and general integrity utilities.
- **Risks:** Output ownership rules vary by `result_len` contract; misuse can leak or overrun buffers.
- **Study notes:** Internalize finalize semantics and pointer-allocation conventions before writing callers.

## `sources/virtualization-containers/qemu/include/crypto/hmac.h`
- **Purpose:** Stateful HMAC API parallel to hash API.
- **Important symbols/config:** `QCryptoHmac` context; `supports/new/free`; bytes/digest helpers over contiguous or iovec buffers.
- **Dependencies:** `qapi/qapi-types-crypto.h`, hash algorithm enum, QEMU errors.
- **Integration role:** Message authentication primitive for protocols/storage features requiring keyed integrity.
- **Risks:** API allows deferred-finalize (`resultlen == NULL`) which is powerful but easy to misuse if state lifecycle is unclear.
- **Study notes:** Verify whether context resets after final output and how repeated invocations are expected to behave.

## `sources/virtualization-containers/qemu/include/crypto/init.h`
- **Purpose:** Global crypto subsystem initialization entry point.
- **Important symbols/config:** `int qcrypto_init(Error **errp)`.
- **Dependencies:** `qapi/error.h`.
- **Integration role:** Early setup gate for backend availability and crypto subsystem readiness.
- **Risks:** If omitted, downstream crypto calls may fail late or inconsistently.
- **Study notes:** Trace startup path(s) to confirm `qcrypto_init` ordering guarantees.

## `sources/virtualization-containers/qemu/include/crypto/ivgen.h`
- **Purpose:** IV generation framework for sector-based block encryption.
- **Important symbols/config:** `qcrypto_ivgen_new/calculate/get_* /free`; algorithm modes `PLAIN`, `PLAIN64`, `ESSIV` with differing parameter requirements.
- **Dependencies:** `crypto/cipher.h`, `crypto/hash.h`, qapi crypto enums.
- **Integration role:** Pairs with `QCryptoCipher` in encrypted block I/O to produce per-sector IVs.
- **Risks:** Choosing `PLAIN` on very large devices risks 32-bit sector truncation issues; wrong `niv` or algorithm params breaks decrypt compatibility.
- **Study notes:** Verify exact IV byte layout per algorithm and ensure callers use consistent sector-size math.

## `sources/virtualization-containers/qemu/include/crypto/pbkdf.h`
- **Purpose:** PBKDF2 key derivation interface plus iteration auto-tuning helper.
- **Important symbols/config:** `qcrypto_pbkdf2_supports`, `qcrypto_pbkdf2`, `qcrypto_pbkdf2_count_iters`.
- **Dependencies:** `crypto/hash.h` (`QCryptoHashAlgo`) and error handling.
- **Integration role:** Derives encryption keys from passphrases for storage and related crypto workflows.
- **Risks:** Security depends heavily on salt quality and iteration count; benchmark-based iteration targeting may age poorly on faster hardware.
- **Study notes:** Check backend-specific limits/performance and how iteration counts are persisted in on-disk metadata.

## `sources/virtualization-containers/qemu/include/crypto/random.h`
- **Purpose:** Cryptographically secure random byte provider and initializer.
- **Important symbols/config:** `qcrypto_random_bytes`, `qcrypto_random_init`.
- **Dependencies:** Underlying OS/backend RNG and QEMU `Error` conventions.
- **Integration role:** Feeds salts/keys/IVs and any entropy-critical crypto setup.
- **Risks:** Initialization or entropy-source failure must be treated as hard error; weak fallback would be catastrophic.
- **Study notes:** Inspect implementation for blocking behavior and platform-specific RNG source selection.

## `sources/virtualization-containers/qemu/include/crypto/secret.h`
- **Purpose:** QOM object for storing/loading sensitive secret data (plaintext or encrypted-at-rest).
- **Important symbols/config:** `TYPE_QCRYPTO_SECRET`; `QCryptoSecret` extends `QCryptoSecretCommon`; properties include direct `data` and file-backed `file`.
- **Dependencies:** `qom/object.h`, `qapi` crypto types, `crypto/secret_common.h`.
- **Integration role:** Uniform secret source for CLI/QMP-configured credentials (passwords/keys), including optional AES-256-CBC wrapping via another secret.
- **Risks:** Direct plaintext `data=` exposure in process args/logs if not encrypted; key/iv misconfiguration can make secrets unusable.
- **Study notes:** Review property parsing and load-time decryption path; confirm secure memory handling/zeroization expectations.

## `sources/virtualization-containers/qemu/include/crypto/secret_common.h`
- **Purpose:** Shared base type/API for secret providers.
- **Important symbols/config:** `QCryptoSecretCommon` fields (`rawdata/rawlen/format/keyid/iv`), virtual `load_data` method, lookup helpers returning raw/utf8/base64.
- **Dependencies:** `qom/object.h`, `qapi/qapi-types-crypto.h`.
- **Integration role:** Common abstraction layer used by multiple secret backends (`secret`, `secret_keyring`).
- **Risks:** Format conversion and decryption-chain errors can propagate into auth failures; ownership of returned buffers must be respected.
- **Study notes:** Track which subclasses implement `load_data` and when cache (`rawdata`) is refreshed.

## `sources/virtualization-containers/qemu/include/crypto/secret_keyring.h`
- **Purpose:** Secret backend integrating host keyring by serial reference.
- **Important symbols/config:** `TYPE_QCRYPTO_SECRET_KEYRING`; `QCryptoSecretKeyring` extends `QCryptoSecretCommon` with `serial`.
- **Dependencies:** QOM, qapi crypto types, `secret_common`.
- **Integration role:** Alternative secret source that avoids embedding secret bytes in command lines/files.
- **Risks:** Host keyring availability/permissions become runtime dependency; portability varies by platform support.
- **Study notes:** Check backend implementation for keyring API assumptions and failure modes.

## `sources/virtualization-containers/qemu/include/crypto/sm4.h`
- **Purpose:** SM4 constant exports and byte-wise substitution helper.
- **Important symbols/config:** `sm4_sbox[256]`, `sm4_ck[32]`, inline `sm4_subword(uint32_t)`.
- **Dependencies:** SM4 tables defined elsewhere.
- **Integration role:** Utility layer for SM4 key schedule/round logic.
- **Risks:** Endianness interpretation of word-byte extraction must match implementation conventions.
- **Study notes:** Confirm how `sm4_subword` is used in key expansion and whether any host-byte-order assumptions exist.

## `sources/virtualization-containers/qemu/include/crypto/tls-cipher-suites.h`
- **Purpose:** QOM object API for managing TLS cipher suite registry data.
- **Important symbols/config:** `TYPE_QCRYPTO_TLS_CIPHER_SUITES`; `qcrypto_tls_cipher_suites_get_data()` returns `GByteArray*` reference.
- **Dependencies:** `qom/object.h`, `crypto/tlscreds.h`.
- **Integration role:** Supplies configured cipher-suite bytes for TLS credential/session setup.
- **Risks:** Caller must manage returned reference; invalid suite config can break interoperability/security posture.
- **Study notes:** Find where object properties are parsed and translated into the byte-array format.

## `sources/virtualization-containers/qemu/include/crypto/tlscreds.h`
- **Purpose:** Abstract base API/type for TLS credentials.
- **Important symbols/config:** `QCryptoTLSCreds`/class with virtual `reload`; endpoint validation; priority string generation; DH params filename constant.
- **Dependencies:** `qapi` crypto types, QOM.
- **Integration role:** Common interface used by TLS session code regardless of credential type (x509/anon/psk).
- **Risks:** Endpoint mismatch or bad priority strings can silently weaken or break TLS policy.
- **Study notes:** Review subclass overrides for `prioritySuffix` and reload support behavior.

## `sources/virtualization-containers/qemu/include/crypto/tlscredsanon.h`
- **Purpose:** Anonymous TLS credentials type (legacy compatibility).
- **Important symbols/config:** `TYPE_QCRYPTO_TLS_CREDS_ANON`; subclass class declaration only.
- **Dependencies:** `crypto/tlscreds.h`, QOM.
- **Integration role:** Allows TLS without certificate-based authentication.
- **Risks:** Explicitly insecure against MITM and generally discouraged.
- **Study notes:** Audit call sites to ensure this mode is opt-in and clearly warned/documented.

## `sources/virtualization-containers/qemu/include/crypto/tlscredspsk.h`
- **Purpose:** TLS Pre-Shared Key credential type.
- **Important symbols/config:** `TYPE_QCRYPTO_TLS_CREDS_PSK`, PSK filename constant `keys.psk`.
- **Dependencies:** `crypto/tlscreds.h`, QOM.
- **Integration role:** Enables PSK-based TLS deployments where cert PKI is not used.
- **Risks:** PSK distribution/rotation hygiene is critical; weak operational practices undermine TLS security.
- **Study notes:** Inspect parser for PSK file format and endpoint-specific constraints.

## `sources/virtualization-containers/qemu/include/crypto/tlscredsx509.h`
- **Purpose:** X.509 TLS credential type and canonical certificate/key filename conventions.
- **Important symbols/config:** `TYPE_QCRYPTO_TLS_CREDS_X509`; constants for CA/server/client cert/key paths, indexed identity filenames, `QCRYPTO_TLS_CREDS_X509_IDENTITY_MAX`.
- **Dependencies:** `crypto/tlscreds.h`, QOM.
- **Integration role:** Primary TLS credential model for authenticated client/server sessions.
- **Risks:** File naming/placement mistakes cause startup failures; multi-identity limit (`MAX 4`) is a hard cap.
- **Study notes:** Check how `_N` identities are loaded and selected at runtime.

## `sources/virtualization-containers/qemu/include/crypto/tlssession.h`
- **Purpose:** Transport-agnostic TLS session API (handshake, encrypted I/O, shutdown, peer checks).
- **Important symbols/config:** `QCryptoTLSSession`; callback-based I/O; handshake/bye status enums; special returns `QCRYPTO_TLS_SESSION_ERR_BLOCK`, `...PREMATURE_TERMINATION`; thread-safety toggle.
- **Dependencies:** `crypto/tlscreds.h`, QEMU error and event-loop patterns.
- **Integration role:** Core runtime TLS engine wrapper used by network-facing subsystems (e.g., VNC/migration/control channels).
- **Risks:** Non-blocking state machine misuse can deadlock or spin; credentials must be checked after handshake; callback contract requires proper error propagation.
- **Study notes:** Walk through one real caller to understand event-loop integration and handshake retry logic.

## `sources/virtualization-containers/qemu/include/crypto/x509-utils.h`
- **Purpose:** Utility to compute X.509 certificate fingerprints with selectable hash algorithm.
- **Important symbols/config:** `qcrypto_get_x509_cert_fingerprint(cert,size,hash,result,resultlen,errp)`.
- **Dependencies:** `crypto/hash.h` and `QCryptoHashAlgo`.
- **Integration role:** Supports certificate inspection, logging, and trust/identity workflows.
- **Risks:** Caller-managed `result/resultlen` contract must match hash output size rules; cert blob must be valid DER/expected encoding.
- **Study notes:** Verify accepted certificate encoding and output format expectations in implementation/tests.

