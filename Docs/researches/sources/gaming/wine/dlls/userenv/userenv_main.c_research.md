# Research: sources/gaming/wine/dlls/userenv/userenv_main.c

Source group: `group-019562-357dd2762372`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/userenv/Makefile.in`
- **Purpose**: Build definition for `userenv.dll` in Wine.
- **Important symbols/configuration**:
  - `MODULE = userenv.dll`
  - `IMPORTS = advapi32` (explicit dependency for registry/security APIs)
  - `IMPORTLIB = userenv`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native DLL when available)
  - `SOURCES = userenv_main.c` (single implementation unit)
- **Dependencies**: Wine build system + `advapi32`; other Win32/NT APIs are used in source and resolved via standard Wine linkage.
- **Integration role**: Registers this DLL as Wine’s `userenv` implementation and export library provider.
- **Risks**: `--prefer-native` can hide Wine-side behavior differences during runtime by deferring to host/native DLL behavior.
- **Study notes**: This file is minimal; behavior analysis should focus on `userenv.spec` and `userenv_main.c`.

## `sources/gaming/wine/dlls/userenv/userenv.spec`
- **Purpose**: Export table/ABI contract for `userenv.dll`.
- **Important symbols/configuration**:
  - Named exports for profile/env APIs (`CreateEnvironmentBlock`, `GetProfilesDirectory*`, `LoadUserProfile*`, etc.).
  - Ordinal export `138` mapped to `USERENV_138` with legacy signature.
  - Includes policy/GPO and app-container related entry points (`GetAppliedGPOListW`, `CreateAppContainerProfile`).
- **Dependencies**: Must stay ABI-compatible with Windows calling conventions/signatures.
- **Integration role**: Defines what external programs can call; links runtime calls to C implementations in `userenv_main.c`.
- **Risks**: Many exported functions exist but are stubbed in C; callers may succeed/fail differently than on Windows depending on function.
- **Study notes**: Use this file as the checklist for implementation completeness and test coverage.

## `sources/gaming/wine/dlls/userenv/userenv_main.c`
- **Purpose**: Partial implementation of Windows `userenv.dll`, mainly environment-block creation and profile-directory queries.
- **Important symbols/configuration**:
  - Core helpers: `get_reg_value`, `set_env_var`, `set_registry_variables`, `set_wow64_environment`.
  - Implemented/partially working paths:
    - `CreateEnvironmentBlock` builds env from machine/user registry hives, token SID/account lookup, WOW64 program files vars, computer name.
    - `DestroyEnvironmentBlock` via `RtlDestroyEnvironment`.
    - `GetProfilesDirectoryA/W`, `GetUserProfileDirectoryA/W`.
    - `ExpandEnvironmentStringsForUserA/W` currently proxies to process env expansion.
  - Stubbed or incomplete APIs:
    - `GetDefaultUserProfileDirectory*`, `GetAllUsersProfileDirectory*`, `UnloadUserProfile`, `CreateAppContainerProfile`, `GetAppliedGPOListW`, `USERENV_138`, and others with `FIXME`.
- **Dependencies**:
  - Registry APIs (`RegOpenKeyEx*`, `RegQueryValueEx*`, `RegEnumValueW`)
  - Token/SID/account APIs (`GetTokenInformation`, `LookupAccountSidW`, `ConvertSidToStringSidW`)
  - NTDLL-style env/string APIs (`RtlCreateEnvironment`, `RtlExpandEnvironmentStrings_U`, `RtlSetEnvironmentVariable`)
  - WOW64/process APIs (`IsWow64Process`, `GetComputerNameW`)
- **Integration role**: Supplies enough userenv behavior for apps that need environment/profile path setup, but not full policy/profile lifecycle behavior.
- **Risks**:
  - **Semantic gaps**: many stubs return failure or placeholder success, causing runtime incompatibility.
  - **Token handling gap**: `ExpandEnvironmentStringsForUser*` ignores `hToken`; expansion is not user-token-specific.
  - **Potential logic issue**: `set_registry_variables` takes a `type` parameter but does not use it; since callers invoke it twice (`REG_SZ` and `REG_EXPAND_SZ`), variables may be redundantly processed (notably `PATH` concatenation behavior merits verification).
  - **Behavior fidelity**: profile loading/unloading and policy APIs are not truly implemented.
- **Study notes**:
  - Highest-value validation target is `CreateEnvironmentBlock` parity vs Windows (machine + user env merge order, PATH behavior, WOW64 vars).
  - Stub reduction priority should follow `userenv.spec` exports used by real apps: policy/GPO, profile load/unload, and app-container profile creation.


