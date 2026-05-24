# Research: sources/graphics/mesa/src/etnaviv/drm/tests/etnaviv_cmd_stream_test.c

Source group: `group-020904-f8ec254e5dc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/etnaviv/drm/tests/etnaviv_bo_cache_test.c`

**Purpose**
- Standalone assert-based test for Etnaviv buffer object (BO) behavior against a real DRM render node.
- Verifies BO cache reuse and allocation size rounding semantics.

**Important symbols / configuration**
- `test_cache(struct etna_device *dev)`: alloc/free loop expecting pointer reuse for same-size uncached BOs (`tmp == bo` over 100 iterations).
- `test_size_rounding(struct etna_device *dev)`: checks `etna_bo_size()` rounds to page-sized buckets (`15 -> 4096`, `4096 -> 4096`, `4100 -> 8192`).
- `main(...)`:
1. Opens `/dev/dri/renderD128` (or argv override) with `O_RDWR`.
2. Prints kernel DRM version info via `drmGetVersion`.
3. Creates device with `etna_device_new(fd)`, runs tests, cleans up.
- `#undef NDEBUG` ensures `assert()` is active regardless of build defines.

**Dependencies**
- Etnaviv userspace interface: `drm/etnaviv_drmif.h`.
- DRM UAPI header: `drm-uapi/etnaviv_drm.h`.
- libdrm APIs: `drmGetVersion`, `drmFreeVersion`.
- POSIX I/O (`open`, `close`).

**Integration role**
- Low-level regression/behavior test for libetnaviv DRM helper behavior, especially allocator cache contract and page rounding contract.
- Intended for developer/test environments with a valid render node.

**Risks / caveats**
- Hardware/environment dependent: fails without accessible render node or matching driver.
- Pointer-equality cache check is implementation-sensitive; valid as a regression guard but can fail if cache strategy changes without functional regression.
- No graceful diagnostics on assert failure (aborts immediately).

**Study notes**
- Confirms BO allocator likely page-aligns allocations and retains freed BOs for same-size reuse.
- Good file to trace expected external behavior before modifying BO cache internals.

---

### `sources/graphics/mesa/src/etnaviv/drm/tests/etnaviv_cmd_stream_test.c`

**Purpose**
- Unit-style assert test for command stream bookkeeping logic that does not require a real device (`etna_cmd_stream_new(NULL, ...)`).

**Important symbols / configuration**
- `test_avail()` validates `etna_cmd_stream_avail()` across sizes:
1. size `0` -> stream creation expected `NULL`.
2. size `4` -> avail `2`.
3. size `20` -> avail `18`.
4. odd sizes `1` and `23` handled (`0`, `22` respectively).
- `test_emit()` ensures `etna_cmd_stream_emit()` decrements available dwords as commands are written.
- `test_offset()` checks `etna_cmd_stream_offset()` increments with emitted words.
- `#undef NDEBUG` keeps assertions enabled.

**Dependencies**
- Etnaviv command stream API from `drm/etnaviv_drmif.h`.
- Standard C `assert`, `stdio`.

**Integration role**
- Fast sanity test for in-memory command stream accounting (capacity reservation, write offset progression).
- Useful guard for refactors in command stream struct/layout logic.

**Risks / caveats**
- Only tests bookkeeping, not GPU submission or synchronization paths.
- Hardcoded expected avail values encode internal reserve policy; tests may break on intentional policy changes.
- No negative-path checks beyond invalid size 0 creation.

**Study notes**
- Implies command stream keeps a fixed reserved tail/headroom (avail is consistently `size - 2` for tested valid cases).
- Demonstrates minimal API surface needed for internal stream manipulation tests.

---

### `sources/graphics/mesa/src/etnaviv/drm/tests/meson.build`

**Purpose**
- Meson definitions for building two non-installed Etnaviv DRM test executables.

**Important symbols / configuration**
- Targets:
1. `etnaviv_cmd_stream_test` from `etnaviv_cmd_stream_test.c`.
2. `etnaviv_bo_cache_test` from `etnaviv_bo_cache_test.c`.
- Common build settings:
1. include dirs: `inc_etnaviv`, `inc_include`, `inc_src`.
2. `c_args : [no_override_init_args]`.
3. `gnu_symbol_visibility : 'hidden'`.
4. `install : false`.
5. `link_with : libetnaviv_drm`.

**Dependencies**
- `dep_libdrm`
- `dep_valgrind`
- `idep_mesautil`

**Integration role**
- Wires test sources into Mesa’s build graph, ensuring they compile/link against the same internal/public DRM utility stack as production code.
- Non-installing binaries indicate developer/CI usage, not runtime package artifacts.

**Risks / caveats**
- Buildability depends on internal Meson variables (`inc_*`, `libetnaviv_drm`, deps) being defined by parent build scripts.
- `dep_valgrind` as a hard dependency can block builds where valgrind dev files are absent unless project-wide options handle it.

**Study notes**
- This file is the authoritative place to add new Etnaviv DRM micro-tests and keep dependency parity with existing ones.

