# Research: sources/gaming/wine/dlls/mapi32/tests/mapi32_test.h

Source group: `group-018991-d4afbaf291ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mapi32/tests/Makefile.in`
- **Purpose:** Defines the Wine test module for `mapi32` and which test sources are compiled.
- **Important symbols/config:** `TESTDLL = mapi32.dll`, `IMPORTS = advapi32`, `SOURCES = imalloc.c prop.c util.c`.
- **Dependencies:** Links against `advapi32` (needed by registry access in shared test helper logic).
- **Integration role:** Build glue that bundles the three test programs into the `mapi32` test suite.
- **Risks:** Missing/incorrect import list can cause link/runtime failures in tests that call registry APIs.
- **Study notes:** This file is the manifest for test coverage scope; adding new test source files must be reflected here.

## FILE: `sources/gaming/wine/dlls/mapi32/tests/imalloc.c`
- **Purpose:** Verifies MAPI allocator behavior (`IMalloc`) and initialization path.
- **Important symbols/config:** `pScInitMapiUtil`, `pMAPIGetDefaultMalloc`, `test_IMalloc()`, `START_TEST(imalloc)`.
- **Dependencies:** Dynamically loads `mapi32.dll`; uses `ScInitMapiUtil@4`, `MAPIGetDefaultMalloc@0`; gated by `HaveDefaultMailClient()`.
- **Integration role:** Conformance checks for COM allocator semantics and native-compatible allocation behavior (notably LocalAlloc/LocalFree assumptions).
- **Risks:** Environment-sensitive skips (no default mail client, missing exports, legacy Win9x behavior); asserts refcount behavior (`AddRef`/`Release` returning `1`) that may be implementation-specific.
- **Study notes:** Explicitly documents expected native behavior for `DidAlloc == -1` and allocator size matching `LocalSize`.

## FILE: `sources/gaming/wine/dlls/mapi32/tests/mapi32_test.h`
- **Purpose:** Shared helper to detect whether a default mail client is present before running MAPI tests.
- **Important symbols/config:** `HaveDefaultMailClient()`; checks `HKCU\SOFTWARE\Clients\Mail` then `HKLM\SOFTWARE\Clients\Mail`.
- **Dependencies:** Windows registry APIs (`RegOpenKeyExA`, `RegQueryValueExA`, `RegCloseKey`) from `advapi32`.
- **Integration role:** Common precondition gate used by all test entry points to avoid false failures on systems lacking mail client setup.
- **Risks:** Heuristic behavior for old systems (assumes possible client when keys absent); only checks presence of default value, not functional client validity.
- **Study notes:** Logic distinguishes “key absent” vs “key present but empty,” which is important for interpreting skipped tests.

## FILE: `sources/gaming/wine/dlls/mapi32/tests/prop.c`
- **Purpose:** Large conformance suite for MAPI property APIs and `IPropData` object behavior.
- **Important symbols/config:** Extensive function-pointer table (`PropCopyMore`, `UlPropSize`, `FPropContainsProp`, `FPropCompareProp`, `ScCountProps`, `ScCopyProps`, `ScRelocProps`, `CreateIProp`, etc.); `ptTypes` subset for targeted loops; `START_TEST(prop)`.
- **Dependencies:** `mapi32.dll` exports (stdcall-decorated names), MAPI allocators/init APIs, `mapitags.h`/`mapiutil.h`, shared `HaveDefaultMailClient`.
- **Integration role:** Core behavioral specification for Wine’s `mapi32` property handling, including edge-case/native-bug compatibility decisions.
- **Risks:** Partial coverage (`FIXME` notes and limited `ptTypes` in some tests), environment/provider sensitivity (explicit `MAPIInitialize` workaround to avoid native crashes), and acceptance of divergent native bug behavior in relocation-size checks.
- **Study notes:** Strong reference for expected semantics of compare/contains/find/count/copy/relocate/property-validation APIs and `IPropData` access-control/error-reporting contract.

## FILE: `sources/gaming/wine/dlls/mapi32/tests/util.c`
- **Purpose:** Tests lower-level MAPI utility helpers (byte swapping, hex/binary conversion, parsing, encoded-size math, bounded string validation).
- **Important symbols/config:** `init_function_pointers()`, tests for `SwapPword`, `SwapPlong`, `HexFromBin`/`FBinFromHex`, `UFromSz`, `UlFromSzHex`, `CbOfEncoded`, `IsBadBoundedStringPtr`.
- **Dependencies:** Dynamic `mapi32.dll` loading, `ScInitMapiUtil`/`DeinitMapiUtil`, optional `MAPIInitialize`/`MAPIUninitialize`, shared mail-client gate.
- **Integration role:** Validates utility primitives that other MAPI code paths may rely on; includes native-provider compatibility workaround for `HexFromBin` tests.
- **Risks:** Heavy reliance on export availability and runtime environment; some parser expectations are strict (e.g., leading spaces produce `0`) and can differ across implementations.
- **Study notes:** Useful as an executable spec for conversion/parsing corner cases and for understanding initialization order expectations around utility calls.

