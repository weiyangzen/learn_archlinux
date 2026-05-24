# Research: sources/security/gnutls/lib/accelerated/aarch64/hmac-sha-aarch64.c

Source group: `group-026634-1dc03f1ccf96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/accelerated/aarch64/Makefile.am`
- **Purpose:** Automake build recipe for the AArch64 accelerated crypto sublibrary (`libaarch64.la`) used by GnuTLS.
- **Important symbols/config:** `AM_CCASFLAGS=$(AARCH64_CCASFLAGS)` to force required ARMv8 assembler features; conditional source selection via `if MACOSX` (`macosx/*.s` vs `elf/*.s`).
- **Dependencies:** GnuTLS internal include trees (`lib`, `includes`, `gl`, optional `minitasn1`), libtool/automake.
- **Integration role:** Defines which C and assembly objects are compiled into the non-installed acceleration library.
- **Risks/study notes:** Build correctness depends on `AARCH64_CCASFLAGS` being set appropriately; platform split (Mach-O vs ELF assembly) is a common portability fault line.

### `sources/security/gnutls/lib/accelerated/aarch64/README`
- **Purpose:** Licensing provenance note for the AArch64 implementations.
- **Important symbols/config:** None.
- **Dependencies:** Refers to `../x86/license.txt` for third-party license text.
- **Integration role:** Compliance documentation for bundled/used external assembly work.
- **Risks/study notes:** Easy to miss during redistribution audits because license text is outside this directory.

### `sources/security/gnutls/lib/accelerated/aarch64/aarch64-common.c`
- **Purpose:** Runtime CPU capability detection and registration of AArch64-optimized digest/MAC/cipher backends.
- **Important symbols/config:** `_gnutls_arm_cpuid_s`; `register_aarch64_crypto()`; `GNUTLS_CPUID_OVERRIDE`; feature bits (`ARMV8_AES`, `ARMV8_PMULL`, `ARMV8_SHA*`); registration priorities (digest/mac `80`, cipher `90`).
- **Dependencies:** `getauxval`/`elf_aux_info` or OpenBSD `sysctl`; GnuTLS crypto registration APIs; optional nettle for HMAC.
- **Integration role:** Central dispatcher that decides whether accelerated SHA/HMAC/AES-{CBC,CCM,GCM} providers are plugged into GnuTLS at runtime.
- **Risks/study notes:** `GNUTLS_CPUID_OVERRIDE` is parsed by `strtol` with no strict validation; override bit `EMPTY_SET=1` acts as “force-disable accel.” CBC/CCM registration only covers 128/256 variants even though CBC init accepts 192.

### `sources/security/gnutls/lib/accelerated/aarch64/aarch64-common.h`
- **Purpose:** Shared AArch64 feature-bit definitions and assembler support macros (BTI/PAC/GCS note properties).
- **Important symbols/config:** `ARMV*` capability flags; `NN_HASH(...)` helper; `GNU_PROPERTY_AARCH64_*`; `AARCH64_SIGN_LINK_REGISTER` / `AARCH64_VALID_CALL_TARGET`.
- **Dependencies:** Compiler feature macros (`__ARM_FEATURE_*`), assembler mode (`__ASSEMBLER__`), ELF GNU property note format.
- **Integration role:** Provides common constants/contracts for C registration code and assembly files.
- **Risks/study notes:** PAC conditional expressions use `__ARM_FEATURE_PAC_DEFAULT & 1 == 1` style, which is precedence-sensitive and can mis-detect key mode.

### `sources/security/gnutls/lib/accelerated/aarch64/aes-aarch64.h`
- **Purpose:** AES key structure, alignment helpers, GCM size-limit guard, and backend function declarations.
- **Important symbols/config:** `AES_KEY`, `ALIGN16`, `CHECK_AES_KEYSIZE`, `AES_GCM_ENCRYPT_MAX_BYTES`, `record_aes_gcm_encrypt_size`.
- **Dependencies:** GnuTLS internals, `intprops.h` overflow helpers.
- **Integration role:** Shared contract for CBC/CCM/GCM implementations and assembly entry points.
- **Risks/study notes:** GCM max-bytes enforcement is critical for counter safety; verify all encryption paths call `record_aes_gcm_encrypt_size`.

