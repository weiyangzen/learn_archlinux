# Research: sources/virtualization-containers/qemu/crypto/akcipher-gcrypt.c.inc

Source group: `group-036152-08093fddd767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/crypto/aes.c`
- **Purpose**: Software AES core (OpenSSL-derived Rijndael implementation) used by QEMU for key schedule, single-block encrypt/decrypt, and helper round transforms used by generic/target AES paths.
- **Important symbols/config**
  - Tables: `AES_sbox`, `AES_isbox`, `AES_Te0..Te4`, `AES_Td0..Td4`, `AES_mc_rot`, `AES_imc_rot`, `rcon`.
  - Macros: `GETU32`, `PUTU32`, `AES_SH`, `AES_ISH`, `FULL_UNROLL` (disabled here).
  - Round helpers with endianness/reverse variants: `aesenc_*_gen/genrev`, `aesdec_*_gen/genrev`.
  - Public API: `AES_set_encrypt_key`, `AES_set_decrypt_key`, `AES_encrypt`, `AES_decrypt`.
- **Dependencies**: `qemu/bswap.h`, `qemu/bitops.h`, `crypto/aes.h`, `crypto/aes-round.h`, host endianness macros.
- **Integration role**: Baseline software fallback and shared AES primitive provider for crypto/block code and possible CPU emulation helpers.
- **Risks**
  - Table-based AES is typically not constant-time; side-channel concerns if used with attacker-observable timing/cache.
  - Endianness/reversed-state code paths are subtle (`swap`, `bswap32`, `HOST_BIG_ENDIAN`), easy to regress.
  - Large duplicated round logic (`FULL_UNROLL` branches) increases maintenance/test burden.
- **Study notes**
  - Track equivalence between `{gen, genrev}` helpers and ISA semantics.
  - Verify known-answer tests across LE/BE and 128/192/256-bit keys.
  - Check where `AES_ASM` substitutes this code in builds.

---

### FILE: `sources/virtualization-containers/qemu/crypto/afalg.c`
- **Purpose**: Common AF_ALG socket lifecycle helpers (bind/accept/free) for kernel crypto offload backends.
- **Important symbols/config**
  - `qcrypto_afalg_build_saddr`, `qcrypto_afalg_socket_bind`.
  - Public alloc/free: `qcrypto_afalg_comm_alloc`, `qcrypto_afalg_comm_free`.
  - Limits enforced via `SALG_TYPE_LEN_MAX`, `SALG_NAME_LEN_MAX`.
- **Dependencies**: Linux AF_ALG (`struct sockaddr_alg`), QEMU socket wrappers, QAPI error handling, GLib allocators.
- **Integration role**: Shared infra used by AF_ALG cipher/hash implementations.
- **Risks**
  - Linux-specific feature; unavailable on non-Linux.
  - Resource handling depends on correct `opfd/tfmfd/msg` state initialization.
- **Study notes**
  - Confirm error paths always close partially-opened fds.
  - Check callers populate `msg/cmsg` safely before use.

---

### FILE: `sources/virtualization-containers/qemu/crypto/afalgpriv.h`
- **Purpose**: Private AF_ALG definitions and shared object layout.
- **Important symbols/config**
  - `QCryptoAFAlgo` struct: embeds `QCryptoCipher base`, fds, `msghdr`, `cmsghdr`.
  - Constants: `AFALG_TYPE_CIPHER`, `AFALG_TYPE_HASH`, `SOL_ALG`, length caps/macros.
- **Dependencies**: `<linux/if_alg.h>`, `crypto/cipher.h`.
- **Integration role**: Internal contract between AF_ALG common code and specific cipher/hash drivers.
- **Risks**
  - Tight coupling to Linux kernel ABI constants.
- **Study notes**
  - Keep ABI-sensitive constants in sync with kernel headers.

---

### FILE: `sources/virtualization-containers/qemu/crypto/afsplit.c`
- **Purpose**: Anti-forensic splitter/joiner used by LUKS key material handling.
- **Important symbols/config**
  - Core ops: `qcrypto_afsplit_encode`, `qcrypto_afsplit_decode`.
  - Helpers: `qcrypto_afsplit_xor`, `qcrypto_afsplit_hash` (per-chunk hash with BE counter IV).
- **Dependencies**: `crypto/hash.h` API via `qcrypto_hash_bytesv`, `crypto/random.h`.
- **Integration role**: Expands master key into stripes for LUKS keyslot storage and reconstructs on unlock.
- **Risks**
  - Correctness depends on exact stripe/hash procedure compatibility with cryptsetup.
  - Large `blocklen/stripes` can be expensive.
