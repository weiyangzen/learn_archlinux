# Research: sources/base-system/systemd/src/libsystemd/sd-device/test-sd-device.c

Source group: `group-008700-664dfe6e59cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-device/test-sd-device.c`

**Purpose**
- End-to-end and regression-oriented unit/integration tests for `sd-device` and `sd_device_enumerator` behavior against real `/sys`, `/dev`, udev state, and synthetic edge cases.
- Verifies object construction paths (`syspath`, `device_id`, `ifindex`, `devname`, `devnum`, `path`), attribute/property parsing, parent/child traversal, and filtering semantics.
- Contains issue-specific regression coverage (comments reference issues like `#37711`, `#17772`, `#23799`).

**Important Symbols / Configuration**
- Main test entrypoints: many `TEST(...)` blocks, especially:
  - `mdio_bus`, `sd_device_enumerator_devices`, `sd_device_enumerator_subsystems`
  - `sd_device_enumerator_filter_subsystem` (+ retry helpers)
  - `sd_device_enumerator_add_match_*` variants
  - `sd_device_get_child`, `sd_device_new_from_nulstr`, `sd_device_new_from_path`, `devname_from_devnum`, `device_add_property`
- Key helper functions:
  - `test_sd_device_one()` validates a single device across many getters/constructors.
  - `exclude_problematic_devices()` removes flaky CI targets (`loop*`, `dm-*`, some `net` interactions).
- Runtime gating/controls:
  - Privilege checks (`getuid`, `CAP_SYS_ADMIN`), chroot skip, `sd_booted()` skip.
  - `SYSTEMD_DEVICE_VERIFY_SYSFS=0` in `mdio_bus` synthetic setup.
  - Uses mount namespace fork (`pidref_safe_fork` + `FORK_NEW_MOUNTNS`) and tmpfs over `/sys/bus/`.
  - Inotify + udev queue coordination to reduce race in subsystem re-scan test.
  - `slow_tests_enabled()` limits iteration-heavy cases.

**Dependencies**
- Strongly coupled to systemd internals (`device-internal.h`, `device-private.h`, `udev-util.h`, `mount-util.h`, `hashmap.h`, etc.).
- Requires kernel/sysfs/devtmpfs behavior and often a booted host with udev.
- Depends on libmount availability (`dlopen_libmount`) and mounted `/sys` via `intro()`.

**Integration Role**
- Serves as high-surface regression safety net for `libsystemd/sd-device` API contracts and enumerator correctness under real system conditions.
- Mixes deterministic checks with environment-aware skips to remain usable in CI and containerized contexts.

**Risks**
- Inherently racy due to hot-plug/churn in devices; mitigated but not eliminated.
- Environment sensitivity (namespace, privilege, udev presence, chroot/container behavior) may cause skips or intermittent failures.
- Some assertions accept multiple errno outcomes, which improves robustness but can mask precise failure mode shifts.

**Study Notes**
- Read in clusters:
  1. Constructor/getter invariants (`test_sd_device_one`).
  2. Enumerator/filter semantics (`add_match_*`, parent/child, all_parents).
  3. Serialization/parsing (`new_from_nulstr`).
  4. Property validation/sanitization (`device_add_property`).
- Treat this file as executable API-spec behavior for `sd-device` under realistic Linux runtime variability.