### `sources/security/gnutls/lib/accelerated/aarch64/aes-cbc-aarch64.c`
- **Purpose:** GnuTLS cipher backend for AES-CBC using ARMv8 AES routines.
- **Important symbols/config:** `struct aes_ctx`; backend vtable `_gnutls_aes_cbc_aarch64`; `aes_v8_set_{encrypt,decrypt}_key`, `aes_v8_cbc_encrypt`.
- **Dependencies:** GnuTLS cipher API and error codes; AArch64 AES backend declarations.
- **Integration role:** Provides block-mode encrypt/decrypt hooks used when `aarch64-common.c` registers CBC acceleration.
- **Risks/study notes:** Strict block-size checks (`src_size % 16 == 0`); IV must be set correctly per operation by caller; key material is zeroized in deinit.

### `sources/security/gnutls/lib/accelerated/aarch64/aes-ccm-aarch64.c`
- **Purpose:** AEAD CCM backend using ARMv8 AES block encryption plus nettle CCM framing.
- **Important symbols/config:** `_gnutls_aes_ccm_aarch64`; `aarch64_aes_encrypt`; tag-size validation with FIPS-state behavior.
- **Dependencies:** Built only with `HAVE_LIBNETTLE`; `nettle/ccm.h`; GnuTLS FIPS helpers.
- **Integration role:** Supplies AES-CCM encrypt/decrypt for accelerated AArch64 paths.
- **Risks/study notes:** In non-FIPS mode, invalid/odd tag sizes fall through without immediate rejection; policy relies on caller/underlying behavior. Context zeroization present.

### `sources/security/gnutls/lib/accelerated/aarch64/aes-gcm-aarch64.c`
- **Purpose:** AES-GCM backend using ARMv8 AES + PMULL/NEON GHASH assembly.
- **Important symbols/config:** `struct gcm128_context` (OpenSSL-compatible layout), `gcm_*_v8` externs, `_gnutls_aes_gcm_aarch64`, `finished/auth_finished`, `rekey_counter`.
- **Dependencies:** Nettle `memxor` helpers, GnuTLS utility read/write integer helpers, shared AEAD glue from `../x86/aes-gcm-aead.h`.
- **Integration role:** Main high-performance AEAD implementation registered when AES+PMULL are available.
- **Risks/study notes:** Enforces per-key plaintext bound via `record_aes_gcm_encrypt_size`; state machine forbids further updates after partial-block boundary. Large-size arithmetic mixes `size_t` and `int` block counters (worth boundary review).

### `sources/security/gnutls/lib/accelerated/aarch64/hmac-sha-aarch64.c`
- **Purpose:** HMAC backend wiring AArch64-accelerated SHA update functions into nettle HMAC contexts.
- **Important symbols/config:** `struct aarch64_hmac_ctx`; `_hmac_ctx_init`; `_gnutls_hmac_sha_aarch64`.
- **Dependencies:** `HAVE_LIBNETTLE && HMAC_SET_KEY`; nettle SHA/HMAC APIs; accelerated hash descriptors from `sha-aarch64`.
- **Integration role:** Registered from `aarch64-common.c` for SHA1/SHA2 HMAC acceleration.
- **Risks/study notes:** `wrap_aarch64_hmac_fast` calls function pointers with `&ctx` (layout-dependent) rather than `ctx.ctx_ptr`; works only because union is first field, but is fragile and non-obvious.

### `sources/security/gnutls/lib/accelerated/aarch64/sha-aarch64.c`
- **Purpose:** Digest backend implementing accelerated SHA1/SHA2 block processing and exposing GnuTLS/nettle hash interfaces.
- **Important symbols/config:** `aarch64_sha{1,256,512}_update`; `_ctx_init`; `_gnutls_sha_aarch64`; nettle hash descriptors (`aarch64_sha*` via `NN_HASH`).
- **Dependencies:** Nettle SHA contexts/APIs; assembly block routines `sha*_block_data_order`; GnuTLS digest API.
- **Integration role:** Core accelerated hash provider; also reused by HMAC backend.
- **Risks/study notes:** `aarch64_sha256_update` uses `SHA1_BLOCK_SIZE` when deriving block count (numerically same today, semantically brittle). `wrap_aarch64_hash_deinit` frees without explicit zeroization (usually acceptable for plain hash, but note for threat models).

### `sources/security/gnutls/lib/accelerated/aarch64/sha-aarch64.h`
- **Purpose:** Public declarations for accelerated SHA hash objects, digest/MAC backends, and update functions.
- **Important symbols/config:** `aarch64_sha{1,224,256,384,512}` externs; `_gnutls_sha_aarch64`; `_gnutls_hmac_sha_aarch64`.
- **Dependencies:** Nettle SHA headers and GnuTLS crypto struct types.
- **Integration role:** Header bridge used by registration code and HMAC implementation.
- **Risks/study notes:** Minimal logic; primary value is keeping symbol contracts consistent across C and assembly-backed units.

