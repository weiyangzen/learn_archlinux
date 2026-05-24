# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_test_image_copy_region.c

Source group: `group-021134-23081435a187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_test_dma_perf.c`

- **Purpose:** Implements multiple RadeonSI test utilities:
  - `si_test_dma_perf`: benchmark buffer fill/copy throughput across engines (default path, CP DMA, compute variants), memory domains (VRAM/GTT), and alignment patterns.
  - `si_test_mem_perf`: winsys-level map+memcpy bandwidth table for RAM/VRAM/GTT.
  - `si_test_clear_buffer` / `si_test_copy_buffer`: infinite randomized correctness fuzzers for compute clear/copy helpers with colored byte-level diffs.
- **Important symbols/config:**
  - Size sweep: `MIN_SIZE=512` to `MAX_SIZE=256MB`, doubling each step.
  - Benchmark cadence: `WARMUP_RUNS=16`, `NUM_RUNS=32`.
  - Test dimensions: `TEST_*`, `METHOD_*`, `ALIGN_*` enums with string tables.
  - Special handling:
    - 12-byte clears allowed only on specific methods and 4-byte-aligned dst.
    - Small non-4-byte offsets are shifted by +4 to force unaligned behavior in compute path.
    - GTT tests capped to 16MB to avoid extreme slowness.
- **Dependencies:**
  - RadeonSI internals: `si_copy_buffer`, `si_cp_dma_copy_buffer`, `si_cp_dma_clear_buffer`, `si_compute_clear_copy_buffer`, barrier helpers, `si_clear_buffer`.
  - Gallium APIs: `pipe_context`, `pipe_resource`, query timing (`PIPE_QUERY_TIME_ELAPSED`).
  - Winsys APIs for raw BO creation/map/unmap in mem perf.
  - `util_streaming_load_memcpy` for streaming read microbenchmark.
- **Integration role:** Triggered by `AMD_TEST` flags (`dmaperf`, `testmemperf`, `clearbuffer`, `copybuffer`), used as standalone diagnostics/perf characterization; many paths call `exit(0)` after test run.
- **Risks/limitations:**
  - Infinite loops in clear/copy fuzzers by design (manual termination required).
  - Results can show `n/a` due to unsupported/unsafe combos; some architectures intentionally skipped to avoid hangs/timeouts.
  - Timing anomaly note for Navi10/Vega10 zero-ns tiny ops.
  - Perf numbers are microbenchmarks and sensitive to pstate/method/domain/alignment.
- **Study notes:**
  - Good reference for practical engine-selection constraints and alignment effects.
  - Barrier placement around “simple buffer ops” is explicit and repeated; useful for understanding required cache/coherency choreography.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_test_image_copy_region.c`

- **Purpose:** Randomized stress and differential testing for texture/image copy/blit behavior.
  - `si_test_image_copy_region`: compares GPU `si_resource_copy_region` results against CPU emulation (`util_copy_box`) across random formats/dimensions/mips/layers.
  - `si_test_blit`: compares compute blit (`si_compute_blit`) against gfx blit (`si_gfx_blit`) on randomized `pipe_blit_info`.
- **Important symbols/config:**
  - `cpu_texture` mirror buffers hold expected per-level/layer data.
  - Random format selector `get_random_format` enforces compatibility constraints (bpp/block geometry, depth-vs-color, integer-vs-noninteger, options flags).
  - Random image generator `set_random_image_attrs` varies target, size, mips, arrays, optional MSAA, bounded by `MAX_ALLOC_SIZE=64MB`.
  - `print_image_attrs` prints target/size/levels/samples/swizzle mode (legacy/GFX9/GFX12 mode tables).
  - Long-run loops: image copy uses `iterations=1,000,000,000`; compute blit uses `10,000,000`.
- **Dependencies:**
  - Gallium util helpers: format descriptors/stride/block math, `u_box_3d`, `util_copy_box`, texture map/unmap.
  - RadeonSI blit/copy paths and context counters (`num_draw_calls`, `num_compute_calls`) to infer engine used.
  - Address library enums (`addrtypes.h`) for swizzle mode naming.
  - Xorshift RNG (`rand_xor`) for deterministic pixel randomization.
- **Integration role:** Activated by `AMD_TEST=imagecopy` and `AMD_TEST=computeblit`; acts as regression fuzzer for copy/blit correctness and for engine fallback behavior.
- **Risks/limitations:**
  - Very long/infinite-style runs intended for soak testing; external stop expected.
  - Some capabilities explicitly disabled/TODO (`subsampled`, `compressed`, many compute-blit options).
  - CPU emulation deliberately excludes some format traits (e.g., X channels in image-copy path).
  - Precision/path differences are acknowledged and gated in options/comments.
- **Study notes:**
  - Strong example of differential testing design: same randomized inputs, two implementations, byte-compare outputs.
  - Format/box alignment logic is central; many failure classes likely come from block-size and bounds/flip/scissor interactions.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_test_vm_fault.c`

