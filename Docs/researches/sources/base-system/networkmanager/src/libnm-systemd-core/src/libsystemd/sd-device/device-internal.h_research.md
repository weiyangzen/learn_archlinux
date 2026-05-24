# Research: sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-internal.h

Source group: `group-004055-90f4712c53a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-internal.h`
- **Purpose:** Internal state model for `sd_device` plus core internal setter/helper declarations.
- **Important symbols/config:**
  - `LATEST_UDEV_DATABASE_VERSION 1`.
  - `struct sd_device` stores identity (`syspath`, `devpath`, `sysname/sysnum`, `device_id`), kernel/event fields (`action`, `seqnum`, `subsystem`, `driver`, `devtype`), node metadata (`devname/devnum/devmode/devuid/devgid`), net/block fields (`ifindex`, `diskseq`), property/tag/devlink sets, parent/children caches, and multiple generation counters.
  - Boolean flags gate lazy loading and mutation (`uevent_loaded`, `db_loaded`, `sealed`, `*_outdated`, `*_set`, etc.).
- **Dependencies:** `sd-device.h`, private device API, `hashmap`, `set`, `time-util`.
- **Integration role:** Shared contract used by `sd-device.c` and `device-private.c` for lazy-read behavior, caching, serialization prep, and DB sync.
- **Risks:** Many mutable caches/flags require strict ordering; stale state is possible if generation counters or `*_outdated` flags are not maintained consistently.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-private.c`
- **Purpose:** Private helpers around property setters and udev DB path/read flow (in this fork, much upstream functionality is compiled out).
- **Important symbols/config:**
  - Active: `device_set_devuid`, `device_set_devgid`, `device_get_devnode_gid`, `device_read_db_internal`, and static `device_get_db_path`.
  - DB path format: `/run/udev/data/<device-id>`.
  - `device_read_db_internal(device, force)` skips reads when already loaded, or when `sealed` and not forced.
- **Dependencies:** UID/GID parsers (`user-util.h`), lazy loaders (`device_read_uevent_file`, `device_read_db_internal_filename`), `path_join`.
- **Integration role:** Bridges parsed textual values to typed fields and controls when DB is consulted.
- **Risks:** Large `#if 0 /* NM_IGNORED */` blocks mean reduced feature parity; header declarations may outlive disabled implementations, increasing maintenance drift risk.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-private.h`
- **Purpose:** Private API surface for cross-file internals (construction, parsing, DB/uevent operations, tag/devlink/property helpers).
- **Important symbols/config:**
  - Inline wrappers: `device_get_sysattr_unsigned()` and `device_read_db()` (`force=false`).
  - Exposes fuzzer-oriented entry: `device_read_db_internal_filename(...)`.
- **Dependencies:** `sd-device.h`, `chase.h`, `macro.h`.
- **Integration role:** Contract between main implementation (`sd-device.c`) and helpers (`device-private.c`, utilities).
- **Risks:** In this NM-adapted tree, some declarations correspond to code inside `NM_IGNORED`; consumers must avoid assuming full upstream surface is present.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-util.c`
- **Purpose:** Small utility helpers; in active code, only subsystem predicate remains.
- **Important symbols/config:**
  - Active: `device_in_subsystem(sd_device *device, const char *subsystem)` using `sd_device_get_subsystem` + `streq_ptr`.
- **Dependencies:** `device-private.h`, `device-util.h`, string helpers.
- **Integration role:** Common predicate used across parsing/ID-generation logic (e.g., block-vs-char handling).
- **Risks:** Because getter errors are ignored in predicate, unknown subsystem collapses to false; callers must handle ambiguity.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/device-util.h`
- **Purpose:** Iteration/logging macros and utility declarations for `sd_device`.
- **Important symbols/config:**
  - Iteration macros: `FOREACH_DEVICE_PROPERTY/TAG/CURRENT_TAG/SYSATTR/DEVLINK/CHILD`.
  - Logging wrappers: `log_device_*` macros enrich logs with `DEVICE=<sysname>` when available.
  - `device_property_can_set()` denies writes to kernel/udev-owned keys (e.g., `ACTION`, `DEVPATH`, `DEVLINKS`, `UDEV_DATABASE_VERSION`, `SYNTH_ARG_*`).
- **Dependencies:** `log.h`, `macro.h`, `strv.h`, `sd-device.h`.
- **Integration role:** Shared ergonomics and guardrails used by internal and consumer code.
- **Risks:** Macro-based iteration depends on stable iterator/generation behavior; mutating during iteration can invalidate traversal.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-device/sd-device.c`
- **Purpose:** Core implementation of active `sd_device` behavior in this fork: property store, uevent/DB parsing, identity derivation, and selective getters/setters.
- **Important symbols/config:**
  - Property core: `device_add_property_aux()` updates either `properties` or `properties_db`; bumps `properties_generation` and marks property buffers outdated for non-DB updates.
  - Setters/parsers: `device_set_devtype/ifindex/devname/devmode/devnum/diskseq/subsystem/driver`, `mangle_devname()`.
  - Uevent handling: `device_read_uevent_file()` parses `key=value` lines with FSM; routes through `handle_uevent_line()`, then applies deferred `MAJOR/MINOR`.
  - DB handling: `handle_db_line()` parses `G/Q/S/E/I/L/V` entries; `device_read_db_internal_filename()` parses file and marks `is_initialized/db_loaded`.
  - Identity: `sd_device_get_device_id()` chooses `b|c<maj:min>`, `n<ifindex>`, or `+<subsystem>:<sysname>` (special case for `drivers` includes `driver_subsystem`).
  - Property materialization: `device_properties_prepare()` lazily reads uevent+db and synthesizes `DEVLINKS`, `TAGS`, `CURRENT_TAGS` when outdated.
- **Dependencies:** extensive systemd utility layer (`parse-util`, `path-util`, `set/hashmap`, file I/O helpers, string helpers).
- **Integration role:** Main engine consumed by libnm-systemd-core callers for device metadata retrieval and normalization.
- **Risks:**
  - Many constructor/enumerator/sysattr APIs are `NM_IGNORED`; behavior is intentionally narrowed vs upstream.
  - Lazy I/O can race with device removal; code usually logs and continues, which may hide partial metadata loss.
  - `device_id` is cached once; later mutations to key identity fields could make cached ID stale if mutation occurs after first read.
  - Parser is permissive (invalid lines logged/ignored), so malformed input degrades silently rather than failing hard.

**Study notes**
- For call-flow tracing, follow: `sd_device_get_property_value()` -> `device_properties_prepare()` -> `device_read_uevent_file()` + `device_read_db()`.
- For ID/DB behavior, pair `sd_device_get_device_id()` with `device_get_db_path()` and `device_read_db_internal_filename()`.
- When comparing to upstream systemd, treat `NM_IGNORED` blocks as intentionally unavailable in this build.

