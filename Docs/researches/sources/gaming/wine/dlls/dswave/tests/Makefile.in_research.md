# Research: sources/gaming/wine/dlls/dswave/tests/Makefile.in

Source group: `group-018798-694ae851fbcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dswave/tests/Makefile.in`

- **Purpose**: Declares the Wine test module build inputs for `dswave` tests.
- **Important configuration**
  - `TESTDLL = dswave.dll`: binds tests to the `dswave` test DLL target.
  - `IMPORTS = ole32`: explicit COM runtime dependency (`CoCreateInstance`, COM init/uninit paths in tests).
  - `SOURCES = dswave.c`: single test source file.
- **Dependencies**: Wine build/test harness conventions plus `ole32` import.
- **Integration role**: Minimal glue that registers this test with Wine’s test build pipeline.
- **Risks**
  - Missing `ole32` import would break COM-linked test paths.
  - Single-source declaration means any new test file must be added here or it will be omitted.
- **Study notes**: This file is purely build metadata; behavior expectations live entirely in `dswave.c`.

### FILE: `sources/gaming/wine/dlls/dswave/tests/dswave.c`

- **Purpose**: Behavioral conformance tests for DirectMusic `CLSID_DirectSoundWave` COM object in Wine, including interface support, refcount behavior, and RIFF descriptor parsing.
- **Important symbols and logic**
  - `missing_dswave()`: probes object availability; skips suite if class cannot be instantiated.
  - `test_COM()`: validates COM creation semantics:
    - rejects aggregation (`CLASS_E_NOAGGREGATION`),
    - rejects invalid RIID (`E_NOINTERFACE`),
    - checks shared refcount behavior across `IDirectMusicObject`, `IPersistStream`, `IUnknown`,
    - probes private interface `IID_IDirectMusicWavePRIVATE` under `todo_wine`,
    - confirms unsupported segment interfaces return `E_NOINTERFACE`.
  - `struct chunk`, `CHUNK_HDR_SIZE`, `gen_riff_stream()`: in-memory RIFF stream generator used to feed parser test cases.
  - `test_parsedescriptor()`: verifies `IDirectMusicObject_ParseDescriptor` behavior across:
    - empty/wrong-form RIFF,
    - null-argument handling,
    - recognized descriptor chunks (`GUID`, `VERSION`, `INFO/INAM`),
    - duplicate chunk precedence/accumulation in `dwValidData`.
  - `test_dswave()`: `IPersistStream` contract checks:
    - class ID must match `CLSID_DirectSoundWave`,
    - `IsDirty -> S_FALSE`,
    - `GetSizeMax` and `Save` currently `E_NOTIMPL`.
  - `START_TEST(dswave)`: COM lifecycle (`CoInitialize/CoUninitialize`) and ordered test execution.
- **Dependencies**
  - COM/OLE: `ole2.h`, `CoCreateInstance`, `CreateStreamOnHGlobal`, `IStream`.
  - DirectMusic headers: `dmusici.h`, `dmusicf.h` for CLSIDs/IIDs/FOURCC constants and `DMUS_OBJECTDESC`.
  - Wine test framework: `wine/test.h` (`ok`, `skip`, `todo_wine`).
- **Integration role**: Guards Wine’s `dswave` implementation against regressions by encoding native-compatible HRESULTs, interface map expectations, and parser outcomes.
- **Risks**
  - `gen_riff_stream()` uses fixed `char riff[1024]`; future larger synthetic chunk sets could overflow if expanded without bounds checks.
  - Some assertions are `todo_wine`, signaling known divergence from Windows behavior.
  - A disabled null-stream test notes native crash behavior; this area is fragile and platform-sensitive.
  - Refcount assertions are strict and can become brittle if implementation internals change while still being externally valid.
- **Study notes**
  - `dwValidData` bitmask checks are central for understanding what metadata `dswave` actually surfaces.
  - RIFF test vectors (`alldesc`, `dupes`, `empty`, `inam`) are a compact map of supported vs ignored chunks.
  - The test intentionally contrasts `UNFO` vs `INFO` list handling for `INAM` name extraction.