- **Purpose:** Minimal fault-injection tests that intentionally trigger GPU VM faults.
- **Important symbols/config:**
  - Creates small buffer then forces `si_resource(buf)->gpu_address = 0`.
  - `DBG(TEST_VMFAULT_CP)`: CP DMA self-copy then `flush`.
  - `DBG(TEST_VMFAULT_SHADER)`: invokes shader-side test via `util_test_constant_buffer`.
- **Dependencies:**
  - RadeonSI resource internals (`si_resource`), CP DMA helper.
  - Gallium context flush.
  - Utility test hook `util/u_tests.h`.
- **Integration role:** Called from central dispatcher when `AMD_TEST` includes `testvmfaultcp` or `testvmfaultshader`.
- **Risks/limitations:**
  - Intentionally produces fault behavior; suitable only for controlled debug environments.
  - No recovery/assertion framework here beyond “done” prints and allocation failure exit.
- **Study notes:**
  - Useful for validating fault handling/reporting paths, not for performance/correctness of normal rendering.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_tests.c`

- **Purpose:** Central test entrypoint and `AMD_TEST` flag decoder.
- **Important symbols/config:**
  - `test_options[]` maps user-facing strings to debug bits (`clearbuffer`, `copybuffer`, `imagecopy`, `computeblit`, `testvmfaultcp`, `testvmfaultshader`, `dmaperf`, `testmemperf`).
  - `si_run_tests` parses `AMD_TEST` via `debug_get_flags_option` and dispatches to corresponding test functions.
  - Final `if (test_flags) exit(0);` ensures test mode terminates process after dispatch.
- **Dependencies:**
  - `util/debug` flag parsing infrastructure (via included headers/macros).
  - Private test function declarations from `si_tests_private.h`.
- **Integration role:** Single integration point likely called during screen/context initialization path when test mode is enabled.
- **Risks/limitations:**
  - Multiple bits can run sequentially; some test functions already `exit(0)`, so later flags may not execute.
  - Hard process exit makes this unsuitable for embedded/non-test runtime reuse.
- **Study notes:**
  - This file defines the external contract for `AMD_TEST` option names and behavior ordering.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_tests.h`

- **Purpose:** Public test interface and debug test-bit enum definitions.
- **Important symbols/config:**
  - Enum values: `DBG_TEST_CLEAR_BUFFER` through `DBG_TEST_MEM_PERF`.
  - Exported API: `si_run_tests(struct si_screen *sscreen)`.
  - Includes `u_stub_gfx_compute.h`, indicating integration with Mesa proc/ABI macro layer (`MESAPROC`, `TAILV`).
- **Dependencies:**
  - Forward declaration of `struct si_screen`.
  - Macro-based debug bit usage (`DBG(...)`) consumed in other compilation units.
- **Integration role:** Header consumed by RadeonSI code that needs to invoke tests and share flag bit constants.
- **Risks/limitations:**
  - Enum ordering must stay stable relative to `DBG(...)` bit interpretation and option mapping in `si_tests.c`.
- **Study notes:**
  - Small but authoritative source for available test IDs.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/tests/si_tests_private.h`

- **Purpose:** Internal prototypes for test implementation units.
- **Important symbols/config:**
  - Declares per-file test functions:
    - image/blit tests
    - DMA/mem/clear/copy tests
    - VM fault test with `uint64_t test_flags`
- **Dependencies:**
  - `stdint.h` for `uint64_t`.
  - `struct si_screen` type from including C units.
- **Integration role:** Shared private interface among `si_tests.c` and test source files; separates public API (`si_tests.h`) from implementation details.
- **Risks/limitations:**
  - Prototype drift risk if implementations change signatures; no extra compile-time guards beyond normal C declarations.
- **Study notes:**
  - Good index of internal test modules and their entrypoints.

