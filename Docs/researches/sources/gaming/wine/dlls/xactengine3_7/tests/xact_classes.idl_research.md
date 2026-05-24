# Research: sources/gaming/wine/dlls/xactengine3_7/tests/xact_classes.idl

Source group: `group-019875-fa0f889c55d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/xactengine3_7/tests/Makefile.in`
- **Purpose**: Build config for the `xactengine3_7` Wine test DLL.
- **Important symbols/configuration**:
  - `TESTDLL = xactengine3_7.dll`
  - `IMPORTS = ole32` (COM usage via `CoCreateInstance`, `CoInitialize`)
  - `EXTRADEFS = -DXACT3_VER=0x0307 -DXAUDIO2_VER=7` pins API/version surface under test.
  - `SOURCES`: `resource.rc`, `xact3.c`, `xact_classes.idl`.
- **Dependencies**: Wine test framework + OLE/COM + XAUDIO2/XACT headers generated/selected via IDL.
- **Integration role**: Central wiring point ensuring tests compile against XACT 3.7 + XAUDIO2 v7 behavior.
- **Risks**: Version macro drift here can silently invalidate test intent (wrong interfaces/CLSID behavior).

## FILE: `sources/gaming/wine/dlls/xactengine3_7/tests/resource.rc`
- **Purpose**: Embeds binary test assets into the test module, primarily `test.xwb` as `RCDATA`.
- **Important symbols/configuration**:
  - `test.xwb RCDATA "test.xwb"`
  - `/* @makedep: test.xwb */` ensures build dependency tracking.
  - Large `#if 0` block documents the source XACT project used to generate `.xgs/.xsb/.xwb` fixtures.
- **Dependencies**: `windef.h`, resource compiler, external binary file `test.xwb`.
- **Integration role**: Supplies deterministic wavebank bytes for in-memory wavebank tests (`FindResource/LoadResource` in `xact3.c`).
- **Risks**:
  - Fixture regeneration can alter expected numeric properties (durations/format fields) and break tests.
  - Commented source-of-truth config is non-executable; manual sync required.

## FILE: `sources/gaming/wine/dlls/xactengine3_7/tests/test.xwb`
- **Purpose**: Binary XACT wavebank fixture consumed by tests.
- **Important symbols/configuration**:
  - Starts with `WBND` signature (wavebank container).
  - Contains encoded audio metadata/data matching documented generator setup in `resource.rc`.
- **Dependencies**: Loaded as resource data by `xact3.c`; interpreted by XACT engine parser.
- **Integration role**: Enables coverage of in-memory wavebank parsing, wave properties, cue/track interactions.
- **Risks**:
  - Opaque binary; difficult to review diffs.
  - Corruption/accidental rewrite causes widespread failures that are hard to localize.
- **Study notes**: Treat as golden test vector; pair changes with explicit regeneration notes and validation against expected properties.

## FILE: `sources/gaming/wine/dlls/xactengine3_7/tests/xact3.c`
- **Purpose**: Main behavioral conformance suite for XACT3 engine in Wine vs native Windows.
- **Important symbols/configuration**:
  - Explicit GUID definitions for legacy CLSIDs/IIDs (`XACTEngine30..36`, `IXACT3Engine30/31`).
  - Embedded fixture blobs:
    - `soundbank_data[]` (`SDBK` bytes)
    - `global_settings_data[]` (`XGSF` bytes)
    - `streaming_wavebank` struct with `WAVEBANK_*` headers.
  - Notification harness:
    - `struct notification_cb_data`
    - `notification_cb()`, `get_current_time()`.
- **Dependencies**:
  - COM/OLE (`CoCreateInstance`, `CoInitialize`), XACT3 APIs, XAUDIO2 APIs, WinMM/resource/file APIs.
  - Wine test macros (`ok`, `todo_wine`, `winetest_platform_is_wine`).
- **Integration role**:
  - `test_interfaces()`: CLSID/IID compatibility across XACT 3.0–3.7.
  - `test_notifications()`: registration semantics, stack/priority behavior, filtering, persistent vs non-persistent, callback thread/timestamps.
  - `test_renderer_details()`: maps XACT renderer enumeration/details to XAUDIO2 device details.
  - `test_properties()`: cue/sound/track/wave property decoding and state transitions.
  - `test_variables()`: global vs cue variable visibility/mutability and bounds.
  - `test_matrices()`: matrix coefficient argument validation.
  - `test_create_wavebank()`: misuse/error-path behavior for in-memory vs streaming bank creation.
- **Risks / fragility points**:
  - Many `todo_wine` expectations mark known divergence; semantics are intentionally in flux.
  - Asynchronous/render-thread timing (`DoWork()`, STOPPING vs STOPPED) creates race-sensitive assertions.
  - Native mutates buffers passed as logically const (`CreateSoundBank`), requiring copied writable buffers.
  - Platform-conditional assertions (`if (!winetest_platform_is_wine)`) can hide mismatches if ported blindly.
- **Study notes**:
  - This file is effectively a spec for tricky XACT edge behavior (notification stack/filter matching, instance limits, paused/prepared semantics).
  - When debugging regressions, start with which fixture (`xwb/xsb/xgs`) and which lifecycle path (prepare/play/stop/doWork) is involved.

## FILE: `sources/gaming/wine/dlls/xactengine3_7/tests/xact_classes.idl`
- **Purpose**: Local IDL shim to compile XAUDIO2 interfaces with the exact version required by these tests.
- **Important symbols/configuration**:
  - `#define XAUDIO2_VER 7`
  - Includes `xaudio2.idl` and `xaudio2fx.idl`
  - `#pragma makedep header` for dependency generation.
- **Dependencies**: Wine IDL toolchain + XAUDIO2 IDL sources.
- **Integration role**: Ensures generated COM declarations/classes match XAUDIO2 v7 expected by `xact3.c` and Makefile macros.
- **Risks**: If this version define diverges from `Makefile.in` (`-DXAUDIO2_VER=7`), ABI/tests may compile but validate the wrong interface contract.