- **Study notes**
  - Validate against cryptsetup vectors.
  - Confirm hash digest/block partitioning edge case (`finallen`) behavior.

---

### FILE: `sources/virtualization-containers/qemu/crypto/akcipher-gcrypt.c.inc`
- **Purpose**: Libgcrypt-backed asymmetric cipher implementation (RSA encrypt/decrypt/sign/verify).
- **Important symbols/config**
  - Object: `QCryptoGcryptRSA` (`padding_alg`, `hash_alg`, `gcry_sexp_t key`).
  - Factory: `qcrypto_akcipher_new` dispatches RSA.
  - Key parsing/build: `qcrypto_gcrypt_parse_rsa_private_key/public_key`.
  - Ops: `qcrypto_gcrypt_rsa_encrypt/decrypt/sign/verify`.
  - Capability gate: `qcrypto_akcipher_supports`.
- **Dependencies**: libgcrypt S-expression/MPI APIs, RSA key parser (`rsakey.h`), QAPI enums.
- **Integration role**: One selectable backend behind generic `crypto/akcipher.c` (when `CONFIG_GCRYPT`).
- **Risks**
  - Backend-specific behavior for RAW padding (manual left-zero padding).
  - Compatibility differences vs other backends (output formatting/length).
- **Study notes**
  - Compare return lengths and padding semantics against nettle backend.
  - Review digest-vs-message expectations for PKCS#1 signing inputs.

---

### FILE: `sources/virtualization-containers/qemu/crypto/akcipher-nettle.c.inc`
- **Purpose**: Nettle/Hogweed-backed RSA implementation for akcipher API.
- **Important symbols/config**
  - Object: `QCryptoNettleRSA` (public/private key structs + padding/hash config).
  - Factory/dispatch: `qcrypto_akcipher_new`, `qcrypto_nettle_rsa_new`.
  - Key parse: `qcrypt_nettle_parse_rsa_private_key/public_key`.
  - Ops: `qcrypto_nettle_rsa_encrypt/decrypt/sign/verify`.
  - Support matrix: `qcrypto_akcipher_supports` (PKCS1 only; RAW unsupported).
- **Dependencies**: `<nettle/rsa.h>`, mpz helpers, QEMU random wrapper for PKCS1 encryption randomness.
- **Integration role**: Alternative akcipher backend when `CONFIG_NETTLE && CONFIG_HOGWEED`.
- **Risks**
  - Feature mismatch vs gcrypt backend (`RAW` unsupported).
  - Digest-size assumptions delegated to caller for sign/verify digest APIs.
- **Study notes**
  - Verify caller expectations for input being digest bytes, not arbitrary payload.
  - Check compatibility with kernel crypto selftests mentioned in comments (zero CRT parts).

---

### FILE: `sources/virtualization-containers/qemu/crypto/akcipher.c`
- **Purpose**: Backend-agnostic asymmetric crypto front-end and thin dispatch layer.
- **Important symbols/config**
  - Compile-time backend include selection (`CONFIG_GCRYPT` vs `CONFIG_NETTLE`).
  - API wrappers: `qcrypto_akcipher_{encrypt,decrypt,sign,verify}`, max-len getters, `free`.
  - Export helper: `qcrypto_akcipher_export_p8info` (RSA).
- **Dependencies**: backend `.inc` file, `rsakey.h`, `der.h`.
- **Integration role**: Stable API boundary used by higher-level users (e.g., crypto device paths).
- **Risks**
  - Build-time backend differences leak into runtime behavior.
- **Study notes**
  - Cross-backend behavior tests are important (lengths/errors/padding support).

---

### FILE: `sources/virtualization-containers/qemu/crypto/akcipherpriv.h`
- **Purpose**: Private akcipher object and vtable definitions.
- **Important symbols/config**
  - `QCryptoAkCipher` fields: algo/type/max lengths/driver.
  - `QCryptoAkCipherDriver` function pointers for encrypt/decrypt/sign/verify/free.
- **Dependencies**: QAPI crypto enums/types.
- **Integration role**: Internal ABI between generic API and backend implementations.
- **Risks**
  - Function pointer signature mismatch bugs can be subtle.
- **Study notes**
  - Keep backend implementations aligned with this contract (buffer semantics, lengths, errors).

---

