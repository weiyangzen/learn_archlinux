# Research: sources/gaming/wine/dlls/bcrypt/bcrypt_internal.h

Source group: `group-018497-edb292988ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/bcrypt/Makefile.in`
- **Purpose**: Build definition for Wine’s `bcrypt` implementation split across PE (`bcrypt.dll`) and Unix side (`bcrypt.so`).
- **Important symbols/config**
  - `MODULE = bcrypt.dll`, `IMPORTLIB = bcrypt`
  - `SOURCES = bcrypt_main.c gnutls.c`
  - `IMPORTS = $(TOMCRYPT_PE_LIBS) advapi32` and `EXTRAINCL = $(TOMCRYPT_PE_CFLAGS)` (PE-side hashing/random helpers via tomcrypt + Win APIs)
  - `UNIXLIB = bcrypt.so`, `UNIX_CFLAGS = $(GNUTLS_CFLAGS)` (Unix backend via GnuTLS)
- **Dependencies**: libtomcrypt headers/libs, `advapi32`, GnuTLS dev flags.
- **Integration role**: Declares the dual-architecture pattern used by Wine (`WINE_UNIX_CALL` bridge from DLL entrypoints to Unix crypto backend).
- **Risks**: Feature set depends heavily on available GnuTLS capabilities at build/runtime.
- **Study notes**: Read together with `bcrypt_internal.h` enum/function-order contracts and `gnutls.c` dispatch table.

## `sources/gaming/wine/dlls/bcrypt/bcrypt.spec`
- **Purpose**: Export table for BCrypt API surface.
- **Important symbols/config**
  - Large set of `@ stdcall BCrypt...` exports.
  - Many are marked `@ stub` (context/provider/config APIs, interface getters, etc.).
- **Dependencies**: ABI contract with Windows callers; must match ordinals/signatures expected by apps.
- **Integration role**: Defines what `bcrypt.dll` exposes regardless of implementation completeness.
- **Risks**: Stubbed exports can cause runtime behavior gaps; some functions in C return success while still semantically incomplete.
- **Study notes**: Compare each exported symbol with `bcrypt_main.c` behavior (implemented vs stub vs semi-stub).

## `sources/gaming/wine/dlls/bcrypt/bcrypt_internal.h`
- **Purpose**: Internal shared ABI between PE-side logic (`bcrypt_main.c`) and Unix backend (`gnutls.c`).
- **Important symbols/config**
  - Object tagging: `MAGIC_ALG`, `MAGIC_HASH`, `MAGIC_KEY`, `MAGIC_SECRET`.
  - Core enums: `alg_id`, `chain_mode`, `ecc_curve_id`.
  - Core state structs: `algorithm`, `key` (symmetric/asymmetric union), `secret`.
  - Unix call contract: `enum key_funcs` ordering must match `__wine_unix_call_funcs`.
  - Backend-private storage: `key.private[PRIVATE_DATA_SIZE]`.
- **Dependencies**: Wine Unix bridge (`wine/unixlib.h`), Win crypto headers (`bcrypt.h`, `wincrypt.h`).
- **Integration role**: Single source of truth for handle/object typing and cross-boundary parameter structs.
- **Risks**: Any enum/struct/order drift breaks PE↔Unix call ABI.
- **Study notes**: Verify `unix_funcs_count` and table order in `gnutls.c` whenever adding/removing backend ops.

