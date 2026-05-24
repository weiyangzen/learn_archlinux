# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu106/online

Source group: `group-030990-2b426ec606a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu106/online`

- **Purpose**
  - Fixture data point for libvirt host-CPU tests, modeling Linux sysfs CPU hotplug state for `cpu106`.
  - Content is `0`, meaning this CPU is expected to be **offline** in the `deconf-cpus` scenario.

- **Important symbols/configuration**
  - Effective key-value is: `cpu106/online = 0`.
  - Path shape mirrors sysfs: `.../cpu/cpu<N>/online`, where `<N>` is the logical CPU id.
  - This fixture belongs to the `linux-deconf-cpus` dataset (used as `linux-deconf-cpus` in test naming).

- **Dependencies**
  - Consumed indirectly by test code that remaps `/sys/devices/system` to fixture data (`virFileWrapperAddPrefix(...)` in `virhostcputest.c`).
  - Parsed into expected CPU bitmap via `virFileReadValueBitmap(..., "%s/cpu/online", SYSFS_SYSTEM_PATH)`.
  - Compared against runtime result of `virHostCPUGetMap()`.

- **Integration role**
  - One bit contributor in the expected online-CPU bitmap; for this file, bit/index `106` should be cleared.
  - Helps validate sparse/non-default online layouts in large CPU-id spaces (the surrounding fixture includes many high CPU IDs).

- **Risks**
  - Any accidental change (`0` -> `1`, extra malformed content) can flip expected bitmap semantics and fail `linuxTestHostCPUGetMap`.
  - Since this is tiny fixture data, failures can appear far from root cause (bitmap mismatch at aggregate level).

- **Study notes**
  - Neighboring entries confirm mixed topology (e.g., `cpu104=1`, `cpu105=0`, `cpu106=0`, `cpu112=1`), so this is not a trivial contiguous-online map.
  - When debugging, inspect both this per-CPU leaf file and aggregate `cpu/online` parsing behavior in `virhostcputest.c`.

