# Research: sources/security/gnutls/lib/accelerated/cryptodev-gcm.c

Source group: `group-026633-820ad35e9b1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/accelerated/Makefile.am`
- **Purpose:** Builds internal `libaccelerated.la` (not installed) and conditionally pulls in CPU-specific and kernel-offload backends.
- **Important config/symbols:** `ENABLE_NETTLE`, `ASM_X86`, `ASM_AARCH64`, `ASM_X86_32`, `ASM_X86_64`, `ENABLE_AFALG`; sets `AM_CFLAGS` feature macros and `SUBDIRS` (`x86`, `aarch64`).
- **Dependencies:** Core sources `accelerated.c`, `cryptodev.c`, `cryptodev-gcm.c`, `afalg.c`; optional `libkcapi` via `LIBKCAPI_CFLAGS/LIBKCAPI_LIBS`.
- **Integration role:** Central build switchboard for accelerated crypto backends; controls what code is compiled and linked into GnuTLS internals.
- **Risks:** Duplicate include path entries suggest minor maintenance drift; feature-macro mismatches can silently exclude acceleration paths.
- **Study notes:** Trace configure-time option definitions to understand when each backend is active and what priority they get at runtime.

### FILE: `sources/security/gnutls/lib/accelerated/accelerated.c`
- **Purpose:** Runtime registration entrypoint for architecture-specific acceleration hooks.
- **Important symbols:** `_gnutls_register_accel_crypto()`, `register_x86_crypto()`, `register_aarch64_crypto()`.
- **Dependencies:** Compile-time macros `ASM_X86` / `ASM_AARCH64`; headers from subdirs.
- **Integration role:** Thin dispatcher invoked by higher-level init to attach CPU-optimized implementations.
- **Risks:** No fallback logic here; if compile flags are wrong, registration becomes a no-op.
- **Study notes:** Review callers of `_gnutls_register_accel_crypto()` to see ordering relative to other providers (AF_ALG/cryptodev/software).

### FILE: `sources/security/gnutls/lib/accelerated/accelerated.h`
- **Purpose:** Declares accelerated-registration API for internal use.
- **Important symbols:** `_gnutls_register_accel_crypto(void)`.
- **Dependencies:** None beyond include guard.
- **Integration role:** Minimal interface boundary for accel registration.
- **Risks:** Very low; only ABI consistency matters.
- **Study notes:** Useful anchor to locate accel init flow across library startup code.

### FILE: `sources/security/gnutls/lib/accelerated/afalg.c`
- **Purpose:** Implements Linux AF_ALG backend (via `libkcapi`) for ciphers, AEAD, HMAC, and digests, with runtime capability probing and registration.
- **Important symbols/config:**
  - Init/deinit: `_gnutls_afalg_init()`, `_gnutls_afalg_deinit()`.
  - Registration helpers: `afalg_cipher_register`, `afalg_aead_register`, `afalg_mac_register`, `afalg_digest_register`.
  - Provider vtables: `gnutls_crypto_cipher_st`, `gnutls_crypto_mac_st`, `gnutls_crypto_digest_st`.
  - Priority `90` used in `gnutls_crypto_single_*_register(...)`.
  - Compiled under `ENABLE_AFALG`.
- **Dependencies:** `libkcapi` (`kcapi_cipher_*`, `kcapi_aead_*`, `kcapi_md_*`), GnuTLS internal error/log/register APIs, `malloca/freea`.
- **Integration role:** Optional kernel-crypto provider that advertises only algorithms verified as available, then services operations through stream-style kcapi APIs.
- **Risks:**
  - Algorithm maps are enum-indexed sparse arrays; correctness depends on enum stability and guarded iteration.
  - AEAD tag length is set once per context (`taglen_set`); mixed tag sizes per context may be problematic.
  - Error mapping is broad (`*_FAILED`), limiting diagnostics.
  - Kernel/libkcapi behavior differences (buffer sizing, CCM IV conversion) are compatibility-sensitive.
- **Study notes:** Focus on AEAD flow (`stream_update_last` + `stream_op`) and computed in/out lengths; this is the most subtle correctness area.

