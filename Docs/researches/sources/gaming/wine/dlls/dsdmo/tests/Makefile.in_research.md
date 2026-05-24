# Research: sources/gaming/wine/dlls/dsdmo/tests/Makefile.in

Source group: `group-018787-58920cf846dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dsdmo/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `dsdmo.dll` and its build inputs.

**Important symbols/configuration**
- `TESTDLL = dsdmo.dll`: binds this test to the DirectSound DMO implementation target.
- `IMPORTS = dmoguids uuid msdmo ole32`: links against GUID definitions, COM UUID support, DMO core interfaces, and COM runtime.
- `SOURCES = dsdmo.c`: single test source file.

**Dependencies**
- Build-time/test-link deps: `dmoguids`, `uuid`, `msdmo`, `ole32`.
- Implies COM + DMO test runtime expectations.

**Integration role**
- Registers this test in Wine’s test build system so `dsdmo.c` gets compiled and run in the dlls test suite.

**Risks**
- Missing/incorrect imports would cause unresolved symbols for GUIDs or COM/DMO APIs.
- Very minimal file; most behavioral risk lives in `dsdmo.c`.

**Study notes**
- Treat this as wiring metadata; behavior and compatibility assertions are entirely in the C test file.

---

### FILE: `sources/gaming/wine/dlls/dsdmo/tests/dsdmo.c`

**Purpose**
- Conformance/regression tests for Wine’s DirectSound DMO effect COM objects (creation, aggregation, interface identity, media type validation, and effect parameter defaults/range handling).

**Important symbols/configuration**
- `test_iid`, `outer_ref`, `outer_vtbl`, `test_outer`: custom outer `IUnknown` used to verify COM aggregation behavior.
- `get_refcount()`: helper to probe COM refcount via AddRef/Release pair.
- `test_aggregation()`: asserts correct inner/outer `IUnknown` semantics and QI routing under aggregation.
- `test_interfaces()`: ensures each effect object exposes expected interfaces and preserves COM identity across QI.
- `build_pcm_format()`: utility to construct `WAVEFORMATEX`.
- `test_media_types()`: exhaustive checks of accepted/rejected audio format combinations and input/output type matching constraints.
- `test_*_parameters()` functions: validate default parameter values and selected argument validation for each DSFX class.
- `START_TEST(dsdmo)`: orchestrates all CLSID/IID combinations, initializes COM (`CoInitializeEx(..., COINIT_MULTITHREADED)`), runs tests, uninitializes COM.

**Dependencies**
- Windows multimedia/COM headers: `dmo.h`, `medparam.h`, `dsound.h`, `mmreg.h`, `mmsystem.h`, plus Wine test harness.
- Runtime COM activation via `CoCreateInstance`.
- GUID/IID constants from DirectSound FX and DMO ecosystems.

**Integration role**
- Acts as executable specification for expected Windows-compatible behavior in Wine’s `dsdmo` implementation.
- Guards against regressions in:
  - COM lifetime/identity and aggregation.
  - Interface surface consistency (`IMediaObject`, `IMediaObjectInPlace`, `IMediaParams`, `IMediaParamInfo`, effect-specific interfaces).
  - Audio media-type acceptance rules.
  - Parameter default values and validation paths.

**Risks**
- `todo_wine` assertions indicate known gaps vs Windows; behavior may change as Wine improves, so test expectations can flip.
- Float equality checks (`==` on defaults) are strict; cross-implementation precision differences could cause brittleness.
- Aggregation tests depend on nuanced COM semantics; implementation shortcuts can easily break these cases.
- Media type matrix is broad but still bounded (sample rates, depths, channels); unsupported edge formats may remain untested.

**Study notes**
- High-value reading order: `START_TEST` -> `test_aggregation` -> `test_interfaces` -> `test_media_types` -> per-effect parameter tests.
- This file doubles as interoperability documentation: accepted HRESULTs (`S_OK`, `DMO_E_TYPE_NOT_ACCEPTED`, `E_INVALIDARG`, `E_NOINTERFACE`) define expected contract boundaries.
- `GUID_DSFX_WAVES_REVERB` special-case skip for 8-bit PCM reflects documented product behavior and is a useful compatibility clue.

