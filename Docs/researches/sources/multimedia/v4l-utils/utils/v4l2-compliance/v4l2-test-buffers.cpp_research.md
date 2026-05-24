# Research: sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-buffers.cpp

Source group: `group-026328-ac1a63b9507e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/fixme.txt`
- **Purpose:** Maintainer scratchpad of known V4L2 spec ambiguities discovered while implementing compliance tests.
- **Important items:** Duplicate exposure controls across classes, missing enumfmt mplane marker, crop/compose ambiguity with multiple discrete frame sizes, unclear scaler bounds for continuous/stepwise sizes, unclear `s_std(g_std())` behavior, ioctl latency check idea.
- **Integration role:** Documents why some checks may be conservative, incomplete, or intentionally deferred in the test suite.
- **Risks:** Spec ambiguity can produce false positives/false negatives in compliance results.
- **Study notes:** Treat this file as rationale for odd edge-case behavior before changing strictness in tests.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/media-info.cpp`
- **Purpose:** Media-controller and device-node discovery/introspection helpers (type detection, `/dev` path resolution, topology readout, human-readable flag/function decoding).
- **Important symbols:** `mi_media_detect_type`, `mi_get_media_fd`, `mi_media_info_for_fd`, `read_topology`, `mi_entfunction2s`, `mi_func_requires_intf`.
- **Dependencies:** Linux sysfs (`/sys/dev/char/*/uevent`), `MEDIA_IOC_*`, `VIDIOC_QUERYCAP` fallback on non-Linux.
- **Integration role:** Supplies device/media mapping and printed MC context consumed by `v4l2-compliance.cpp`.
- **Risks:** Uses runtime-sized stack arrays for topology objects; large topologies can stress stack. Heavy Linux/sysfs coupling; weak portability outside Linux.
- **Study notes:** Follow call path `mi_media_info_for_fd -> read_topology` to understand entity/interface checks and MC “FAIL” diagnostics.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/meson.build`
- **Purpose:** Build definition for `v4l2-compliance` and optional 32-bit variants.
- **Important configuration:** `v4l2-compliance-libv4l` toggles `NO_LIBV4L2`; optional `v4l2-compliance-32` and `v4l2-compliance-32-time64`; `-m32 -static` for 32-bit binaries.
- **Dependencies:** `dep_librt`, `dep_threads`, optional `dep_libv4lconvert`/`dep_libv4l2`.
- **Integration role:** Assembles all compliance test translation units and installs man page.
- **Risks:** 32-bit static builds are environment-sensitive; option mismatches can hide wrapper-path regressions.
- **Study notes:** Check Meson options first when behavior differs between wrapper/direct/device-time variants.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-compliance.1.in`
- **Purpose:** User-facing manual for scope, workflow, and CLI options.
- **Important content:** Device selection (`-d/-V/-r/-S/-t/-u`), media-bus selection (`-z`), media device modes (`-m/-M`), streaming modes (`-s/-f/-c/-a`), wrapper/trace/warn/fail controls.
- **Dependencies:** Aligned with executable option parsing in `v4l2-compliance.cpp`.
- **Integration role:** Documents expected driver validation flow (non-streaming first, then streaming/color/all-format passes).
- **Risks:** Potential doc drift/format glitches (e.g., adjacent option blocks) can confuse users on exact CLI behavior.
- **Study notes:** Compare this file against `usage()` and `long_options` when triaging user-reported option issues.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-compliance.cpp`
- **Purpose:** Main orchestrator: parses CLI, opens target nodes, runs categorized ioctl/compliance suites, manages totals and reporting.
- **Important symbols/config:** `Option` enum + `long_options`, global test state (`tests_total`, `warnings`, `options[]`), `storeState/restoreState`, `determine_codec_mask`, `testNode`, `main`.
- **Dependencies:** `cv4l_fd` wrappers via `node`, `media-info` helpers, all test modules declared in header.
- **Integration role:** Central execution graph connecting capability detection, media topology checks, per-io/per-type tests, and optional streaming stress paths.
- **Risks:** Large global mutable state; SIGINT handler invokes complex restore path (not async-signal-safe in strict terms); behavior coupling across many flags/options.
- **Study notes:** Best entry path is `main -> testNode`; then inspect section order (required ioctls, opens, per-io tests, streaming tests).

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-compliance.h`
- **Purpose:** Shared types, globals, macros, and test function declarations for the suite.
- **Important symbols:** `base_node`/`node`, codec bitmasks (`JPEG_*`, `STATEFUL_*`, `STATELESS_*`), vivid test CIDs, `fail/warn/info` macros, `doioctl`.
- **Dependencies:** Linux V4L2/media headers, optional `libv4l2`, helper headers (`cv4l-helpers.h`, `v4l2-info.h`, `media-info.h`).
- **Integration role:** Contract layer used by all test modules and main runner.
- **Risks:** Macro-heavy error/reporting flow can hide control flow; duplicated field names between `base_node` and `node` can be confusing during maintenance.
- **Study notes:** Read this before per-test files to decode node capabilities, warning/fail semantics, and shared flags.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-info.cpp`
- **Purpose:** Stringification and pretty-print helpers for capabilities, formats, flags, standards, fields, controls, and buffer metadata.
- **Important symbols:** `flags2s`, `v4l2_info_capability`, `pixfmt2s`, `buftype2s`, `bufferflags2s`, `is_codec_format`.
- **Dependencies:** V4L2/media enums and generated `"v4l2-pix-formats.h"` switch table.
- **Integration role:** Used across reporting paths to make compliance output readable and actionable.
- **Risks:** Mapping tables can become stale as kernel adds flags/IDs; unknowns collapse to numeric fallback strings.
- **Study notes:** When output shows “Unknown (...)”, this file is where support gaps or enum drift should be updated.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-buffers.cpp`
- **Purpose:** Deep validation of buffer/streaming/request behavior across MMAP, USERPTR, DMABUF, M2M, blocking semantics, and all major buffer ioctls.
- **Important symbols:** `buffer` wrapper class, `testReqBufs`, `testCreateBufsMax`, `testRemoveBufs`, `testMmap`, `testUserPtr`, `testDmaBuf`, `testRequests`, `captureBufs`, `streamAllFormats`, `streamM2MAllFormats`.
- **Dependencies:** `cv4l_queue/cv4l_buffer`, poll/select/epoll, pthread (non-Android), media request ioctls, vivid error injection controls.
- **Integration role:** Largest behavioral stress module; drives most runtime-sensitive compliance outcomes.
- **Risks:** Timing-sensitive/flaky areas (sequence/timestamps/events), extensive reopen/streamoff state transitions, complex request lifecycle paths.  
  Notable code risk: `haveSelTest` currently compares addresses (`&selfTest != &test`), which likely makes dedup logic incorrect once `selTests` is non-empty.
- **Study notes:** Start with `testReqBufs` (capability ground truth), then `testMmap`/`captureBufs`, then requests and all-format streaming paths.

### `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-codecs.cpp`
- **Purpose:** Validates codec command ioctls and semantics for encoder/decoder/stateless variants.
- **Important symbols:** `testEncoder`, `testEncIndex`, `testDecoder`.
- **Dependencies:** `node->codec_mask` classification from main runner, media-entity function checks when MC exists.
- **Integration role:** Ensures command API support and error behavior matches codec role and state model.
- **Risks:** Heavily depends on correct codec role detection (`codec_mask`) and MC function mapping; incorrect role inference cascades into misleading failures.
- **Study notes:** Pair with `determine_codec_mask` in `v4l2-compliance.cpp` when codec test outcomes look contradictory.