## `sources/gaming/wine/dlls/bcrypt/bcrypt_main.c`
- **Purpose**: Main BCrypt API implementation in Wine (handle management, properties, hashing, key management, PBKDF2, symmetric/asymmetric dispatch).
- **Important symbols/config**
  - `builtin_algorithms[]`: canonical mapping of algorithm name/class/object/hash/block metadata.
  - `pseudo_algorithms[]` + pseudo-handle detection (`lowest bit set`) for predefined algorithm handles.
  - Property system: `BCryptGetProperty`/`BCryptSetProperty` via `get_alg_property`, `set_alg_property`, etc.
  - Hash pipeline: `hash_create/hash_prepare/hash_finalize`, supports HMAC + reusable hash flag.
  - Symmetric ops: CBC/ECB/CFB/GCM flow, PKCS#7-like padding path, GCM auth-tag handling.
  - Key import/export coverage: many blob types (RSA/ECC/DSA/DH, legacy CAPI forms, AES-wrap, opaque/data blobs).
  - KDFs: `BCryptDeriveKeyPBKDF2`, `BCryptDeriveKey` (`RAW_SECRET`, `HASH`), `BCryptKeyDerivation` for PBKDF2-key handles.
  - Unix bridge calls: `UNIX_CALL(key_...)` for backend cryptography.
- **Dependencies**
  - libtomcrypt descriptors for hash algorithms.
  - `RtlGenRandom` for RNG.
  - Wine Unix backend presence (`__wine_unixlib_handle`) for most encryption/asymmetric work.
- **Integration role**: Windows-facing policy/validation layer; delegates crypto primitives and key material operations to Unix backend.
- **Risks**
  - Many APIs are stub/semi-stub (`FIXME`) and may return partial behavior.
  - `BCryptGetFipsAlgorithmMode` hardcodes `FALSE`.
  - Some unsupported flags are logged but not fully enforced uniformly.
  - Sensitive buffers are often freed without explicit zeroization (except selected paths).
  - Tag compare and some checks use plain `memcmp` / generic errors, not constant-time/error-specific everywhere.
- **Study notes**
  - Track algorithm support by combining `builtin_algorithms`, `get/set property` branches, and backend availability.
  - Distinguish “API exists” from “native-equivalent semantics” (especially padding modes, context/provider APIs, legacy blob paths).

## `sources/gaming/wine/dlls/bcrypt/gnutls.c`
- **Purpose**: Unix-side cryptographic backend implementing `WINE_UNIX_CALL` entries using dynamically loaded GnuTLS.
- **Important symbols/config**
  - Build guard: `#ifdef HAVE_GNUTLS_CIPHER_INIT`.
  - Dynamic loading in `gnutls_process_attach`: required symbols via `dlsym`; optional symbols get compatibility fallbacks (`compat_*`).
  - `union key_data` stored in `key.private[]` for backend handles (`cipher`, `privkey`, `pubkey`, `dh_params`).
  - Symmetric path: cipher selection (`get_gnutls_cipher`), per-key cipher-handle reuse/reset, GCM auth/tag APIs.
  - Asymmetric path: generate/import/export/sign/verify/encrypt/decrypt/derive for RSA/ECC/DSA/DH.
  - Signature format conversion helpers (raw `r||s` ↔ ASN.1 DER for ECDSA/DSA).
  - WoW64 thunk layer maps 32-bit structs/pointers to native backend calls (`__wine_unix_call_wow64_funcs`).
- **Dependencies**: `libgnutls` at runtime (`dlopen`), POSIX loader APIs, Wine debug/unixlib glue.
- **Integration role**: Concrete crypto engine behind `bcrypt_main.c`; function table order must match `key_funcs` enum.
- **Risks**
  - Runtime capability varies by GnuTLS version; optional symbols may degrade features to `NOT_SUPPORTED`.
  - Broad error mapping to `STATUS_INTERNAL_ERROR` can hide root causes.
  - Complex blob conversion/endianness paths (RSA/DSA/ECC/DH, legacy CAPI) are bug-prone.
  - Environment mutation (`GNUTLS_SYSTEM_PRIORITY_FILE=/dev/null`) changes crypto policy source.
  - Preprocessor typo risk: `#if GUTLS_VERSION_MAJOR...` appears inconsistent with `GNUTLS_*`.
- **Study notes**
  - Validate support matrix by GnuTLS version and which optional function pointers resolve.
  - For debugging failures, inspect both Wine `FIXME/WARN` logs and GnuTLS error prints (`pgnutls_perror`).

