# Research: sources/security/gnutls/lib/accelerated/x86/aes-gcm-x86-pclmul-avx.c

Source group: `group-026637-283be378a2ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-026637-283be378a2ae

### `sources/security/gnutls/lib/accelerated/x86/.gitignore`
- **Purpose:** Ignores generated Perl scripts (`*.pl`) in this subtree.
- **Config/Symbols:** Single pattern only.
- **Dependencies:** None.
- **Integration role:** Keeps generated helper artifacts out of VCS noise.
- **Risks/Study notes:** If build tooling emits non-`.pl` generated files here, they will still appear as untracked.

### `sources/security/gnutls/lib/accelerated/x86/Makefile.am`
- **Purpose:** Automake recipe for building x86 accelerated crypto as `libx86.la`.
- **Important symbols/config:** `ENABLE_PADLOCK`, `ENABLE_MINITASN1`, `ASM_X86_64`, `WINDOWS`, `MACOSX`, `ELF`; `AM_CFLAGS` sets `ASM_X86_64/ASM_X86_32`.
- **Dependencies:** `common.mk`, `files.mk`, multiple C sources plus platform-specific `.s` files.
- **Integration role:** Central build switchboard selecting AES/GCM/SHA/HMAC backends and assembly flavor per ABI/object format.
- **Risks/Study notes:** Correctness/perf depend on macro matrix; wrong platform macro mix can silently drop acceleration objects.

### `sources/security/gnutls/lib/accelerated/x86/README`
- **Purpose:** Clarifies that AES-NI/Padlock implementations from Andy Polyakov are external-origin code used by GnuTLS.
- **Important symbols/config:** Points to `license.txt`.
- **Dependencies:** Legal/compliance docs.
- **Integration role:** Provenance note for bundled accelerated code.
- **Risks/Study notes:** Useful for license audits and redistribution checks.

### `sources/security/gnutls/lib/accelerated/x86/aes-cbc-x86-aesni.c`
- **Purpose:** AES-CBC backend using AES-NI for 128/192/256-bit keys.
- **Important symbols/config:** `struct aes_ctx`, `_gnutls_aesni_x86`, `aesni_set_encrypt_key/decrypt_key`, `aesni_cbc_encrypt`.
- **Dependencies:** GnuTLS crypto API, x86 AES primitives (`aes-x86.h`), common helpers (`x86-common.h`).
- **Integration role:** Registered cipher provider for CBC when AES-NI is available.
- **Risks/Study notes:** Requires block-multiple input and 16-byte IV; stateful IV mutation per CBC call; duplicate `#include "errors.h"` is harmless but noisy.

### `sources/security/gnutls/lib/accelerated/x86/aes-cbc-x86-ssse3.c`
- **Purpose:** AES-CBC backend using vpaes/SSSE3 path.
- **Important symbols/config:** `_gnutls_aes_ssse3`, `vpaes_set_encrypt_key/decrypt_key`, `vpaes_cbc_encrypt`.
- **Dependencies:** Same shape as AES-NI CBC, but uses SSSE3 primitives.
- **Integration role:** Fallback/alternative accelerated CBC when AES-NI path is not chosen.
- **Risks/Study notes:** Same IV/block-size constraints as CBC AES-NI; correctness depends on vpaes asm compatibility.

