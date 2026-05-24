# Research: sources/gaming/wine/dlls/dmcompos/tests/Makefile.in

Source group: `group-018755-9b64da89a983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dmcompos/tests/Makefile.in`

### Purpose
Build definition for the `dmcompos` Wine test DLL.

### Important symbols/configuration
- `TESTDLL = dmcompos.dll`: test target module.
- `IMPORTS = ole32`: links COM runtime dependency needed by tests (`CoCreateInstance`, `CoInitialize`).
- `SOURCES = dmcompos.c`: single test source file.

### Dependencies
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- `ole32` import for COM APIs.

### Integration role
- Registers this test binary in Wine’s test harness so `dmcompos` COM behavior tests run in CI/regression workflows.

### Risks
- Minimal file-level risk; wrong `IMPORTS` or source listing would cause build/link failures or missing test coverage.

### Study notes
- This file confirms tests are intentionally COM-focused (explicit `ole32` import).
- No conditional build flags here; behavior differences are handled in C tests via `todo_wine`, `skip`, and runtime HRESULT checks.

---

## `sources/gaming/wine/dlls/dmcompos/tests/dmcompos.c`

### Purpose
Comprehensive conformance/regression tests for Wine’s `dmcompos` DirectMusic COM classes:
- `DirectMusicComposer`
- `DirectMusicChordMap`
- `DirectMusicTemplate`
- `DirectMusicChordMapTrack`
- `DirectMusicSignPostTrack`

It validates COM creation/query/refcount rules, track method HRESULT contracts, `IPersistStream` behavior, and descriptor parsing from RIFF streams.

### Important symbols/configuration
- `missing_dmcompos()`: probes `CLSID_DirectMusicComposer`; gates whole suite with `skip`.
- `DEFINE_GUID(GUID_NULL,...)`: local fallback GUID used in stream generation/assertions.
- Test blocks:
  - `test_COM*()` family: aggregation rejection (`CLASS_E_NOAGGREGATION`), invalid RIID (`E_NOINTERFACE`), cross-interface refcount consistency.
  - `test_chordmap()`: `IPersistStream::GetClassID`, expected partial/unimplemented persistence methods.
  - `test_chordmaptrack()` / `test_signposttrack()`: `IDirectMusicTrack8` behavior map, including supported vs unsupported GUID params and `E_NOTIMPL`/`E_POINTER` contracts.
  - `test_parsedescriptor()`: validates `IDirectMusicObject_ParseDescriptor()` semantics on crafted RIFF forms/chunks.
- `todo_wine` markers: known Wine/Windows divergence or unimplemented areas (notably `DirectMusicTemplate`, selected Track8 calls).
- `gen_riff_stream()`: key helper synthesizing RIFF/LIST/chunk payloads for parser tests.

### Dependencies
- COM/OLE: `ole2.h`, `CoInitialize`, `CoCreateInstance`, `IStream`, `CreateStreamOnHGlobal`.
- DirectMusic interfaces/constants: `dmusici.h`, `dmusicf.h` (CLSID/IID/GUID/FOURCC/HRESULT codes).
- Wine test framework: `wine/test.h` (`ok`, `skip`, `win_skip`, `todo_wine`, `broken`).

### Integration role
- Acts as executable specification for `dmcompos` behavior in Wine.
- Encodes expected HRESULT-level compatibility with native Windows, guiding implementation and preventing regressions during refactors.
- `todo_wine` sections provide implementation backlog signals without hard-failing CI.

### Risks
- Refcount assertions are strict and brittle if implementation legitimately changes lifetime internals (even if API behavior remains acceptable).
- Some tests rely on current Windows quirks (`broken(...)`, disabled crash path in `if (0)`), which can drift across OS versions.
- `gen_riff_stream()` uses fixed buffer (`char riff[1024]`) and shallow nesting stack (`sizes[4]`): safe for current vectors but fragile for future expanded test payloads.
- Potential false confidence in partially implemented components due to `todo_wine` pass-through.
- `DEFINE_GUID(GUID_NULL,...)` shadowing could conflict if headers/toolchains also define it differently.

### Study notes
- Good map of expected COM class surface and negative-path contracts for DirectMusic composition objects.
- `test_parsedescriptor()` is especially useful to understand which descriptor chunks are currently honored (`DMUS_OBJ_CLASS`, `DMUS_OBJ_OBJECT`) and which are ignored.
- Unsupported GUID matrix in `test_chordmaptrack()` documents intended error taxonomy:
  - `IsParamSupported` -> `DMUS_E_TYPE_UNSUPPORTED`
  - `GetParam` -> `DMUS_E_GET_UNSUPPORTED`
  - `SetParam` -> `DMUS_E_SET_UNSUPPORTED`
- Entry point `START_TEST(dmcompos)` shows full runtime sequencing and global COM lifecycle (`CoInitialize`/`CoUninitialize`).

