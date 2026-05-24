# Research: sources/gaming/wine/dlls/devenum/tests/Makefile.in

Source group: `group-018733-7c8c2057ba04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/devenum/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `devenum` and builds a single test source file.

**Important symbols/configuration**
- `TESTDLL = devenum.dll`: binds this test to the `devenum` test target.
- `IMPORTS = advapi32 dsound msdmo msvfw32 oleaut32 ole32 winmm`: explicit runtime link dependencies for registry/audio/COM/DMO/VfW coverage.
- `SOURCES = devenum.c`: only one compilation unit drives all tests.

**Dependencies**
- Windows multimedia + COM stacks via imported DLLs.
- Wine test framework conventions (`START_TEST`, `ok`, `skip`) from source file.

**Integration role**
- Build-system entry point that ensures the broad API surface in `devenum.c` can link and run in Wine CI/local test runs.

**Risks**
- Tight coupling to many subsystem DLLs means failures can come from unrelated platform gaps (audio stack, registry access, DMO/VfW availability), not only `devenum` logic.

**Study notes**
- This file signals test scope breadth immediately: audio devices, DirectShow/DMO/VfW, registry-backed moniker/property behavior.

---

## FILE: `sources/gaming/wine/dlls/devenum/tests/devenum.c`

**Purpose**
- End-to-end conformance tests for device enumeration/moniker behavior around `CLSID_SystemDeviceEnum` and `CLSID_CDeviceMoniker`.
- Validates parse/display names, property bag read/write semantics, object binding, and category-specific device exposure.

**Important symbols/configuration**
- Core helpers/tests:
  - `test_devenum()`: enumerates categories and category members; validates moniker class (`CLSID_CDeviceMoniker`) and bind behavior.
  - `test_moniker_isequal()`: checks `IMoniker_IsEqual` symmetry and identity across same/different categories.
  - `find_moniker()`: reusable existence probe by enumerating a class and matching with `IMoniker_IsEqual`.
  - `test_register_filter()`, `test_legacy_filter()`: registration/unregistration flows via `IFilterMapper2`/`IFilterMapper`.
  - `check_display_name_()` + macro: invariant that parsed moniker display name round-trips exactly.
  - `test_directshow_filter()`, `test_codec()`, `test_dmo()`: property bag typing and persistence rules for `@device:sw:`, `@device:cm:`, `@device:dmo:` namespaces.
  - `test_dsound()`, `test_waveout()`, `test_wavein()`, `test_midiout()`, `test_vfw()`, `test_video_input()`: category-specific multimedia enumeration checks.
- Key test constants:
  - `CLSID_TestFilter` (`deadbeef-...`) as synthetic registration target.
  - `GUID_NULL` used for default DirectSound device path behavior.
- Entrypoint:
  - `START_TEST(devenum)` initializes COM, runs full suite, then `CoUninitialize()`.

**Dependencies**
- COM/DirectShow: `ICreateDevEnum`, `IEnumMoniker`, `IMoniker`, `IPropertyBag`, `IFilterMapper(2)`, `IParseDisplayName`.
- Multimedia APIs: DirectSound enumeration, wave/midi device caps/messages, VfW codec enumeration.
- DMO APIs: `DMORegister`, `DMOEnum`, `DMOUnregister`, `IMediaObject`.
- Registry behavior via property bags and explicit `RegDeleteKey*` cleanup.
- Wine test harness (`ok`, `skip`, `trace`, `broken`, `win_skip`).

**Integration role**
- Acts as a behavioral contract for Wine’s `devenum` implementation across registry-backed and dynamically generated monikers.
- Cross-validates moniker namespaces against real subsystem enumerators (DirectSound, wave, DMO, VfW, capture devices), guarding compatibility with Windows quirks.

**Risks**
- Environment-sensitive/flaky surfaces:
  - Requires installed devices/codecs/categories; many branches rely on `S_OK` from host-dependent enumerations.
  - Permission-dependent registration writes (`E_ACCESSDENIED`, `VFW_E_BAD_KEY`) alter paths.
  - OS-version divergences explicitly handled (Win8+ GUID endpoint naming; 64-bit Windows VfW absence; XP crash guard for one filter CLSID).
- Cleanup fragility:
  - Manual registry key deletion for some test-created entries; failed cleanup can pollute subsequent runs.
- Broad subsystem coupling:
  - Failures may reflect upstream API/provider differences rather than `devenum` core regressions.

**Study notes**
- The file is best read as namespace contracts:
  - `@device:sw:` (DirectShow software filters),
  - `@device:cm:` (codec/legacy/category monikers),
  - `@device:dmo:` (DMO wrapper monikers).
- Property bag type handling is strict and intentional (`VT_BSTR`/`VT_I4` accepted, mismatched types often `E_INVALIDARG`).
- `BindToObject`/`BindToStorage` null/context argument checks are part of compatibility expectations, not incidental assertions.

