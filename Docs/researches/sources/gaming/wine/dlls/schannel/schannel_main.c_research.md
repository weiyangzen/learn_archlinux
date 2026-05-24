# Research: sources/gaming/wine/dlls/schannel/schannel_main.c

Source group: `group-019405-f9afac47326d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/schannel/Makefile.in`
- **Purpose**: Build definition for Wine’s `schannel.dll` module.
- **Important symbols/config**: `MODULE = schannel.dll`, `IMPORTS = secur32`, `EXTRADLLFLAGS = -Wb,--prefer-native`, `VER_PRODUCTVERSION = 5,1,2600,2180`, `SOURCES = lsamode.c schannel_main.c usermode.c`.
- **Dependencies**: Hard build/runtime dependency on `secur32` for forwarded SSPI entry points.
- **Integration role**: Assembles a thin Schannel provider shim DLL that exposes Schannel-facing exports while leaning on `secur32` and minimal local init functions.
- **Risks**: `--prefer-native` can bias toward native DLL behavior and hide/influence Wine-side implementation gaps; fixed product version may affect app compatibility checks.
- **Study notes**: This file confirms the module is intentionally small and mostly glue/dispatch, not a full TLS stack implementation.

### `sources/gaming/wine/dlls/schannel/lsamode.c`
- **Purpose**: Implements LSA-mode initialization and package metadata callbacks for the Schannel security provider.
- **Important symbols/config**: `SpGetInfoUnified`, `SpGetInfoSChannel`, `secPkgFunctionTable[2]`, `SpLsaModeInitialize`; capability flags include mutual auth, integrity/privacy, stream, impersonation; `cbMaxToken = 0x4000`; names `UNISP_NAME_W` and `SCHANNEL_NAME_W`.
- **Dependencies**: SSPI/LSA headers (`sspi.h`, `ntsecapi.h`, `ntsecpkg.h`, `schannel.h`) and Wine debug infra.
- **Integration role**: Registers two security package tables with LSA (`*pcTables = 2`) and advertises package properties, but leaves almost all operational callbacks `NULL`.
- **Risks**: Functional surface is largely unimplemented in LSA mode (many `NULL` handlers); callers expecting real credential/context operations may fail or rely on alternate paths.
- **Study notes**: Key architectural signal is “metadata-present, logic-minimal.” Compare with real Windows/complete Wine providers to map missing function-table coverage.

### `sources/gaming/wine/dlls/schannel/schannel.spec`
- **Purpose**: Export map for `schannel.dll`, defining forwarding/stub behavior per API entry.
- **Important symbols/config**: Most SSPI APIs are forwarded to `secur32.*` (e.g., `AcceptSecurityContext`, `InitializeSecurityContext*`, `QueryContextAttributes*`); local exports include `SpLsaModeInitialize`, `SpUserModeInitialize`, `SslEmptyCacheA/W`; several SSL helper APIs are `@ stub` (`SslCrackCertificate`, `SslGenerateKeyPair`, etc.).
- **Dependencies**: Strong linkage contract with `secur32` for core behavior; ABI governed by stdcall signatures in this spec.
- **Integration role**: Central dispatch contract determining which calls are handled locally vs delegated to `secur32`.
- **Risks**: Stubbed SSL APIs can break apps that call legacy Schannel helper functions directly; forwarding correctness depends on signature parity and `secur32` behavior.
- **Study notes**: This is the fastest file for compatibility triage: unsupported APIs are explicitly visible as `stub`.

### `sources/gaming/wine/dlls/schannel/schannel_main.c`
- **Purpose**: Provides local implementations for cache-related Schannel exports.
- **Important symbols/config**: `SslEmptyCacheA`, `SslEmptyCacheW`; both log `FIXME` and return `TRUE`.
- **Dependencies**: Wine debug macros (`FIXME`, `debugstr_a/w`), Win32 base types.
- **Integration role**: Satisfies export presence for cache APIs while currently acting as no-op success paths.
- **Risks**: Returning success without real cache clearing may cause stale-session/certificate-state issues and mask app expectations during debugging.
- **Study notes**: Behavior is intentionally permissive for compatibility but not semantically complete; good candidate for future correctness work.

### `sources/gaming/wine/dlls/schannel/usermode.c`
- **Purpose**: Implements user-mode SSPI package initialization for Schannel.
- **Important symbols/config**: `secPkgUserTables[2]` with all callbacks `NULL`; `SpUserModeInitialize` validates `LsaVersion == SECPKG_INTERFACE_VERSION`, then returns package/user table pointers and `*pcTables = 2`.
- **Dependencies**: SSPI security package headers (`sspi.h`, `ntsecapi.h`, `ntsecpkg.h`) and Wine debug channel.
- **Integration role**: Exposes user-mode package registration entry point required by SSPI plumbing, but with no concrete user-mode operations.
- **Risks**: Strict version check may reject some callers; null user-mode callback table means feature gaps for signature/seal/context operations if not serviced elsewhere.
- **Study notes**: Together with `lsamode.c`, this confirms dual-package registration scaffolding exists, while functional work is delegated/stubbed rather than implemented here.

