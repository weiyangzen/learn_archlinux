# Research: sources/gaming/wine/dlls/dsound/tests/dsound_test.h

Source group: `group-018792-bb83e61b10b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dsound/tests/dsound8.c`

**Purpose**
- Comprehensive conformance/regression suite for `IDirectSound8` and related buffer/effects behavior in Wine.
- Validates COM semantics, device enumeration/default-device mapping, primary/secondary buffer rules, format handling, hardware buffer limits, FX/DMO pipeline behavior, and apartment side-effects.

**Important symbols / configuration**
- Core helpers/tests: `IDirectSound8_test()`, `IDirectSound8_tests()`, `test_dsound8()`, `test_primary8()`, `test_primary_secondary8()`, `test_secondary8()`.
- Device path tests: `dsenum_callback()`, `dsound8_tests()`, `test_first_device()`.
- Resource/capability tests: `test_hw_buffers()`, `test_AcquireResources()`, `test_primary_independent()`, `test_primary_flags()`.
- COM/apartment tests: `test_COM()`, `test_implicit_mta()`.
- FX/DMO harness: `test_effects()` plus fake DMO/class factory (`testdmo_*`, `dmo_*`, `dmo_cf_*`) using `testdmo_clsid`.
- Entry point: `START_TEST(dsound8)` orchestrates order (notably runs implicit-MTA test first).

**Dependencies**
- DirectSound + COM + MMDevice stack headers (`dsound.h`, `dsconf.h`, `mmdeviceapi.h`, `audioclient.h`, `propkey.h`, `devpkey.h`, `dmo.h`, `ks*.h`).
- Shared test utilities from `dsound_test.h`: format tables, `init_format()`, `test_buffer8()`, `get_hwnd()`, `check_apttype()`, constants like `BUFFER_LEN`.
- Wine test macros (`ok`, `todo_wine`, `broken`, `win_skip`, `trace`) define expected vs tolerated behavior.

**Integration role**
- Acts as the main dsound8 behavior spec for Wine’s implementation across drivers/OS variants.
- Cross-checks DirectSound API against MMDevice default endpoint GUID ordering.
- Encodes historical compatibility expectations (including “broken” and `todo_wine`) to prevent regressions while documenting known divergences.

**Risks / fragility**
- High environment sensitivity: real hardware/driver differences, VM audio stacks, no-device cases.
- Interactive audio checks (`winetest_interactive`) are manual and non-deterministic.
- Many tolerated alternative HRESULTs can mask regressions if not interpreted carefully.
- Reference-count assertions are strict and easy to break with subtle COM lifetime changes.
- Apartment-state assertions (`APTTYPE_*`) depend on COM/runtime behavior and call ordering.

**Study notes**
- Focus first on lifecycle/state transitions: uninitialized vs initialized objects, cooperative level prerequisites, primary-buffer uniqueness/scope.
- Then trace format/FX paths: `SetFormat`, `SetFX`, `GetObjectInPath`, and custom DMO type negotiation.
- Pay attention to expected error matrices (`INVALIDPARAM`, `INVALIDCALL`, `CONTROLUNAVAIL`, `NODRIVER`, etc.) as the real compatibility contract.

---

## `sources/gaming/wine/dlls/dsound/tests/dsound_test.h`

**Purpose**
- Shared test data/constants/prototypes used across dsound test binaries.

**Important symbols / configuration**
- `formats[][4]`: canonical sample-rate/bit-depth/channel combinations (plus legacy `WAVE_FORMAT_*` flags where applicable).
- `format_tags[]`: tests both `WAVE_FORMAT_PCM` and `WAVE_FORMAT_IEEE_FLOAT`.
- Timing constants: `TIME_SLICE` and `BUFFER_LEN` influence buffer service/playback test behavior.
- Apartment probe support: `struct apt_data`, `APTTYPE_UNITIALIZED` alias.
- Shared externs: `init_format()`, `test_buffer()`, `test_buffer8()`, `format_string()`, `check_apttype()`, etc.

**Dependencies**
- Audio format/types from `wingdi.h`, `mmreg.h`; COM apartment enums from `combaseapi.h`.

