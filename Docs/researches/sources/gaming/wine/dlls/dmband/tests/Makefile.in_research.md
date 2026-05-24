# Research: sources/gaming/wine/dlls/dmband/tests/Makefile.in

Source group: `group-018753-2a58ea913b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dmband/tests/Makefile.in`
- **Purpose**: Build definition for the `dmband` Wine unit-test DLL.
- **Important symbols/configuration**:
  - `TESTDLL = dmband.dll`: test target name.
  - `IMPORTS = oleaut32 ole32 uuid`: links COM/OLE + GUID support needed by tests.
  - `SOURCES = dmband.c`: single test source file.
- **Dependencies**:
  - Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
  - Windows COM/OLE libraries via Wine import mapping.
- **Integration role**:
  - Registers this test unit in Wine’s DLL test matrix for `dmband`.
- **Risks**:
  - Minimal; mostly build wiring. Incorrect `IMPORTS` would surface as link/runtime COM failures.
- **Study notes**:
  - This file indicates tests are intentionally COM-heavy and GUID-driven.

---

### `sources/gaming/wine/dlls/dmband/tests/dmband.c`
- **Purpose**: Conformance/regression tests for `dmband` components (`DirectMusicBand`, `DirectMusicBandTrack`) in Wine, especially COM semantics, track parameter behavior, and descriptor parsing.
- **Important symbols/configuration**:
  - `DEFINE_GUID(IID_IDirectMusicBandTrackPrivate, ...)`: private interface probe for band track.
  - `missing_dmband()`: guard to skip tests when component unavailable.
  - Test blocks:
    - `test_COM()`: `CLSID_DirectMusicBand` aggregation rejection, invalid RIID behavior, shared refcount across interfaces.
    - `test_COM_bandtrack()`: same checks for `CLSID_DirectMusicBandTrack`, including `todo_wine` private interface expectation.
    - `test_dmband()`: `IPersistStream` behavior on band object (`GetClassID`/`GetSizeMax`/`Save` not implemented; `IsDirty == S_FALSE`).
    - `test_bandtrack()`: `IDirectMusicTrack8` API contract checks (`Init`, `Play`, `GetParam`, `SetParam`, support matrix for many GUID param types, notification/clone/compose/join semantics, persist class ID).
    - `test_parsedescriptor()`: RIFF descriptor parsing via synthetic streams and validation flags (`DMUS_OBJ_*` combinations, wrong-form error handling, duplicate chunk behavior).
  - Helpers:
    - `struct chunk`, `CHUNK_HDR_SIZE`, `gen_riff_stream()`: builds RIFF/LIST/chunk streams in-memory for parser tests.
  - Entry point:
    - `START_TEST(dmband)`: `CoInitializeEx(COINIT_MULTITHREADED)`, skip-if-missing, run all tests, `CoUninitialize`.
- **Dependencies**:
  - Wine test framework (`wine/test.h`, `ok`, `todo_wine`, `skip`).
  - COM/OLE APIs (`CoCreateInstance`, `CreateStreamOnHGlobal`, `IStream_*`).
  - DirectMusic headers/interfaces (`dmusici.h`, `dmusicf.h`, `dmplugin.h`) and CLSID/IID/GUID constants.
- **Integration role**:
  - Acts as executable spec for current Wine behavior vs native/expected DirectMusic behavior.
  - `todo_wine` markers document known compatibility gaps targeted for future implementation.
- **Risks**:
  - Refcount assertions are strict and implementation-sensitive; internal refactoring can break tests even if externally correct.
  - `gen_riff_stream()` uses fixed `char riff[1024]` and shallow nesting stack (`sizes[4]`): safe for current vectors but fragile for expanded test data.
  - Some assertions encode nuanced/legacy behavior (e.g., `GetParam` returned time semantics), which can be misread as API guarantees without historical context.
- **Study notes**:
  - `GUID_BandParam` is the only deeply exercised functional param path; many “supported” GUIDs still return `DMUS_E_GET_UNSUPPORTED` for `GetParam`.
  - Observed quirk explicitly documented by test: returned `mt` from `GetParam` is “not a relative time”.
  - Descriptor parsing expectations include non-obvious flag coupling: category chunk implies `DMUS_OBJ_DATE`.
  - UNFO vs INFO list handling is intentionally differentiated (`INAM` in UNFO sets name; INFO does not in this test).