### FILE: `sources/security/gnutls/lib/accelerated/afalg.h`
- **Purpose:** Declares AF_ALG backend lifecycle hooks.
- **Important symbols:** `_gnutls_afalg_init()`, `_gnutls_afalg_deinit()`.
- **Dependencies:** None in header itself.
- **Integration role:** Internal entrypoint exposed to broader crypto initialization path.
- **Risks:** Low; only declaration consistency.
- **Study notes:** Check where init is called relative to cryptodev/CPU accel registration.

### FILE: `sources/security/gnutls/lib/accelerated/cryptodev-gcm.c`
- **Purpose:** Adds `/dev/crypto` GCM/AEAD support when `CIOCAUTHCRYPT` is available.
- **Important symbols/config:**
  - Context: `cryptodev_gcm_ctx` with session/op structs, IV/tag/AAD fields.
  - Core ops: `aes_gcm_cipher_init/setkey/setiv/encrypt/decrypt/auth/tag`.
  - Registration: `_cryptodev_register_gcm_crypto(int cfd)` with priority `90`.
  - Compiled under `ENABLE_CRYPTODEV` and `CIOCAUTHCRYPT`.
- **Dependencies:** Linux cryptodev ioctls (`CIOCGSESSION`, `CIOCAUTHCRYPT`, `CIOCFSESSION`, optional `CIOCGSESSINFO`), shared fd `_gnutls_cryptodev_fd`, helper AEAD wrappers from `x86/aes-gcm-aead.h`.
- **Integration role:** Extends generic cryptodev backend with AES-GCM algorithms and tag/AAD handling.
- **Risks:**
  - Assumes 96-bit IV input (`GCM_BLOCK_SIZE - 4`); non-standard IV lengths rejected.
  - Decrypt path/tag handling is sensitive to kernel output layout.
  - Hardware-driver-only filter may skip software-backed drivers, affecting availability.
- **Study notes:** Verify expectations around where kernel places tag bytes and how `aes_gcm_tag` finalizes AAD-only cases.

### FILE: `sources/security/gnutls/lib/accelerated/cryptodev.c`
- **Purpose:** Main `/dev/crypto` backend for block ciphers, plus optional fast-path HMAC/digest registration.
- **Important symbols/config:**
  - Global device fd: `_gnutls_cryptodev_fd`.
  - Lifecycle: `_gnutls_cryptodev_init()`, `_gnutls_cryptodev_deinit()`.
  - Cipher ops: `cryptodev_cipher_*` via `CIOCCRYPT`.
  - Registration: `register_crypto`, `register_mac_digest`; priority `90`.
  - Optional feature blocks: `ENABLE_CRYPTODEV`, `CIOCAUTHCRYPT`, `COP_FLAG_UPDATE/RESET`, `CIOCGSESSINFO`.
- **Dependencies:** Linux cryptodev interface, GnuTLS crypto registration APIs, algorithm enum-to-cryptodev maps.
- **Integration role:** Opens/clones `/dev/crypto`, probes supported algorithms, registers provider callbacks, and optionally delegates GCM registration to `cryptodev-gcm.c`.
- **Risks:**
  - Global fd/shared state can be fragile under complex init/deinit concurrency.
  - Registration depends on successful ioctl probing; behavior varies by kernel/driver.
  - MAC/digest support compiles out unless specific ioctl flags exist.
- **Study notes:** Follow init error paths for fd/session cleanup; check provider ordering interactions with AF_ALG/software backends.

### FILE: `sources/security/gnutls/lib/accelerated/cryptodev.h`
- **Purpose:** Internal interface for cryptodev backend and shared fd visibility.
- **Important symbols:** `_gnutls_cryptodev_fd`, `_gnutls_cryptodev_init/deinit`, `_cryptodev_register_gcm_crypto`, `CHECK_AES_KEYSIZE`.
- **Dependencies:** Expects GnuTLS error codes/macros in includers.
- **Integration role:** Connects base cryptodev implementation and GCM extension.
- **Risks:** `CHECK_AES_KEYSIZE` macro has statement-style control flow; misuse outside expected context could be error-prone.
- **Study notes:** Macro behavior should be reviewed at call sites for readability and side-effect safety.

