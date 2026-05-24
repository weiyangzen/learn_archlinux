# Research: sources/multimedia/sof/test/cmocka/src/audio/mux/mux_get_processing_function.c

Source group: `group-026105-0c808cace39b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes: group-026105-0c808cace39b

## FILE: `sources/multimedia/sof/test/cmocka/src/audio/mux/CMakeLists.txt`
- **Purpose:** Builds a focused static test support library (`audio_mux`) plus three cmocka executables for mux/demux behavior and processing-function selection.
- **Important symbols/configuration:**
  - Global compile flags: `-fdata-sections -ffunction-sections -DUNIT_TEST`.
  - Global linker GC: `-Wl,--gc-sections` to drop unresolved/unused code paths in test binaries.
  - `audio_mux` aggregates mux core, module-adapter glue, buffers/stream helpers, IPC helpers, and notifier mocks.
  - Test targets: `mux_get_processing_function`, `mux_copy`, `demux_copy`.
  - Includes `src/audio` privately for library and tests.
- **Dependencies:** SOF core/audio sources, module adapter sources, IPC helper sources, cmocka macros/functions (`cmocka_test`), `sof_options`.
- **Integration role:** This CMake unit ties unit tests to near-production mux/demux code paths instead of thin mocks, increasing behavioral fidelity.
- **Risks/constraints:**
  - `add_compile_options()` and `link_libraries()` are directory-scoped, so flags/libs can unintentionally affect sibling targets in this CMake subtree.
  - Section-GC can hide missing-reference issues that would appear in less-pruned link contexts.
- **Study notes:** `sof_append_relative_path_definitions(audio_mux)` likely controls path-based compile defs used by SOF logging/trace infrastructure; useful to inspect when debugging path-sensitive behavior.

## FILE: `sources/multimedia/sof/test/cmocka/src/audio/mux/demux_copy.c`
- **Purpose:** Validates demux copy behavior across multiple channel masks and PCM formats (`S16_LE`, `S24_4LE`, `S32_LE`).
- **Important symbols/configuration:**
  - `struct test_data` holds component/module handles, one source, `MUX_MAX_STREAMS` sinks, format, and per-stream masks.
  - `create_demux_comp_ipc()` builds module-adapter IPC payload with `SOF_REG_UUID(demux)` and `sof_mux_config`.
  - `setup_group()` initializes component framework and demux interface.
  - `setup_test_case()` creates component, injects dummy pipeline (`expect_eos=false`) to bypass EOS checks, prepares buffers, then `comp_prepare()`.
  - Per-format tests call `comp_copy()` and reconstruct expected output by applying `mask[i][j]` bit mapping.
- **Dependencies:** `util.h` test helpers (`create_test_source/sink`, free helpers, alloc wrappers), SOF component/module APIs, audio stream API, cmocka.
- **Integration role:** Exercises demux implementation through `comp_new`/`comp_prepare`/`comp_copy` path, not just pure function tests.
- **Risks/constraints:**
  - “Last matching bit wins” behavior in expected-value loops (sample overwritten on each matching `BIT(k)`), so multi-bit masks imply deterministic overwrite semantics rather than mixing.
  - `malloc`/`calloc` return values are not consistently checked (`td`, test-name buffers), so OOM handling is partial.
  - Test matrix assumes build-time format macros include all `valid_formats`; otherwise switch default returns `-EINVAL`.
- **Study notes:** Mask fixtures include sparse, reversed, and shifted patterns; they are useful as canonical edge cases for future mux/demux regressions.

## FILE: `sources/multimedia/sof/test/cmocka/src/audio/mux/mux_copy.c`
- **Purpose:** Verifies mux copy behavior combining up to `MUX_MAX_STREAMS` inputs into one output stream using mask routing for three PCM formats.
- **Important symbols/configuration:**
  - `struct test_data` mirrors demux test but with multiple sources and one sink.
  - `create_mux_comp_ipc()` uses `SOF_REG_UUID(mux)` and populates per-stream masks/pipeline IDs.
  - `setup_group()` initializes mux module interface.
  - `prepare_sources()` writes deterministic per-stream sample patterns; `prepare_sink()` allocates destination stream.
  - Per-format tests compute expected sink channels by scanning all source streams/masks, then `assert_memory_equal`.
- **Dependencies:** Same SOF/component/module/cmocka stack as demux test, with mux interface init.
- **Integration role:** High-value regression harness for channel-routing semantics in mux module-adapter path.
- **Risks/constraints:**
  - Expected-value logic also encodes overwrite priority by traversal order (`j` then `k`), not additive combine; behavior change in mux policy would break tests.
  - Same partial allocation-check issues (`malloc` for `td`/test names).
  - Relies on manual cleanup of module buffers (`rfree(input_buffers/output_buffers)`), coupling test internals to module memory ownership assumptions.
- **Study notes:** Mux and demux tests intentionally share mask sets and format sets; compare both when investigating asymmetric routing bugs.

## FILE: `sources/multimedia/sof/test/cmocka/src/audio/mux/mux_get_processing_function.c`
- **Purpose:** Ensures `mux_get_processing_function()` returns a handler for supported integer formats and `NULL` for unsupported float (when enabled).
- **Important symbols/configuration:**
  - `setup_group()` registers mux interface.
  - `setup_test_case()` creates mux component with zero masks and a minimal sink; test mutates sink frame format directly.
  - Format-gated tests under `CONFIG_FORMAT_*` macros.
  - `TEST_CASE` macro wraps setup/teardown for each case.
- **Dependencies:** SOF module-adapter/component APIs, `audio_stream_set_frm_fmt`, cmocka.
- **Integration role:** Guards dispatch table/format-selection logic, complementing `mux_copy` data-path tests.
- **Risks/constraints:**
  - Coverage is presence/absence of function pointer only; it does not validate that returned function is the correct implementation for each format.
  - Behavior is compile-time gated; disabled format configs silently reduce test coverage.
- **Study notes:** Good entry point to trace how sink frame format propagates into mux function dispatch before stepping into full `comp_copy` behavior.

