# Research: sources/gaming/wine/dlls/msvcm90/msvcm90.spec

Source group: `group-019134-cec1799a00f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcm90/Makefile.in`

- **Purpose:** Declares the Wine build recipe for `msvcm90.dll` (MSVC 9.0 C++ runtime-facing DLL shim layer).
- **Important symbols/configuration:**
- `MODULE = msvcm90.dll`: target DLL name.
- `PARENTSRC = ../msvcm80`: reuses source/build logic from the `msvcm80` directory.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: loader preference is native DLL when available.
- `SOURCES = msvcm_main.c`: only one local source file is compiled in this module.
- **Dependencies:** Build-time dependency on shared parent implementation in `../msvcm80`; runtime behavior depends on Wine loader native/builtin resolution policy.
- **Integration role:** Thin versioned wrapper module in Wine’s VC runtime compatibility stack, likely delegating most behavior to shared CRT-support code while exposing v90-specific binary identity.
- **Risks:**
- `--prefer-native` can mask builtin behavior differences and make repro/debug environment-dependent.
- Single-source local implementation increases coupling to parent source assumptions.
- **Study notes:** Compare this file with sibling VC runtime makefiles (`msvcm80`, `msvcm100`) to map version strategy and determine what is actually version-specific vs inherited.

## FILE: `sources/gaming/wine/dlls/msvcm90/msvcm90.spec`

- **Purpose:** Defines exported symbols/ABI for `msvcm90.dll`; this is the contract Wine exposes to Windows binaries expecting MSVC9 C++ runtime and CRT helper entrypoints.
- **Important symbols/configuration:**
- Export types are mostly `@ stub`, with a small implemented subset via `@ cdecl ... <implementation_name>`.
- Implemented `CrtImplementationDetails_*` exports include:
- `DoDllLanguageSupportValidation`
- `RegisterModuleUninitializer`
- `ThrowModuleLoadException` (including inner overload)
- `ThrowNestedModuleLoadException`
- Arch-specific mangled names are split with `-arch=win32` / `-arch=win64`.
- Many exports map to C++ stdlib/runtime internals (`ios_base`, `locale`, `_Lockit`, `_Mutex`, stream globals, conversion helpers, handlers like `_set_new_handler`).
- Includes a non-stub plain cdecl export: `__setusermatherr_m(ptr)`.
- **Dependencies:** Relies on Wine’s spec-file export mechanism, calling convention handling, name decoration fidelity, and companion C implementations (e.g., in `msvcm_main.c` / parent sources).
- **Integration role:** Primarily an ABI surface placeholder to satisfy loader/linker/runtime symbol resolution for apps built against VC9; partial implementation focuses on managed/CRT module load exception paths.
- **Risks:**
- Heavy stub coverage means many code paths are unimplemented and can fail at runtime when touched.
- C++ name-mangling/calling-convention mismatch risk is high; incorrect signatures can cause subtle crashes.
- Behavior drift across x86/x64 possible if paired exports are not kept semantically aligned.
- **Study notes:**
- Prioritize identifying which stubs are exercised by target applications (import tables + runtime traces).
- Diff against native `msvcm90.dll` export list to validate completeness/signature accuracy.
- Track implemented vs stubbed symbols as a compatibility matrix to guide incremental implementation work.

