# Research: sources/gaming/wine/dlls/d3d10_1/tests/Makefile.in

Source group: `group-018604-c97e09202309`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3d10_1/tests/Makefile.in`

- **Purpose**: Defines the Wine test module build for `d3d10_1.dll` tests.
- **Important symbols/configuration**:
  - `TESTDLL = d3d10_1.dll`: test target module.
  - `IMPORTS = d3d10_1 user32`: links test code against D3D10.1 and Win32 windowing APIs.
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=0`: pins compiler-version macro behavior for shared test code compatibility.
  - `PARENTSRC = ../../d3dcompiler_43/tests`: reuses helpers/assets from sibling d3dcompiler tests.
  - `SOURCES = d3d10_1.c reflection.c`: test compilation units.
- **Dependencies**: Wine test framework/build system, `d3d10_1` runtime, `user32`, and inherited content from `d3dcompiler_43/tests`.
- **Integration role**: Entry point for wiring this test suite into Wine’s conformance test pipeline.
- **Risks**: Tight coupling to parent-source layout and compiler-version macro assumptions; changes in shared test infra can silently affect behavior.
- **Study notes**: `reflection.c` is part of this suite but not included in this work item, so overall coverage here is partial.

## FILE: `sources/gaming/wine/dlls/d3d10_1/tests/d3d10_1.c`

- **Purpose**: Conformance/regression tests for D3D10.1 device creation, interface exposure, resource-view creation, blend-state semantics (including FX 4.1 behavior), DXGI `GetDC`, and effect/shader profile helpers.
- **Important symbols/configuration**:
  - `d3d10_feature_levels[]`: ordered probe list (`10_1` down to `9_1`) used to discover supported level.
  - `create_device()`:
    - Fallback chain: `HARDWARE -> WARP -> REFERENCE`.
    - Optional `device_desc` controls feature level and create flags.
  - `check_interface()` helper:
    - Centralized `QueryInterface` assertions with `supported` and `is_broken` toggles.
    - Explicitly models cross-Windows-version variance via `broken()` expectations.
  - `create_effect()`:
    - Uses `data[6]` as bytecode length instead of `sizeof(data)` to avoid DWORD-array padding bugs.
  - Embedded `fx_4_1_test_blend_state[]` bytecode blob:
    - Drives effect-variable and blend-state behavior checks without runtime compilation dependency.
- **Dependencies**:
  - Headers/APIs: `d3d11_1.h`, D3D10/D3D10.1/D3D11 interop interfaces, DXGI swapchain/surface interfaces, Win32 `CreateWindowA`.
  - Wine test framework macros: `ok`, `skip`, `todo_wine`, `broken`, `winetest_push_context`.
  - Runtime requirements: GPU/driver path variability, debug-layer availability, DXGI capability differences.
- **Integration role**:
  - Acts as a behavioral spec for Wine’s `d3d10_1` implementation, especially around COM identity, argument validation, default-state canonicalization, and cross-version compatibility quirks.
  - Encodes expected HRESULTs and refcount lifetimes that downstream changes must preserve.
- **Risks / fragile areas**:
  - Many assertions are environment-sensitive (driver type support, debug interfaces, Windows-version-dependent QI results), mitigated partly with `skip`/`todo_wine`/`broken`.
  - Refcount checks use `>=` in some places, acknowledging backend variability; strictness inconsistencies can hide leaks/regressions.
  - Hardcoded compiled effect blob is opaque and difficult to maintain/re-generate.
  - `test_create_device()` refresh rate denominator/numerator expectations are already marked `todo_wine`, indicating known divergence.
- **Study notes**:
  - High-value behavior clusters:
    - Device/swapchain argument validation (`E_INVALIDARG`, `DXGI_ERROR_INVALID_CALL`) and output-pointer nulling.
    - D3D10.1 ↔ D3D10 blend descriptor conversion logic, especially `IndependentBlendEnable` fan-out semantics.
    - Effect behavior split between FL10.1 and FL10.0 for 10.1-only blend syntax.
  - Good starting points for deeper review:
    - `test_create_blend_state()` for canonical state object deduplication and conversion invariants.
    - `test_fx_4_1_blend_state()` for effect-variable parsing and feature-level gating.
    - `test_getdc()` for BGRA/GDI-compat surface constraints and call-sequencing rules.