### FILE: `sources/virtualization-containers/qemu/crypto/block-luks-priv.h`
- **Purpose**: LUKS1 on-disk format constants and in-memory header/keyslot structures.
- **Important symbols/config**
  - Spec constants: header lengths, salts, digest, slot counts, stripes, magic/version.
  - Structs: `QCryptoBlockLUKSHeader`, `QCryptoBlockLUKSKeySlot`.
  - Endian conversion APIs: `qcrypto_block_luks_to_disk_endian`, `...from_disk_endian`.
- **Dependencies**: hash/pbkdf/afsplit/random/uuid/bitmap infra, `block-luks.h`.
- **Integration role**: Shared schema for LUKS implementation file.
- **Risks**
  - On-disk format compatibility is strict; struct size/endianness mistakes are catastrophic.
- **Study notes**
  - Keep `QEMU_BUILD_BUG_ON` checks (in `.c`) in sync with this layout.

---

### FILE: `sources/virtualization-containers/qemu/crypto/block-luks.c`
- **Purpose**: Full LUKS1 block encryption driver: open/create/amend/info/encrypt/decrypt.
- **Important symbols/config**
  - Driver object: `qcrypto_block_driver_luks`.
  - Header lifecycle: load/store/check/parse + endian conversions.
  - Key management: `qcrypto_block_luks_store_key/load_key/find_key/erase_key`.
  - Create/open flows: PBKDF iteration calibration, AF split/merge, cipher+IVGen setup.
  - Amendment flows: add keyslot / erase keyslot(s), safety checks.
  - Supports detached headers and ESSIV quirk handling (`qcrypto_block_luks_essiv_cipher`).
- **Dependencies**
  - Core crypto: cipher, ivgen, pbkdf2, hash, random, afsplit.
  - Utilities: ranges, bitmap, UUID, QAPI enum parsing.
- **Integration role**: Modern supported encrypted block format implementation in QEMU crypto layer.
- **Risks**
  - Complex state transitions (header + key material writes) can leave partial updates on failure.
  - Security-sensitive operations rely on correct zeroization and iteration counting.
  - Compatibility quirks (dm-crypt ESSIV key-size behavior) must stay exact.
- **Study notes**
  - Focus tests on: keyslot overlap validation, detached header paths, amend safety constraints, power-fail/error injection during keyslot updates.
  - Inspect where secret strings and key buffers are wiped/freed.

---

### FILE: `sources/virtualization-containers/qemu/crypto/block-luks.h`
- **Purpose**: Public declaration of the LUKS block driver symbol.
- **Important symbols/config**: `extern const QCryptoBlockDriver qcrypto_block_driver_luks;`
- **Dependencies**: `blockpriv.h`.
- **Integration role**: Hook point for block driver registry.
- **Risks**: Minimal; header coupling only.
- **Study notes**: None beyond include dependency sanity.

---

### FILE: `sources/virtualization-containers/qemu/crypto/block-qcow.c`
- **Purpose**: Legacy QCOW/QCOW2 AES-CBC encryption driver (explicitly marked broken-by-design; compatibility/decryption aid).
- **Important symbols/config**
  - Driver: `qcrypto_block_driver_qcow`.
  - Init/open/create paths derive 16-byte key from UTF-8 secret by truncation/zero-pad.
  - Fixed mode: AES-128-CBC with `plain64` IV generator; sector size 512.
- **Dependencies**: `crypto/secret.h`, generic block helper encrypt/decrypt.
- **Integration role**: Backward compatibility for old qcow encryption, not recommended for new use.
- **Risks**
  - Insecure by design (documented in file).
  - Weak key derivation (direct password bytes, no KDF).
- **Study notes**
  - Ensure UI/docs keep discouraging new usage.
  - Keep path only for migration/data extraction workflows.

---

### FILE: `sources/virtualization-containers/qemu/crypto/block-qcow.h`
- **Purpose**: Public declaration of qcow crypto driver symbol.
- **Important symbols/config**: `extern const QCryptoBlockDriver qcrypto_block_driver_qcow;`
- **Dependencies**: `blockpriv.h`.
- **Integration role**: Driver registration support.
- **Risks**: Minimal.
- **Study notes**: None.

---

### FILE: `sources/virtualization-containers/qemu/crypto/block.c`
- **Purpose**: Core block-crypto framework: driver registry, open/create/amend/info, cipher pool, sector-wise enc/dec helpers.
- **Important symbols/config**
  - Driver table by format (`QCOW`, `LUKS`).
  - `qcrypto_block_open/create/free` lifecycle.
  - Thread-aware cipher caching: `qcrypto_block_pop_cipher/push_cipher` with mutex.
  - Core worker: `do_qcrypto_block_cipher_encdec` (IV per sector, offset-based).
  - Payload offset calculator via fake create.
