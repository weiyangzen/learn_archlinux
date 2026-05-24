# Research: sources/gaming/wine/dlls/authz/Makefile.in

Source group: `group-018488-725e6b0c3426`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/authz/Makefile.in`
- **Purpose**: Build definition for Wine’s `authz.dll` module.
- **Important configuration**:
  - `MODULE = authz.dll`: names the produced DLL.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: requests Wine loader preference for a native Windows `authz.dll` when available.
  - `SOURCES = authz.c`: only one C translation unit is compiled.
- **Dependencies**: Build-time dependency is minimal and local (`authz.c` only); runtime behavior depends on Wine DLL loading policy due to `--prefer-native`.
- **Integration role**: Connects this DLL into Wine’s build/export pipeline and controls native-vs-builtin resolution behavior.
- **Risks**:
  - Native-preference can hide builtin implementation gaps during some runs while creating environment-dependent behavior.
  - Single-source layout suggests limited internal modularity and likely incomplete feature set.
- **Study notes**:
  - Cross-check how often tests run with builtin vs native override to avoid false confidence.
  - Verify whether this flag is consistent with neighboring security-related DLLs.

## `sources/gaming/wine/dlls/authz/authz.c`
- **Purpose**: Skeleton implementation of AUTHZ APIs for Wine; currently a stub layer.
- **Important symbols**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(authz)`: enables categorized debug logging.
  - Implemented entry points (all stubs):  
    `AuthzInitializeResourceManager`, `AuthzFreeResourceManager`, `AuthzInstallSecurityEventSource`, `AuthzAccessCheck`, `AuthzFreeContext`, `AuthzInitializeContextFromSid`, `AuthzInitializeContextFromToken`.
- **Behavior pattern**:
  - Each function logs via `FIXME(...)`, sets `SetLastError(ERROR_CALL_NOT_IMPLEMENTED)`, returns `FALSE`.
- **Dependencies**:
  - Wine/Win32 headers: `windef.h`, `winbase.h`, `authz.h`.
  - Wine debug infra: `wine/debug.h`, `debugstr_w`.
- **Integration role**: Provides ABI-visible AUTHZ exports so applications can link/load, but functional authorization logic is absent.
- **Risks**:
  - Any caller requiring real access-check/context semantics will fail at runtime.
  - Security-sensitive code paths may degrade unexpectedly if apps do not handle `ERROR_CALL_NOT_IMPLEMENTED`.
  - Diagnostic output may be noisy due to pervasive `FIXME`.
- **Study notes**:
  - Prioritize `AuthzAccessCheck` and context initialization for incremental implementation impact.
  - Track expected Windows semantics for handles/lifetime and `LUID`/SID/token flows before coding.

## `sources/gaming/wine/dlls/authz/authz.spec`
- **Purpose**: Export map for `authz.dll`, defining callable ABI surface and calling conventions.
- **Important symbols/configuration**:
  - Mixed exports:
    - `@ stdcall ...` for several functions implemented in `authz.c` (and expected argument layouts).
    - `@ stub ...` for many unimplemented AUTHZ/Authzi APIs.
  - Includes both public `Authz*` and internal/auxiliary `Authzi*` names.
- **Dependencies**:
  - Must stay in sync with C implementations and declared prototypes.
  - Loader/linker behavior depends on this file for symbol availability.
- **Integration role**: Declares what applications can import from Wine’s `authz.dll`, even when functions are only stubbed.
- **Risks**:
  - Spec/prototype drift can cause ABI bugs (stack/calling convention mismatches).
  - Large stubbed surface may satisfy load-time imports but fail at first functional call.
- **Study notes**:
  - Validate `stdcall` signatures against Windows definitions when implementing new APIs.
  - Keep a checklist pairing each non-stub export with concrete tests and C-side implementation status.

