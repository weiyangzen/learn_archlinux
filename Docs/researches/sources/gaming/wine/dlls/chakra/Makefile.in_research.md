# Research: sources/gaming/wine/dlls/chakra/Makefile.in

Source group: `group-018512-5203ee268f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/chakra/Makefile.in`

- **Purpose**: Declares a Wine DLL module build target `chakra.dll`.
- **Important symbols/config**:
  - `MODULE = chakra.dll`
  - `SOURCES = chakra.c` (single translation unit)
- **Dependencies**: Build-time dependency is only `chakra.c` from this directory; runtime/export behavior is defined elsewhere (`chakra.spec`).
- **Integration role**: Minimal build wiring so the Chakra DLL can be produced and linked into Wine’s DLL set.
- **Risks**: Single-source module with mostly stubbed exports means successful build does not imply usable Chakra functionality.
- **Study notes**: Pair with `chakra.spec` to understand ABI surface and with `chakra.c` for implemented entry points.

## `sources/gaming/wine/dlls/chakra/chakra.c`

- **Purpose**: Initial stub implementation for Wine’s Chakra DLL.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(chakra)` enables channel-scoped Wine debug logging.
  - `HRESULT WINAPI DllGetClassObject(...)` is implemented as a stub.
  - `FIXME(...)` logs CLSID/IID requests via `debugstr_guid`.
  - Returns `CLASS_E_CLASSNOTAVAILABLE`.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `wine/debug.h`.
  - Uses COM types (`REFCLSID`, `REFIID`, `HRESULT`) and Wine debug helpers.
- **Integration role**: Provides at least one COM-style DLL entry point expected by the export table; currently indicates class factory is unavailable.
- **Risks**:
  - Any consumer expecting actual COM class objects will fail deterministically.
  - Only one explicit implementation in this file suggests broad runtime non-functionality despite large export list.
- **Study notes**: This is a scaffold state; next implementation milestones are likely `DllCanUnloadNow`/register functions and selected `Js*` APIs.

## `sources/gaming/wine/dlls/chakra/chakra.spec`

- **Purpose**: Defines the DLL export table/ABI for `chakra.dll` in Wine.
- **Important symbols/config**:
  - Large set of `@ stub` exports for ChakraCore-like APIs (`Js*`, heap/GC helpers, runtime control, parsing/execution).
  - Private stdcall exports:
    - `DllCanUnloadNow`
    - `DllGetClassObject(ptr ptr ptr)`
    - `DllRegisterServer`
    - `DllUnregisterServer`
- **Dependencies**:
  - Tied to Wine spec/build system for generating exports.
  - Must stay consistent with implemented functions in C sources.
- **Integration role**: Establishes binary compatibility surface so applications can link/load expected Chakra symbols, even when behavior is unimplemented.
- **Risks**:
  - Extensive stubbing can mask missing functionality until runtime paths are exercised.
  - Signature drift between `.spec` and C implementations can cause calling convention or load-time issues.
- **Study notes**:
  - Prioritize mapping which `Js*` symbols are most commonly required by target apps.
  - Compare against real Chakra/ChakraCore API sets to identify critical gaps and required semantics.