- **Dependencies**: `blockpriv.h`, format drivers, QEMU mutex/lock guards.
- **Integration role**: Central orchestrator all block encryption formats use.
- **Risks**
  - Concurrency correctness around shared IV generator and cipher pool is critical.
  - Any misalignment assumptions (`QEMU_IS_ALIGNED`) can break caller expectations.
- **Study notes**
  - Verify multithreaded I/O behavior under contention and frequent cipher allocations.
  - Check error unwinding does not leak ciphers/keys.

---

### FILE: `sources/virtualization-containers/qemu/crypto/blockpriv.h`
- **Purpose**: Private block-crypto structures and driver interface definitions.
- **Important symbols/config**
  - `QCryptoBlock` state: driver/opaque, cipher params, free cipher pool, ivgen, mutex, payload metadata.
  - `QCryptoBlockDriver` vtable: open/create/amend/get_info/cleanup/encrypt/decrypt/has_format.
  - Helper prototypes for block and raw cipher helpers.
- **Dependencies**: `crypto/block.h`, QEMU threading.
- **Integration role**: Internal contract for all block format drivers and framework code.
- **Risks**
  - Contract drift between implementations and vtable signatures.
- **Study notes**
  - Keep helper semantics (offset/sector units) documented and consistent.

---

### FILE: `sources/virtualization-containers/qemu/crypto/cipher-afalg.c`
- **Purpose**: AF_ALG-backed symmetric cipher implementation.
- **Important symbols/config**
  - Name mapping: `qcrypto_afalg_cipher_format_name` -> `"mode(alg)"`.
  - Context creation: `qcrypto_afalg_cipher_ctx_new` (AF_ALG bind, `ALG_SET_KEY`, control-message setup).
  - IV API: `qcrypto_afalg_cipher_setiv`.
  - Operation core: `qcrypto_afalg_cipher_op` using `sendmsg` + `read`.
  - Driver vtable: encrypt/decrypt/setiv/free.
- **Dependencies**: AF_ALG common layer (`QCryptoAFAlgo`), Linux socket/control-msg APIs.
- **Integration role**: Optional kernel-offload backend beneath QEMU cipher API.
- **Risks**
  - Partial/chunked `sendmsg/read` loop correctness and performance sensitivity.
  - Correct `msg_controllen`/cmsg sequencing is fragile.
- **Study notes**
  - Validate behavior across cipher modes needing IV vs not.
  - Benchmark overhead vs userspace backends for small I/O sizes.

---

### FILE: `sources/virtualization-containers/qemu/crypto/cipher-gcrypt.c.inc`
- **Purpose**: libgcrypt symmetric cipher backend implementation.
- **Important symbols/config**
  - Mapping helpers: `qcrypto_cipher_alg_to_gcry_alg`, `...mode_to_gcry_mode`.
  - Support probe: `qcrypto_cipher_supports`.
  - Context: `QCryptoCipherGcrypt`.
  - Ops: encrypt/decrypt/setiv (CTR uses `setctr`).
  - Factory: `qcrypto_cipher_ctx_new` with key-length validation.
- **Dependencies**: libgcrypt cipher APIs.
- **Integration role**: Primary userspace cipher backend when gcrypt is configured.
- **Risks**
  - Backend-mode mapping must stay aligned with QEMU enum semantics.
  - Block-size multiple checks reject unsupported lengths; callers must pre-split.
- **Study notes**
  - Confirm CTR IV/counter semantics match other backends for interoperability tests.

---

### FILE: `sources/virtualization-containers/qemu/crypto/cipher-gnutls.c.inc`
- **Purpose**: GnuTLS symmetric cipher backend implementation.
- **Important symbols/config**
  - Support matrix (`qcrypto_cipher_supports`) narrower than gcrypt (no CTR here).
  - Context: `QCryptoCipherGnutls`; ECB emulated inefficiently via CBC re-init per block.
  - Ops: encrypt/decrypt/setiv; default zero IV initialization for non-ECB.
  - Factory: `qcrypto_cipher_ctx_new` maps QEMU alg/mode to `gnutls_cipher_algorithm_t`.
- **Dependencies**: `gnutls/crypto.h`.
- **Integration role**: Alternative backend in builds using GnuTLS crypto path.
- **Risks**
  - ECB emulation is correctness-focused but costly; performance pitfalls.
  - Feature asymmetry across backends can alter availability.
- **Study notes**
  - Compare cipher behavior and error surfaces vs gcrypt for same workloads.
  - Track limitations (mode/algorithm support) in higher-level capability checks.

