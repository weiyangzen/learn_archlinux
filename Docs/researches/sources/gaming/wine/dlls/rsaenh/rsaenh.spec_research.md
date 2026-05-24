# Research: sources/gaming/wine/dlls/rsaenh/rsaenh.spec

Source group: `group-019391-fef3baa02c91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/rsaenh/Makefile.in`
- **Purpose:** Build definition for `rsaenh.dll` (Wine CryptoAPI provider implementation).
- **Important symbols/config:** `MODULE=rsaenh.dll`, `IMPORTLIB=rsaenh`, `VER_PRODUCTVERSION=5,1,2600,2180`, sources `handle.c/implglue.c/rsaenh.c/rsrc.rc`.
- **Dependencies:** Links `crypt32`, `advapi32`, and TomCrypt PE libs/cflags via `$(TOMCRYPT_PE_LIBS)` / `$(TOMCRYPT_PE_CFLAGS)`.
- **Integration role:** Connects CryptoAPI-facing logic (`rsaenh.c`) with handle manager and crypto-backend glue.
- **Risks:** Build/runtime behavior is tightly coupled to TomCrypt ABI and Wine import libs.

## FILE: `sources/gaming/wine/dlls/rsaenh/handle.c`
- **Purpose:** Generic internal handle-table allocator for CSP objects (containers, keys, hashes) with refcounted lifetime.
- **Important symbols/config:** `HANDLE2INDEX/INDEX2HANDLE`, `struct handle_table`, `TABLE_SIZE_INCREMENT` growth path, `new_object`, `alloc_handle`, `lookup_handle`, `copy_handle`, `release_handle`.
- **Dependencies:** `handle.h`, Win32 synchronization (`CRITICAL_SECTION`), atomic refcount (`InterlockedIncrement/Decrement`), heap allocation.
- **Integration role:** Core object registry used by `rsaenh.c` to map `HCRYPTPROV/HCRYPTKEY/HCRYPTHASH` to internal structs.
- **Risks:** No generation counter in handles (stale numeric handle reuse possible after free/realloc window). Recursive locking patterns (`release_handle` -> `is_valid_handle`) rely on `CRITICAL_SECTION` reentrancy.
- **Study notes:** Destructor callback in `OBJECTHDR` is central; release path decrements refcount and calls destructor at zero.

## FILE: `sources/gaming/wine/dlls/rsaenh/handle.h`
- **Purpose:** Public internal contract for handle-table and object header types.
- **Important symbols/config:** `OBJECTHDR { dwType, refcount, destructor }`, `handle_table_entry`, `handle_table`, `TABLE_SIZE_INCREMENT=32`, exported API for init/lookup/copy/release/new.
- **Dependencies:** `wincrypt.h` types (`HCRYPTKEY`, `DWORD`, etc.).
- **Integration role:** Shared type boundary between handle subsystem and CSP implementation files.
- **Risks:** Type system is runtime magic-value based (`dwType`), so misuse is detected only dynamically.

## FILE: `sources/gaming/wine/dlls/rsaenh/implglue.c`
- **Purpose:** Adapter layer from CryptoAPI algorithm IDs and key blobs to LibTomCrypt/LibTomMath primitives.
- **Important symbols/config:** Global PRNG state `prng`/`wprng`; hash init/update/finalize wrappers; key setup/dup/free for RC4/RC2/DES/3DES/AES/RSA; RSA import/export helpers; endian conversion via `reverse_bytes`.
- **Dependencies:** `tomcrypt.h` descriptors and APIs (`md*_desc`, `aes_setup`, `rsa_exptmod`, `mp_*`), Win32 error reporting (`SetLastError`), heap alloc.
- **Integration role:** Cryptographic execution backend called by high-level CryptoAPI entry points in `rsaenh.c`.
- **Risks:** Multiple allocation/error paths do not fully unwind big-int state (potential leaks on some failures); RSA duplicate/import routines do not check all `mp_*` return values; many routines always return `TRUE` even if backend call status is unchecked.
- **Study notes:** Implements Windows-compatible quirks (e.g., RC4 setup bypassing FMS mitigation behavior to match historical provider behavior).

