# Research: sources/multimedia/sof/test/cmocka/include/test_group_generator.h

Source group: `group-026095-8997418428e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/include/cmocka_chirp_2ch.h`
- **Purpose:** Provides a large precomputed 2-channel chirp waveform test vector for CMocka-based DSP tests.
- **Important symbols/configuration:** `CHIRP_2CH_LENGTH` (`9600`) and `int32_t chirp_2ch[CHIRP_2CH_LENGTH]` with near full-scale 32-bit sample values.
- **Dependencies:** Uses `int32_t` but does not include `<stdint.h>` locally; relies on includer order.
- **Integration role:** Likely fed into audio pipeline/math tests as deterministic input data (name suggests stereo/interleaved chirp).
- **Risks:** Array is defined in a header with external linkage and non-`const`; including in multiple translation units can cause multiple-definition linker errors and writable global-state mutation risk. `LL` literal suffixes are atypical for an `int32_t` array.
- **Study notes:** Confirm where this header is included (single TU vs many), and whether the vector is expected to be immutable (`const`) and/or `static`.

### `sources/multimedia/sof/test/cmocka/include/log2_tables.h`
- **Purpose:** Reference outputs for `log2` validation, generated from MATLAB.
- **Important symbols/configuration:** `static const double log2_lookup_table[]` containing monotonically increasing expected values.
- **Dependencies:** Includes `<stdint.h>` though this file itself only exposes `double` table data.
- **Integration role:** Golden table for numeric-accuracy tests of fixed/floating `log2` implementations.
- **Risks:** Unspecified array length in declaration encourages hardcoded lengths elsewhere; header-local `static` table duplicates data in every including TU.
- **Study notes:** Locate companion test to infer exact input indexing and intended tolerance/error bounds.

### `sources/multimedia/sof/test/cmocka/include/mock_memory.h`
- **Purpose:** Mock memory-map base addresses for unit tests.
- **Important symbols/configuration:** Address macros such as `HEAP_SYSTEM_0_BASE`, `HEAP_RUNTIME_BASE`, `HEAP_BUFFER_BASE`, etc.
- **Dependencies:** Pure macro header; no include requirements.
- **Integration role:** Allows tests to simulate SOF heap/region layout without target hardware memory map headers.
- **Risks:** Hardcoded addresses can diverge from real platform configs; macro namespace is global and untyped.
- **Study notes:** Compare these constants against current SOF platform memory layouts to ensure test realism.

### `sources/multimedia/sof/test/cmocka/include/power_tables.h`
- **Purpose:** MATLAB-generated golden data for power-function tests.
- **Important symbols/configuration:**  
  - `static const double power_table[64][6]` (precomputed powers/reciprocals across signed reciprocal-like bases).  
  - `static const int32_t b[64]` base test vector.  
  - `static const int32_t e[6]` exponent test vector.
- **Dependencies:** Includes `<string.h>` (not evidently needed for declarations shown). Uses `int32_t` but does not include `<stdint.h>` directly.
- **Integration role:** Reference matrix plus fixed-point input vectors for validating power math paths against known-good results.
- **Risks:** Hidden include-order dependency for `int32_t`; large header `static` data duplicated per TU; fixed-point scaling for `b`/`e` is not self-documented.
- **Study notes:** Determine Q-format/scaling used for `b` and `e` in consuming tests to interpret table semantics correctly.

### `sources/multimedia/sof/test/cmocka/include/test_group_generator.h`
- **Purpose:** Reusable setup macros for CMocka test-group initialization.
- **Important symbols/configuration:**  
  - `setup_alloc(ptr, type, size, offset)` frees existing `ptr`, allocates `sizeof(type)*size + offset`, returns `-1` on failure.  
  - `setup_part(result, setup_func)` OR-aggregates setup return codes and exits early on nonzero.
- **Dependencies:** Includes `test_simple_macro.h`, `sof/trace/preproc.h`, `rtos/sof.h`, `rtos/alloc.h` (for allocation/runtime context).
- **Integration role:** Standardizes setup flow and error propagation across test suites.
- **Risks:** Macro-based API can hide type/side-effect issues; allocation-size expression can overflow if unchecked; assumes `free()` compatibility with allocator used by `malloc()`.
- **Study notes:** Check call sites for safe `size/offset` bounds and whether allocator/free pair is always consistent in this test environment.

