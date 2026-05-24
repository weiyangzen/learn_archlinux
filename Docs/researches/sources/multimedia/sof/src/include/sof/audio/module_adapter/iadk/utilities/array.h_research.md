# Research: sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/utilities/array.h

Source group: `group-025884-937181b38290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/utilities/array.h`

- **Purpose**: Defines lightweight contiguous-buffer wrappers for IADK/SOF code in both C (`byte_array_t`) and C++ (`dsp_fw::Array<T>`), with helper APIs for slicing, copying, casting, and buffer mutation without ownership semantics.

- **Important symbols / configuration**:
  - `byte_array_t { uint8_t *data; size_t size; }`: C ABI-friendly descriptor.
  - C helpers: `array_get_data`, `array_get_data_end`, `array_get_size`, `array_alloc_from`.
  - `dsp_fw::Array<T>`: C++ non-owning typed wrapper with two-stage init (`Init`, `InitWithRange`), resizing (`Resize`), accessors (`data`, `data_end`, `operator[]`), copy utilities (`copyFrom`, `copyTo`, `copyFragmentTo`), reinterpret helpers (`dataAs`, `dataAsArray`, `setDataAs`), zeroing (`clear`), swaps.
  - Type aliases: `ByteArray` (`Array<uint8_t>`), `DwordArray` (`Array<uint32_t>`).
  - Header guard: `DSP_FW_FW_ARRAY_H_`; C/C++ dual interface via `#ifdef __cplusplus`.

- **Dependencies**:
  - Direct includes: `<stdint.h>`, `<stddef.h>`, `<rtos/panic.h>`.
  - Implicitly relies on `assert`, `memcpy_s`, `memset` availability from surrounding build environment/includes.
  - Designed for binary compatibility between `Array<uint8_t>`-like layout and `byte_array_t` (commented contract, not enforced by static assertions).

- **Integration role**:
  - Core utility layer for module-adapter data movement and buffer view handling.
  - Bridges C and C++ paths: C struct for low-level/ABI-facing code; C++ template for safer typed manipulation in higher-level adapter logic.

- **Risks / sharp edges**:
  - `array_alloc_from` has no bounds/alignment/input validation (explicit TODOs); can underflow `size` or move `data` past allocation.
  - Safety checks use `assert`; in release builds, bounds checks may vanish, leaving raw pointer operations.
  - `setDataAs` calls `Resize(sizeof(TC))`; this is only naturally correct for byte arrays, potentially inconsistent for `Array<T>` where `size_` is element count.
  - `clear()`/copy routines assume `data()` is valid when called; some methods assert but do not hard-fail otherwise.
  - Binary-compatibility note is informal; layout assumptions could break if class definition changes.

- **Study notes**:
  - Treat `size_` as “element count” in `Array<T>`, but “byte count” patterns appear in `ByteArray`-oriented usage.
  - Review all callsites of `array_alloc_from` and `setDataAs` first; these are likely correctness hotspots.
  - If auditing for hardening, prioritize replacing assert-only checks with runtime error handling in non-debug builds.

