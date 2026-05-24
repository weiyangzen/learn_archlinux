# Research: sources/gaming/wine/dlls/mssign32/mssign32_main.c

Source group: `group-019125-e79ee9962e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mssign32/Makefile.in`
- **Purpose**: Build definition for Wine’s `mssign32.dll` module.
- **Important configuration**
  - `MODULE = mssign32.dll`: declares output DLL identity.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this DLL as preferring native implementation when available.
  - `SOURCES = mssign32_main.c`: only one C translation unit is compiled.
- **Dependencies**: Relies on Wine build system conventions (`MODULE`, `EXTRADLLFLAGS`, `SOURCES` variables).
- **Integration role**: Minimal glue layer connecting spec exports to a single stub-heavy implementation file.
- **Risks**
  - `--prefer-native` can hide Wine-side behavior gaps during runtime (native DLL may be used instead).
  - Single-source layout suggests limited functional coverage.
- **Study notes**
  - Verify how `prefer-native` affects app compatibility testing for signing workflows.
  - Compare with other Wine security/signing DLL build flags for consistency.

### `sources/gaming/wine/dlls/mssign32/mssign32.spec`
- **Purpose**: Export table/ABI contract for `mssign32.dll`.
- **Important symbols**
  - Private registration exports: `DllRegisterServer`, `DllUnregisterServer`.
  - Implemented exports (non-stub): `PvkGetCryptProv`, `PvkFreeCryptProv`, `PvkPrivateKeyAcquireContextFromMemory`, `SignerSign`, `SignerSignEx`, `SignerFreeSignerContext`.
  - Many signing/PVK APIs are `@ stub` (e.g., `SignerTimeStamp*`, `PvkPrivateKeyLoad*`, `SignError`, `SpcGetCertFromKey`).
- **Dependencies**: Binds exported signatures/stdcall calling conventions to implementations in C; depends on Wine loader/spec tooling.
- **Integration role**: Defines what Windows callers can link/call, even when behavior is currently unimplemented.
- **Risks**
  - Large stub surface means many call paths will fail at runtime despite symbol presence.
  - Mixed implemented/stubbed API set may mislead applications expecting full Authenticode/PVK support.
- **Study notes**
  - Map each stub to observed application breakages to prioritize implementation.
  - Confirm private/public semantics and whether private exports are expected by installers/tools in practice.

### `sources/gaming/wine/dlls/mssign32/mssign32_main.c`
- **Purpose**: Current C implementation of exported `mssign32` functions; mostly placeholders with debug logging.
- **Important symbols/behavior**
  - `WINE_DEFAULT_DEBUG_CHANNEL(mssign)`: debug channel for trace output.
  - `PvkGetCryptProv(...)` logs `FIXME`, returns `E_FAIL`.
  - `PvkPrivateKeyAcquireContextFromMemory(...)` logs `FIXME`, returns `FALSE`.
  - `PvkFreeCryptProv(...)` logs `FIXME`, no cleanup behavior.
  - `SignerSign(...)` logs `FIXME`, returns `E_NOTIMPL`.
  - `SignerSignEx(...)` logs `FIXME`, returns `E_NOTIMPL`.
  - `SignerFreeSignerContext(...)` returns `S_OK` unconditionally.
- **Dependencies**
  - Win32/Wine headers: `windef.h`, `winbase.h`, `wincrypt.h`, `wine/debug.h`, `wine/mssign.h`.
  - Crypto/signing types: `HCRYPTPROV`, `SIGNER_*`, `CRYPT_ATTRIBUTES`, `SIGNER_CONTEXT`.
- **Integration role**
  - Provides callable ABI endpoints so apps can load/resolve symbols, but functional signing/key-management is largely absent.
- **Risks**
  - Functional no-op/stub behavior can cause silent workflow failures if callers do not handle `E_NOTIMPL`/`E_FAIL`.
  - `SignerFreeSignerContext` always succeeding without freeing may mask lifecycle bugs.
  - In `SignerSignEx` `FIXME` args appear inconsistent: final logged pointer is `signer_cert` instead of `signer_context` (likely logging bug).
- **Study notes**
  - Trace callers that treat success/failure loosely; these stubs may create hard-to-diagnose compatibility issues.
  - Implementation priority likely: `SignerSignEx` path and PVK context acquisition APIs, since they gate core signing flows.