### `sources/security/gnutls/lib/accelerated/x86/aes-ccm-x86-aesni.c`
- **Purpose:** AES-CCM AEAD backend using AES-NI block encrypt + nettle CCM logic.
- **Important symbols/config:** `_gnutls_aes_ccm_x86_aesni`, `x86_aes_encrypt`, tag size validation, FIPS checks (`_gnutls_fips_mode_enabled`).
- **Dependencies:** `HAVE_LIBNETTLE`, `<nettle/ccm.h>`, GnuTLS FIPS state handling.
- **Integration role:** Registers CCM variants (`AES_128/256_CCM` and `_CCM_8`) when AES acceleration is active.
- **Risks/Study notes:** Permits 4/6-byte tags outside strict recommendation unless FIPS mode enforces rejection; decrypt returns generic failure on auth mismatch.

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-aead.h`
- **Purpose:** Shared inline AEAD wrappers for GCM providers.
- **Important symbols/config:** `aes_gcm_aead_encrypt/decrypt` calling `setiv/auth/encrypt|decrypt/tag`.
- **Dependencies:** Expects backend-local functions (`aes_gcm_*`) and `MAX_HASH_SIZE`.
- **Integration role:** Avoids duplicated AEAD glue across GCM implementations.
- **Risks/Study notes:** Relies on caller ordering guarantees; tag comparison uses `gnutls_memcmp` (intended constant-time).

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-padlock.c`
- **Purpose:** GCM via nettle GCM over Padlock ECB primitive.
- **Important symbols/config:** `_gnutls_aes_gcm_padlock`, `GCM_CTX(struct padlock_ctx)`, `rekey_counter`, `record_aes_gcm_encrypt_size`.
- **Dependencies:** `HAVE_LIBNETTLE`, `<nettle/gcm.h>`, Padlock AES helpers from `aes-padlock.h`.
- **Integration role:** Enables GCM for Padlock-capable CPUs despite no native Padlock GCM instruction.
- **Risks/Study notes:** Only supports 96-bit IV (`GCM_BLOCK_SIZE-4`); performance depends on software GHASH.

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-x86-aesni.c`
- **Purpose:** AES-GCM backend using AES-NI ECB with nettle GCM (no PCLMUL fast GHASH).
- **Important symbols/config:** `_gnutls_aes_gcm_x86_aesni`, per-key-size setkey helpers, `rekey_counter`.
- **Dependencies:** `HAVE_LIBNETTLE`, `<nettle/gcm.h>`, AES-NI block encrypt function.
- **Integration role:** Default AES-NI GCM path when PCLMUL path not selected.
- **Risks/Study notes:** 96-bit IV enforced; GHASH path slower than CLMUL variants.

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-x86-pclmul-avx.c`
- **Purpose:** High-performance AES-GCM using AES-NI + PCLMUL + AVX GHASH/combined asm.
- **Important symbols/config:** `_gnutls_aes_gcm_pclmul_avx`, custom `gcm128_context`, `gcm_*_avx` symbols, optional asm fast-path `aesni_gcm_encrypt/decrypt`.
- **Dependencies:** x86 asm routines (`ghash/aesni-gcm`), `memxor`, byte-order helpers.
- **Integration role:** Preferred GCM implementation on 64-bit CPUs with required capabilities.
- **Risks/Study notes:** Complex state machine (`finished`, `auth_finished`), partial-block rules, and counter updates are sensitive; must preserve rekey limit and tag finalization order.

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-x86-pclmul.c`
- **Purpose:** AES-GCM using AES-NI + PCLMUL (non-AVX variant).
- **Important symbols/config:** `_gnutls_aes_gcm_pclmul`, `gcm_init_clmul/gcm_ghash_clmul`.
- **Dependencies:** Similar to AVX file but CLMUL GHASH entry points.
- **Integration role:** Fallback accelerated GCM when AVX-specific path is not chosen.
- **Risks/Study notes:** Same state/ordering constraints as AVX version; maintaining parity between AVX and non-AVX behavior is important.

### `sources/security/gnutls/lib/accelerated/x86/aes-gcm-x86-ssse3.c`
- **Purpose:** GCM backend using vpaes encryption and nettle GCM.
- **Important symbols/config:** `_gnutls_aes_gcm_x86_ssse3`, `x86_aes_encrypt` loop with block alignment assert.
- **Dependencies:** `HAVE_LIBNETTLE`, SSSE3/vpaes primitives, `<nettle/gcm.h>`.
- **Integration role:** GCM acceleration option when AES-NI/PCLMUL not used but SSSE3 is available.
- **Risks/Study notes:** `assert(blocks*16==length)` assumes caller passes block-aligned lengths to block encrypt helper as nettle expects.

### `sources/security/gnutls/lib/accelerated/x86/aes-padlock.c`
- **Purpose:** AES-CBC backend using VIA/Zhaoxin Padlock instructions.
- **Important symbols/config:** `_gnutls_aes_padlock`, `padlock_aes_cipher_setkey`, control-word fields (`ksize`, `rounds`, `encdec`, `keygen`).
- **Dependencies:** Padlock asm entry points plus nettle key expansion for 192/256.
- **Integration role:** Hardware-offload CBC provider for Padlock-capable CPUs.
- **Risks/Study notes:** `memset(_ctx, 0, sizeof(struct padlock_cipher_data))` on a `struct padlock_ctx*` only clears first portion; review intent vs structure layout.

### `sources/security/gnutls/lib/accelerated/x86/aes-padlock.h`
- **Purpose:** Padlock AES interface/types and asm function declarations.
- **Important symbols/config:** `struct padlock_cipher_data`, `struct padlock_ctx`, `padlock_capability`, `padlock_{ecb,cbc}_encrypt`.
- **Dependencies:** `gnutls_int.h`, `aes-x86.h`.
- **Integration role:** Shared ABI contract between C wrappers and Padlock assembly.
- **Risks/Study notes:** Bitfield layout in `cword` is architecture/compiler-sensitive; portability assumptions matter.

### `sources/security/gnutls/lib/accelerated/x86/aes-x86.h`
- **Purpose:** Core x86 AES interface/types/constants for accelerated backends.
- **Important symbols/config:** `AES_KEY`, `ALIGN16`, `CHECK_AES_KEYSIZE`, `AES_GCM_ENCRYPT_MAX_BYTES`, `record_aes_gcm_encrypt_size`.
- **Dependencies:** `intprops.h` for overflow-safe addition; GnuTLS crypto structs externs.
- **Integration role:** Common header linking all AES/GCM/XTS/SSSE3 provider units.
- **Risks/Study notes:** `record_aes_gcm_encrypt_size` enforces GCM per-key byte limit; callers must reset counter on rekey/IV reset correctly.

### `sources/security/gnutls/lib/accelerated/x86/aes-xts-x86-aesni.c`
- **Purpose:** AES-XTS wrapper over AES-NI/CRYPTOGAMS primitives.
- **Important symbols/config:** `_gnutls_aes_xts_x86_aesni`, split block/tweak keys, FIPS equal-half-key rejection.
- **Dependencies:** AES-NI setkey + xts encrypt/decrypt asm, FIPS helper APIs.
- **Integration role:** Registers XTS ciphers for accelerated disk-style encryption workloads.
- **Risks/Study notes:** Enforces minimum data size 16 bytes; keysize must be 32 or 64 (two independent AES keys).

### `sources/security/gnutls/lib/accelerated/x86/files.mk`
- **Purpose:** Defines platform/object-format assembly source lists.
- **Important symbols/config:** `X86_FILES_*`, `X86_64_FILES_*`, `X86_PADLOCK_FILES_*`.
- **Dependencies:** Referenced from `Makefile.am`.
- **Integration role:** Maps build target ABI to correct asm implementations.
- **Risks/Study notes:** Any missing/incorrect list entry can produce link errors or silent feature loss.

### `sources/security/gnutls/lib/accelerated/x86/hmac-padlock.c`
- **Purpose:** HMAC wrappers using Padlock-accelerated SHA backends when available.
- **Important symbols/config:** `_gnutls_hmac_sha_padlock`, `_gnutls_hmac_sha_padlock_oneshot`, per-algorithm function pointer dispatch.
- **Dependencies:** `HAVE_LIBNETTLE && HMAC_SET_KEY`, padlock hash implementations, nettle HMAC macros.
- **Integration role:** Provides streaming and fast one-shot MAC registration options.
- **Risks/Study notes:** Fast-path special-cases SHA1/SHA256 with manual ipad/opad processing; memory handling is careful (zeroization present) but logic is complex.

### `sources/security/gnutls/lib/accelerated/x86/hmac-x86-ssse3.c`
- **Purpose:** HMAC wrappers over SSSE3-accelerated SHA implementations.
- **Important symbols/config:** `_gnutls_hmac_sha_x86_ssse3`, `_hmac_ctx_init`, copy/setkey/update/output wrappers.
- **Dependencies:** `HAVE_LIBNETTLE && HMAC_SET_KEY`, `x86_sha*` hash objects.
- **Integration role:** MAC acceleration paired with SSSE3 hash acceleration.
- **Risks/Study notes:** `wrap_x86_hmac_fast` calls `ctx.setkey/update/digest` with `&ctx` instead of `ctx.ctx_ptr`; this looks inconsistent with wrapper pattern and merits focused validation.

### `sources/security/gnutls/lib/accelerated/x86/license.txt`
- **Purpose:** Third-party licensing for CRYPTOGAMS/OpenSSL-derived asm and vpaes notes.
- **Important symbols/config:** BSD-like CRYPTOGAMS terms, GPL-alternative clause, public-domain note for Mike Hamburg vpaes core.
- **Dependencies:** Legal provenance for bundled assembly sources.
- **Integration role:** Compliance artifact referenced by README/build packaging.
- **Risks/Study notes:** Redistribution must preserve notices/conditions.

### `sources/security/gnutls/lib/accelerated/x86/sha-padlock.c`
- **Purpose:** Padlock-accelerated SHA digest backend (streaming + oneshot) and nettle hash objects.
- **Important symbols/config:** `_gnutls_sha_padlock`, `_gnutls_sha_padlock_oneshot`, `padlock_sha{1,256,512}_update`, custom digest finalization helpers.
- **Dependencies:** `HAVE_LIBNETTLE`, padlock block primitives from asm, nettle context structs/macros.
- **Integration role:** Digest provider registered from CPU feature detection code.
- **Risks/Study notes:** Handles nettle API version split (`NETTLE_VERSION_MAJOR>=4`); partial/incremental behavior depends on hardware capability probes in `x86-common.c`.

### `sources/security/gnutls/lib/accelerated/x86/sha-padlock.h`
- **Purpose:** Public declarations for Padlock SHA/HMAC integration.
- **Important symbols/config:** oneshot/block/update APIs, exported `nettle_hash` objects, GnuTLS digest/mac provider externs.
- **Dependencies:** nettle SHA headers and GnuTLS types.
- **Integration role:** Shared header for Padlock SHA and HMAC modules plus registration code.
- **Risks/Study notes:** Interface is tightly coupled to asm symbol availability.

### `sources/security/gnutls/lib/accelerated/x86/sha-x86-ssse3.c`
- **Purpose:** SSSE3-optimized SHA update wrappers and digest provider registration.
- **Important symbols/config:** `_gnutls_sha_x86_ssse3`, `x86_sha{1,256,512}_update`, `sha*_block_data_order` asm entry points.
- **Dependencies:** nettle SHA contexts/macros; x86 assembly compression routines.
- **Integration role:** Digest acceleration for SHA1/2 families, used by both direct digest and HMAC wrappers.
- **Risks/Study notes:** Manual context translation between nettle and OpenSSL-style block functions is delicate; any struct-layout drift would break correctness.

### `sources/security/gnutls/lib/accelerated/x86/sha-x86.h`
- **Purpose:** Header for SSSE3 SHA objects/functions and related GnuTLS providers.
- **Important symbols/config:** `x86_sha*` hash externs, update function prototypes, `_gnutls_sha_x86_ssse3`, `_gnutls_hmac_sha_x86_ssse3`.
- **Dependencies:** nettle SHA headers.
- **Integration role:** Glue header consumed by hash/HMAC/register modules.
- **Risks/Study notes:** Straightforward declarations; consistency with implementation names is key.

### `sources/security/gnutls/lib/accelerated/x86/x86-common.c`
- **Purpose:** Runtime CPU feature detection and registration of accelerated cipher/digest/MAC implementations.
- **Important symbols/config:** `GNUTLS_x86_cpuid_s`, `GNUTLS_CPUID_OVERRIDE`, feature bits (`bit_AES`, `bit_SSSE3`, `bit_PCLMUL`, `bit_AVX`, Padlock bits), `register_x86_crypto()`.
- **Dependencies:** cpuid APIs, GnuTLS crypto registration APIs, all provider externs from AES/SHA/HMAC modules, optional Padlock support.
- **Integration role:** Central policy engine choosing backend by vendor/features and assigning priorities (80/90).
- **Risks/Study notes:** High complexity/branching across Intel/AMD/Hygon/Zhaoxin and padlock paths; capability override can force partial feature sets; registration priority interactions affect selected algorithms.

### `sources/security/gnutls/lib/accelerated/x86/x86-common.h`
- **Purpose:** Shared macros/prototypes for x86 acceleration code.
- **Important symbols/config:** `CHECK_AES_KEYSIZE`, `NN_HASH`, optional `gnutls_cpuid` prototype under `ASM_X86`.
- **Dependencies:** `config.h`, nettle hash type signatures.
- **Integration role:** Small common utility header used across AES/SHA modules.
- **Risks/Study notes:** Macro-level utilities are widely reused; behavior changes here propagate broadly.

