# Research: sources/multimedia/alsa-utils/axfer/test/container-test.c

Source group: `group-023227-6ee19e242185`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/axfer/test/Makefile.am`
- **Purpose:** Defines two unit-test executables (`container-test`, `mapper-test`) and registers them in Automake `TESTS`.
- **Important symbols/config:** `TESTS`, `check_PROGRAMS`, `container_test_SOURCES`, `mapper_test_SOURCES`.
- **Dependencies:** Pulls shared axfer sources (`container*.c`, `mapper*.c`) plus local test helpers (`generator.c/.h`).
- **Integration role:** Build-time wiring for the axfer test suite; ensures container and mapper logic are tested against real source files, not mocks.
- **Risks:** Source lists are manual; adding new container/mapper variants requires explicit Makefile updates or coverage silently lags.

### `sources/multimedia/alsa-utils/axfer/test/container-test.c`
- **Purpose:** Round-trip test for container builder/parser across formats, access modes, sample formats, channel counts, frame counts, and sample rates.
- **Important symbols/config:** `struct container_trial`, `test_builder()`, `test_parser()`, `callback()`, `sample_format_masks[]`, `access_mask`.
- **Dependencies:** `container_*` API (`container_builder_init`, `container_parser_init`, `container_context_*`), ALSA PCM enums/types, `generator_context_*`, optional `memfd_create`.
- **Integration role:** Validates that writing then reading containerized PCM preserves metadata and frame bytes (`memcmp` equality).
- **Risks:** CLI format-range validation uses impossible condition (`< ... && > ...`), so invalid values may pass; heavy `assert()` usage means checks disappear under `NDEBUG`; fallback file path `"hoge"` can leave artifacts/collide when `memfd` is unavailable.
- **Study notes:** Good reference for expected container API lifecycle: `init -> pre_process -> process_frames -> post_process -> destroy`.

### `sources/multimedia/alsa-utils/axfer/test/generator.c`
- **Purpose:** Test-case combinator and PCM buffer generator using random input data.
- **Important symbols/config:** `generator_context_init/run/destroy`, `test_access -> test_sample_format -> test_samples_per_frame -> test_frame_count`, alloc/fill/dealloc helpers for interleaved vs noninterleaved layouts.
- **Dependencies:** `/dev/urandom`, ALSA format width (`snd_pcm_format_physical_width`), callback contract in `generator.h`.
- **Integration role:** Shared infrastructure used by both unit tests to sweep a large parameter matrix consistently.
- **Risks:** `fill_buf`/`fill_vector` do not advance destination pointer on partial reads (data corruption risk if short reads occur); potential infinite loop if `read()` returns 0; `generator_context_init` leaks `fd` when `malloc` fails.
- **Study notes:** This is the main place controlling test breadth/performance (`min/max/step` knobs).

### `sources/multimedia/alsa-utils/axfer/test/generator.h`
- **Purpose:** Public interface for the test generator utility.
- **Important symbols/config:** `generator_cb_t`, `struct test_generator` fields (masks, ranges, callback, `private_data`), init/run/destroy prototypes.
- **Dependencies:** ALSA headers (`alsa/asoundlib.h`) and fixed-width integers.
- **Integration role:** Contract layer between generic generator logic and test-specific callbacks (`container-test`, `mapper-test`).
- **Risks:** Exposes mutable struct internals directly; callers can accidentally violate invariants.

### `sources/multimedia/alsa-utils/axfer/test/mapper-test.c`
- **Purpose:** End-to-end mux/demux correctness test for mapper logic, including interleaved and noninterleaved access patterns, multi-target and single-target container mapping.
- **Important symbols/config:** `struct mapper_trial`, `test_demuxer/test_muxer`, `test_demux/test_mux`, `test_mapper`, buffer-shape handlers (`test_i_buf`, `test_vector`, `test_n_buf`), `sample_format_mask`, runtime `access_mask`.
- **Dependencies:** `mapper_context_*`, `container_*` APIs, `generator_context_*`, ALSA PCM access/format enums, optional `memfd_create`.
- **Integration role:** Bridges mapper and container layers: demux writes channel/container shards, mux reconstructs original frame buffer, then byte-compare verifies identity.
- **Risks:** CLI access-range validation has same impossible condition bug (`< ... && > ...`); close loop may call `close(0)` for unopened fds after partial open failures (stdin-clobber risk); many post-process calls ignore returned errors; assert-based validation disappears in release builds.
- **Study notes:** Useful map of expected muxer/demuxer lifecycle and channel-count behavior (`cntr_count > 1` forces per-container mono channels).