**Integration role**
- Centralizes common format matrix and helper signatures, ensuring consistent expectations across `dsound8.c`, `duplex.c`, `propset.c`, and related tests.

**Risks / fragility**
- Any change to `formats`/`format_tags` expands test surface significantly and may increase flaky driver-dependent outcomes.
- `BUFFER_LEN`/`TIME_SLICE` tuning affects timing-sensitive assertions.

**Study notes**
- Treat this header as the “test contract vocabulary”: it defines the input space and helper API all dsound tests assume.

---

## `sources/gaming/wine/dlls/dsound/tests/duplex.c`

**Purpose**
- Validates DirectSound full-duplex object behavior (`IDirectSoundFullDuplex`): creation paths, initialization, interface exposure, and COM reference semantics.

**Important symbols / configuration**
- Core checks: `IDirectSoundFullDuplex_test()` (QI/release expectations pre/post initialization).
- Scenario driver: `IDirectSoundFullDuplex_tests()` tests `CoCreateInstance` and `DirectSoundFullDuplexCreate()` with default/voice/bad device GUID combinations.
- COM semantics deep test: `test_COM()` (aggregation rejection, RIID validation, shared/different refcount models, post-initialize interface availability).
- Entry point: `START_TEST(duplex)`.

**Dependencies**
- DirectSound duplex/capture/playback APIs (`dsound.h`, `dsconf.h`), shared helpers from `dsound_test.h` (`init_format()`, `get_hwnd()`), Wine test framework.

**Integration role**
- Covers duplex-specific API surface not exercised by plain dsound8 tests.
- Ensures Wine mirrors Windows behavior for interface graph and lifetime management after duplex initialization.

**Risks / fragility**
- Hardware/driver availability may return `DSERR_NODRIVER`/`DSERR_INVALIDCALL`, reducing path coverage.
- Refcount assertions are sensitive to implementation details and can fail with minor COM identity/lifetime changes.

**Study notes**
- Key distinction: before `Initialize()`, `IDirectSound8`/`IDirectSoundCapture` QI should fail; after initialization, both should be exposed with expected identity/refcount relationships.

---

## `sources/gaming/wine/dlls/dsound/tests/propset.c`

**Purpose**
- Tests DirectSound private/property-set interfaces used by tooling like `dxdiag`, plus buffer-level property-set support probing.

**Important symbols / configuration**
- Manually defined property-set GUIDs (`DSPROPSETID_*`) for VoiceManager/EAX/I3DL2/ZOOMFX and device properties.
- `pDllGetClassObject` dynamically resolves `dsound`’s class factory export.
- `propset_private_tests()`: verifies which CLSIDs expose `IKsPropertySet` (not standard DS/DS8/DSCapture/FullDuplex; expected on `CLSID_DirectSoundPrivate`) and property query/get behavior for:
  - `DSPROPERTY_DIRECTSOUNDDEVICE_DESCRIPTION*`
  - `...WAVEDEVICEMAPPING*`
  - `...ENUMERATE*`
- Enumeration callbacks (`callback`, `callback1`, `callbackA`, `callbackW`) log returned structures/encoding.
- `propset_buffer_tests()` + `dsenum_callback()`: for each device, creates 3D-capable buffers and probes support for advanced property sets on secondary buffers.

**Dependencies**
- DirectSound/KS property APIs (`IKsPropertySet`, `DSPROPSETID_DirectSoundDevice`, `dsconf.h`) and shared helpers (`get_hwnd()`).
- Requires `GetProcAddress(GetModuleHandleA("dsound"), "DllGetClassObject")`.

**Integration role**
- Validates less-common but compatibility-relevant property interfaces expected by diagnostics and some 3D audio middleware.
- Provides visibility into driver/property-set capability exposure differences.

**Risks / fragility**
- Strongly driver-dependent; many “supported/not supported” outcomes are informational.
- Uses older/private interfaces; platform/version variance is expected.
- Dynamic export lookup can fail if module/export behavior changes.

**Study notes**
- Read in two layers:  
  1. Class-object and `IKsPropertySet` availability contract.  
  2. Per-property support and callback-driven enumeration semantics.

