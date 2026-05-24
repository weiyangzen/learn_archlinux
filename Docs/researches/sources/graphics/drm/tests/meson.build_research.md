# Research: sources/graphics/drm/tests/meson.build

Source group: `group-020533-83fce9d9f542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/tests/Android.bp`
- **Purpose**: Android Soong build entry for the `tests` subtree in libdrm sources.
- **Important symbols/config**:
  - `subdirs = ["*"]`: recursively includes all child build files.
  - `cc_library_headers { name: "libdrm_test_headers", export_include_dirs: ["."] }`: exposes test headers from this directory.
  - `vendor_available: true`: makes header module usable in vendor builds.
- **Dependencies**: Soong/Android build system semantics; no code-level deps here.
- **Integration role**: Build-system glue so test components under `tests/` can be discovered and include headers in Android builds.
- **Risks**:
  - Wildcard `subdirs` can pull in unexpected child modules if directory contents change.
  - Header export scope is broad (`"."`), which can leak internal test headers across modules.
- **Study notes**: Compare with `meson.build` to see feature parity gaps between Android and Meson test enablement.

---

### `sources/graphics/drm/tests/drmdevice.c`
- **Purpose**: Runtime probe tool/test that enumerates DRM devices and prints structured bus/device metadata, then re-queries per node with PCI revision flag.
- **Important symbols/config**:
  - `print_device_info(...)`: central formatter; handles `DRM_BUS_PCI/USB/PLATFORM/HOST1X/FAUX`.
  - `drmGetDevices2(0, NULL, 0)`: count devices first.
  - `drmGetDevices2(0, devices, max_devices)`: fetch list.
  - Node walk via `DRM_NODE_MAX` and `available_nodes` bitmask.
  - `drmGetDevice2(fd, DRM_DEVICE_GET_PCI_REVISION, &device)`: per-open-node metadata refresh including revision.
- **Dependencies**:
  - libdrm API (`xf86drm.h`).
  - OS interfaces: `open`, `close`, `errno`, `O_CLOEXEC`.
- **Integration role**: Validates/libdrm device discovery behavior and prints diagnostics useful for platform bring-up and bus-specific support checks.
- **Risks**:
  - Assumes bus-specific pointers are valid when `bustype` matches; malformed data would crash.
  - Returns `77` when no devices found (test-skip style), which CI harnesses must interpret correctly.
  - Permission-denied opens produce partial output; test outcome may depend on runtime privileges.
- **Study notes**: Good reference for libdrm device model fields and for how PCI revision retrieval differs between bulk and fd-based queries.

---

### `sources/graphics/drm/tests/drmsl.c`
- **Purpose**: Functional + microbenchmark test for libdrm skip-list helpers (`drmSL*`) and RNG helpers (`drmRandom*`).
- **Important symbols/config**:
  - `print(...)`: ordered iteration using `drmSLFirst`/`drmSLNext`.
  - `print_neighbors(...)`: validates `drmSLLookupNeighbors` edge behavior.
  - `do_time(size, iter)`: builds list, verifies sorted order, benchmarks repeated `drmSLLookup`.
  - Bench sizes: `100`, `1000`, `10000`, `100000`.
- **Dependencies**:
  - libdrm APIs from `xf86drm.h`.
  - `gettimeofday` for timing.
- **Integration role**: Regression/perf sanity check for skip-list implementation characteristics (ordering, neighbor lookup, lookup scaling).
- **Risks**:
  - Fixed stack array `keys[1000000]` is large but safe here; changing `size` beyond bounds would overflow.
  - Uses wall-clock microbenchmarks (`gettimeofday`), so noisy on shared/virtualized CI.
  - Calls `drmRandomDouble(ranstate)` without explicit destroy call shown; may be intentional API pattern but worth confirming ownership semantics.
- **Study notes**: Neighbor tests encode sentinel conventions (e.g., “next equals query key” at boundaries); useful when reimplementing or porting skip-list API behavior.

---

### `sources/graphics/drm/tests/hash.c`
- **Purpose**: Test harness for libdrm integer hash table (`drmHash*`) correctness and bucket-distribution characteristics under multiple key patterns.
- **Important symbols/config**:
  - `DIST_LIMIT`/`dist[]`: coarse histogram of chain lengths.
  - `compute_dist(...)`: reports `entries/hits/partials/misses` and bucket occupancy distribution.
  - `check_table(...)`: validates lookup return code/value and prints diagnostics.
  - Workloads: consecutive keys, page-aligned keys, and seeded random keys (`srandom(0xbeefbeef)`).
- **Dependencies**:
  - `xf86drm.h`, `xf86drmHash.h`.
  - libc RNG (`random`, `srandom`).
- **Integration role**: Exercises collision behavior and lookup correctness for libdrm’s fixed-size hash implementation, including repeated lookup passes.
- **Risks**:
  - Casts integers to `void *` (`(void *)(i << 16 | i)`), non-portable across strict pointer/integer models (test-only but architecture-sensitive).
  - Distribution assertions are observational only; no threshold-based fail criteria for quality of hashing.
  - Depends on deterministic libc RNG sequence for repeatability.
- **Study notes**: Useful for understanding expected diagnostics from `drmHashLookup` return codes and for evaluating collision patterns against key shapes.

---

### `sources/graphics/drm/tests/meson.build`
- **Purpose**: Meson build/test orchestration for libdrm test programs and test subdirectories.
- **Important symbols/config**:
  - `subdir(...)` for shared test suites (`util`, `modeprint`, `proptest`, etc.).
  - Feature-gated suites: `with_radeon`, `with_amdgpu`, `with_exynos`, `with_tegra`, `with_etnaviv`, `with_nouveau`.
  - Executables: `drmsl`, `hash`, `drmdevice` linking `libdrm`, with `include_directories : [inc_root, inc_drm]` and `c_args : libdrm_c_args`.
  - `drmdevice` optionally installed via `install : with_install_tests`.
  - Registered Meson tests: `test('hash', hash)`, etc.
- **Dependencies**:
  - Meson variables defined at higher scope (`inc_root`, `inc_drm`, `libdrm`, feature flags).
- **Integration role**: Primary non-Android entry point wiring unit/utility tests into configure-time feature selection and test execution.
- **Risks**:
  - Test coverage depends on feature flags; disabled GPU backends silently reduce exercised surface.
  - Runtime environment (DRM device access) affects `drmdevice` behavior despite successful build.
- **Study notes**: This file is the map of what test binaries exist and when they are built; pair with top-level Meson options to understand CI matrix coverage.