## FILE: `sources/gaming/wine/dlls/rsaenh/implglue.h`
- **Purpose:** Header for crypto backend glue API and key/hash context types.
- **Important symbols/config:** `KEY_CONTEXT` union (`symmetric_key`, `prng_state`, `rsa_key`), `struct hash` with TomCrypt descriptor/state, `RSAENH_MAX_HASH_SIZE=104`.
- **Dependencies:** `tomcrypt.h`, Win32 crypto types.
- **Integration role:** Defines the crypto engine interface consumed by `rsaenh.c`.
- **Risks:** Union-based context reuse requires strict algorithm-consistent handling; misuse can silently corrupt key state.

## FILE: `sources/gaming/wine/dlls/rsaenh/rsaenh.c`
- **Purpose:** Main Wine RSAENH CSP implementation exposing CryptoAPI provider entry points (`CP*`) and managing key containers, keys, hashes, encryption/signature workflows.
- **Important symbols/config:**  
  - Object magics and states: `RSAENH_MAGIC_*`, key/hash state enums.  
  - Provider personalities (`BASE/STRONG/ENHANCED/SCHANNEL/AES`) and capability table `aProvEnumAlgsEx`.  
  - Global `handle_table` initialized in `DllMain` plus TomCrypt PRNG registration.  
  - Persistence path `RSAENH_REGKEY` and registry-backed container/key storage with DPAPI protection.
- **Dependencies:** Internal `handle.*`, `implglue.*`; Win32 CryptoAPI/registry/security APIs (`CryptProtectData`, `Reg*`, `GetSecurityInfo`, `SetSecurityInfo`); random (`RtlGenRandom`).
- **Integration role:** Central bridge between Windows CryptoAPI contracts and Wine/TomCrypt operations: context acquisition, keygen/import/export, hash/HMAC/MAC, symmetric+RSA encrypt/decrypt, sign/verify, provider parameter enumeration.
- **Risks:**  
  - Legacy/weak algorithms are intentionally supported (MD2/MD4/RC4/DES), security-sensitive for modern use.  
  - Some padding/unpadding and signature checks are not constant-time (`memcmp`, branchy validation).  
  - Complex stateful flows (HMAC, TLS PRF, SChannel derivation, key persistence) increase regression risk on edge cases and error unwinding.  
  - Large file with mixed responsibilities makes auditing/testing difficult.
- **Study notes:** Best read in slices: lifecycle (`CPAcquire/ReleaseContext`) -> object creation/destruction -> crypto ops (`CPEncrypt/Decrypt`, `CPSign/Verify`) -> blob import/export -> provider/key/hash param handlers.

## FILE: `sources/gaming/wine/dlls/rsaenh/rsaenh.rgs`
- **Purpose:** Registry script for CSP registration metadata.
- **Important symbols/config:** Registers multiple provider names and provider types (`Type 001`, `012`, `024`) under `HKLM\Software\Microsoft\Cryptography\Defaults`.
- **Dependencies:** Consumed by Wine registration resource pipeline (`WINE_REGISTRY` in `rsrc.rc`).
- **Integration role:** Makes this DLL discoverable as Microsoft-compatible provider variants (base/enhanced/aes/schannel/strong labels).
- **Risks:** Uses placeholder signature blob (`deadbeef`); compatibility depends on exact naming/type mapping expected by callers.

## FILE: `sources/gaming/wine/dlls/rsaenh/rsaenh.spec`
- **Purpose:** Wine export definition mapping CryptoAPI CSP entrypoints to internal `RSAENH_*` functions.
- **Important symbols/config:** Full `CP*` surface (`CPAcquireContext`, `CPEncrypt`, `CPImportKey`, etc.) plus private `DllRegisterServer/DllUnregisterServer`.
- **Dependencies:** Wine spec/loader ABI and stdcall signatures.
- **Integration role:** ABI contract boundary for applications calling provider functions through CryptoAPI dispatch.
- **Risks:** Signature mismatches here would break runtime dispatch immediately; this file is critical for binary compatibility.

## FILE: `sources/gaming/wine/dlls/rsaenh/rsrc.rc`
- **Purpose:** Resource script embedding registry registration data.
- **Important symbols/config:** `1 WINE_REGISTRY rsaenh.rgs`.
- **Dependencies:** `rsaenh.rgs`.
- **Integration role:** Enables DLL self-registration/unregistration hooks to apply provider registry entries.
- **Risks:** Minimal logic, but registration correctness is fully dependent on `rsaenh.rgs` content.

