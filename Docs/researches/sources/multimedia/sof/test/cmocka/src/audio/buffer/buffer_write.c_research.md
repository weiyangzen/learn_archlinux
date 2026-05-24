# Research: sources/multimedia/sof/test/cmocka/src/audio/buffer/buffer_write.c

Source group: `group-026099-3ef39342f10d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/audio/buffer/CMakeLists.txt`
- **Purpose**: Declares four cmocka unit-test binaries for buffer behavior: `buffer_copy`, `buffer_new`, `buffer_wrap`, `buffer_write`.
- **Important symbols/configuration**:
  - `cmocka_test(...)` is the central build macro.
  - Each target links test file plus a large shared source set from audio buffer, stream, source/sink API, IPC helpers, pipeline modules, component core, and `math/numbers.c`.
  - `buffer_copy` uses `notifier_mocks.c`; the other three also include `common_mocks.c`.
- **Dependencies**:
  - Internal SOF runtime modules (not just pure unit code), indicating semi-integrated unit tests.
  - cmocka framework and project-level test macro definitions.
- **Integration role**:
  - Acts as test composition glue, ensuring buffer tests are compiled against realistic SOF internals.
  - Encodes which platform/runtime functions are mocked vs real.
- **Risks**:
  - Heavy dependency surface increases fragility and compile-time coupling.
  - Source list duplication across targets can drift over time.
- **Study notes**:
  - If tests fail to link, inspect this file first for missing/extra module sources or mock mismatches.
  - Compare `buffer_copy` vs others for mock differences when debugging behavior deltas.

### `sources/multimedia/sof/test/cmocka/src/audio/buffer/buffer_copy.c`
- **Purpose**: Verifies copy-related stream capacity logic (`can copy?` and `how much to copy?`) across underrun/overrun/success scenarios.
- **Important symbols/configuration**:
  - Core APIs under test: `audio_stream_can_copy_bytes()`, `audio_stream_get_copy_bytes()`.
  - Buffer state mutation: `comp_update_buffer_produce()`.
  - Assertions on `audio_stream_get_avail_bytes()` and `audio_stream_get_free_bytes()`.
  - Uses 256-byte buffers in all cases.
- **Dependencies**:
  - `buffer_new()/buffer_free()` from SOF buffer layer.
  - cmocka test harness (`CMUnitTest`, `cmocka_run_group_tests`, TAP output).
- **Integration role**:
  - Guards correctness of flow-control decisions used by pipeline components before actual sample copy.
- **Risks**:
  - Relies on specific return conventions (`-1`, `0`, `1`) for `audio_stream_can_copy_bytes`; API contract changes can silently invalidate intent.
  - Does not test actual payload copy, only decision math.
- **Study notes**:
  - Good reference for expected semantic meaning of underrun/overrun statuses.
  - Pair with stream implementation when investigating scheduler XRUN decisions.

### `sources/multimedia/sof/test/cmocka/src/audio/buffer/buffer_new.c`
- **Purpose**: Smoke test for buffer creation invariants.
- **Important symbols/configuration**:
  - `buffer_new(NULL, &test_buf_desc, BUFFER_USAGE_NOT_SHARED)` with `.size = 256`.
  - Expected initial state: `avail=0`, `free=size`, `w_ptr == r_ptr`.
- **Dependencies**:
  - SOF buffer constructor/destructor and stream query helpers.
  - cmocka runtime.
- **Integration role**:
  - Baseline validation that newly created buffers start empty and pointer-aligned, which other tests/components assume.
- **Risks**:
  - Narrow coverage: no invalid descriptor/pathological size/alloc-failure checks.
- **Study notes**:
  - Use as canonical “post-construction contract” for `comp_buffer`.

### `sources/multimedia/sof/test/cmocka/src/audio/buffer/buffer_wrap.c`
- **Purpose**: Tests ring-buffer wrap behavior when writing beyond full-capacity boundary.
- **Important symbols/configuration**:
  - 10-byte buffer filled fully, then additional 5-byte write through `audio_stream_write_frag()`.
  - Producer/consumer accounting via `comp_update_buffer_produce()` and `comp_update_buffer_consume()`.
  - Verifies logical order after wrap by reading expected tails/heads (`ref_1`, `ref_2`).
- **Dependencies**:
  - Fragment read/write helpers: `audio_stream_write_frag()`, `audio_stream_read_frag()`.
  - SOF buffer lifecycle and cmocka.
- **Integration role**:
  - Validates circular addressing semantics used in real-time stream progression.
- **Risks**:
  - Test writes additional data when free space is zero; behavior assumes overwrite-like semantics in this path and may be sensitive to API policy changes.
  - Single-byte element size only; no multi-frame stride/format coverage.
- **Study notes**:
  - Useful for understanding pointer wrap expectations independent of DMA/pipeline context.

### `sources/multimedia/sof/test/cmocka/src/audio/buffer/buffer_write.c`
- **Purpose**: Verifies direct writes to stream memory and corresponding produce/consume accounting.
- **Important symbols/configuration**:
  - Writes with `memcpy_s(buf->stream.w_ptr, size, &bytes, 10)`.
  - Tests two cases: partial fill of 256-byte buffer and exact fill of 10-byte buffer.
  - Checks pointer relation (`w_ptr` advance or wrap-to-`r_ptr`) plus `avail/free` counters.
- **Dependencies**:
  - SOF stream pointer/counter mechanics and buffer lifecycle.
  - C library compare/copy (`memcmp`, `memcpy_s`) plus cmocka.
- **Integration role**:
  - Confirms low-level data-path assumptions that producers can write contiguous bytes then notify with `comp_update_buffer_produce()`.
- **Risks**:
  - Depends on secure-copy API availability/behavior (`memcpy_s`) in test environment.
  - No negative tests for overflow writes or invalid consume sizes.
- **Study notes**:
  - Complements `buffer_wrap.c`: this file focuses on counter/pointer math with direct contiguous copy, not indexed fragment helpers.

