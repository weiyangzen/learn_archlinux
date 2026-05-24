# Research: sources/gaming/wine/dlls/ninput/Makefile.in

Source group: `group-019228-9b7e17a5fc05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ninput/Makefile.in`

- **Purpose**: Build definition for Wine’s `ninput.dll` module.
- **Important configuration/symbols**:
  - `MODULE = ninput.dll`
  - `IMPORTLIB = ninput`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefers native DLL when available)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Wine build system machinery (`Makefile.in` conventions, winebuild flags), plus `main.c`.
- **Integration role**: Registers `ninput` as a Wine DLL with an import library and links only the interaction-context implementation in `main.c`.
- **Risks**:
  - `--prefer-native` can hide/avoid builtin behavior during runtime testing if a native `ninput.dll` exists.
  - Single-source module means all exported behavior currently depends on one mostly-stub file.
- **Study notes**:
  - Verify when Wine chooses native vs builtin for this module in typical prefixes.
  - Check whether tests exist elsewhere that assume builtin `ninput` behavior.

## `sources/gaming/wine/dlls/ninput/main.c`

- **Purpose**: Partial Wine implementation of Windows `ninput` interaction-context APIs; largely stub/semi-stub with basic state storage and argument validation.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(ninput)` enables channelized TRACE/FIXME/WARN logging.
  - Internal state type: `struct interaction_context` with:
    - `filter_pointers` (default `TRUE`)
    - `ui_feedback` (default `TRUE`)
    - `config_flags[INTERACTION_ID_CROSS_SLIDE]`
  - Handle conversion helper: `context_from_handle()`.
  - Implemented exports with behavior:
    - Lifecycle: `CreateInteractionContext`, `DestroyInteractionContext`
    - Properties: `GetPropertyInteractionContext`, `SetPropertyInteractionContext`
    - Config map: `SetInteractionConfigurationInteractionContext`, `GetInteractionConfigurationInteractionContext`
    - Minimal/stub processing: `BufferPointerPacketsInteractionContext`, `GetStateInteractionContext`, `RegisterOutputCallbackInteractionContext`, `ProcessBufferedPacketsInteractionContext`, `ProcessInertiaInteractionContext`
    - Undocumented ordinal handler: `NINPUT_2502`
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `interactioncontext.h`, `wine/debug.h`
  - C runtime: `calloc`, `free`
  - Constants/types from interaction APIs (`INTERACTION_*`, `POINTER_INFO`, `HINTERACTIONCONTEXT`, `HRESULT` values)
- **Integration role**:
  - Acts as compatibility surface so apps can resolve `ninput` entry points and receive plausible HRESULTs/default state.
  - Preserves limited per-context configuration (property flags + interaction enable flags) even though gesture processing is unimplemented.
- **Risks**:
  - Many APIs return success while doing no real processing (`Buffer*`, callback registration, buffered processing), which can cause silent behavioral mismatches in gesture-heavy apps.
  - `GetStateInteractionContext` always returns `INTERACTION_STATE_IDLE`.
  - `ProcessInertiaInteractionContext` hard `E_NOTIMPL`.
  - Measurement-units property explicitly unimplemented (`E_NOTIMPL`).
  - No callback storage/invocation path despite accepting registration.
- **Study notes**:
  - Distinguish “argument-validation compatibility” from “functional gesture engine” coverage.
  - Compare expected Windows semantics for packet buffering/state transitions against these stubs to prioritize gaps.
  - Investigate callers that depend on ordinals (`2502`) versus named exports.

## `sources/gaming/wine/dlls/ninput/ninput.spec`

- **Purpose**: Export table for `ninput.dll` defining callable ABI (named exports + ordinals) and which are implemented vs stubbed.
- **Important symbols/configuration**:
  - Implemented stdcall exports mapped to `main.c` functions:
    - `BufferPointerPacketsInteractionContext`
    - `CreateInteractionContext`
    - `DestroyInteractionContext`
    - `GetInteractionConfigurationInteractionContext`
    - `GetPropertyInteractionContext`
    - `GetStateInteractionContext`
    - `ProcessBufferedPacketsInteractionContext`
    - `ProcessInertiaInteractionContext`
    - `RegisterOutputCallbackInteractionContext`
    - `SetInteractionConfigurationInteractionContext`
    - `SetPropertyInteractionContext`
  - Many APIs are explicit `stub` (e.g., Add/RemovePointer, inertia/cross-slide/mouse-wheel parameter APIs, reset/stop, etc.).
  - Ordinal exports: `2500–2506`, with only `2502` bound to `NINPUT_2502`.
- **Dependencies**:
  - Wine spec/winebuild export system.
  - ABI alignment with Windows `ninput` expectations.
- **Integration role**:
  - Defines dynamic-link contract consumed by Windows applications; controls which calls resolve and what dispatches to real code vs generic stubs.
- **Risks**:
  - Broad stub coverage means many apps can load but fail at runtime feature level.
  - Ordinal-only consumers may hit stub ordinals unexpectedly except `2502`.
- **Study notes**:
  - Cross-check this spec against native `ninput` export set for missing/extra entries.
  - Pair each spec entry with implementation status to build a functional coverage matrix.

