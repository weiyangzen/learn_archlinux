# Research: sources/base-system/systemd/src/libsystemd/sd-device/device-enumerator-private.h

Source group: `group-008699-109f48e65931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-enumerator-private.h`
- **Purpose:** Private interface for `sd_device_enumerator` internals (scan/add/match/iterate helpers not exposed as public API).
- **Important symbols/config:** `MatchInitializedType` controls initialization filtering (`NO`, `YES`, `ALL`, `COMPAT`); `FOREACH_DEVICE_AND_SUBSYSTEM` macro iterates sorted/loaded results.
- **Dependencies:** Relies on forward types from `sd-forward.h` and core `sd_device`/`sd_device_enumerator` objects.
- **Integration role:** Shared contract between enumerator implementation and related sd-device internals.
- **Risks/study notes:** `MATCH_INITIALIZED_COMPAT` is behaviorally special and affects backward-compatible enumeration semantics.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-enumerator.c`
- **Purpose:** Full device/subsystem enumeration engine over `/sys` and udev tag indices, with rich filtering and deterministic ordering.
- **Important symbols/config:** `sd_device_enumerator` state (filter sets/hashmaps, cache flags, sort state), `MatchFlag`, `DeviceEnumerationType`; prioritized subsystem ordering and special sort rules (sound control nodes last within card, md/dm later).
- **Dependencies:** Uses `sd-device` getters/builders, `device-filter` match helpers, sysfs directory walkers, set/hashmap/strv utilities, fnmatch.
- **Integration role:** Backend for public iterator APIs (`sd_device_enumerator_get_device_first/next`, subsystem variants) and combined scans; feeds higher layers expecting stable event/order semantics.
- **Risks:** Heavy race handling by design (disappearing sysfs entries) can yield partial results; cached `scan_uptodate` must be invalidated on every filter mutation; parent crawling can be expensive on large trees.
- **Study notes:** Follow call chain `*_add_match_* -> scan_uptodate=false -> scan_* -> enumerator_sort_devices`; understand three scan modes: tags, parent subtree, full bus/class.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-filter.c`
- **Purpose:** Shared filter primitives for sysattr/property match maps and parent path prefix checks.
- **Important symbols/config:** `update_match_strv()` manages hashmap key -> list-of-patterns with clear-on-null semantics; `device_match_sysattr()` and `device_match_parent()` enforce include/exclude logic.
- **Dependencies:** `Hashmap`, `Set`, `path_startswith`, `strv_fnmatch_or_empty`, `sd_device_get_sysattr_value`.
- **Integration role:** Reused by enumerator and monitor receive-path filtering to keep matching behavior consistent.
- **Risks/study notes:** Parent matching is prefix-based syspath logic; malformed/overbroad parent prefixes can unintentionally match large subtrees.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-filter.h`
- **Purpose:** Header contract for shared device filter helpers.
- **Important symbols/config:** Declares `update_match_strv`, `device_match_sysattr`, `device_match_parent`.
- **Dependencies:** Forward declarations from `sd-forward.h`.
- **Integration role:** Small abstraction boundary avoiding duplicated filter code.
- **Risks/study notes:** Behavior details (e.g., null-value semantics) live in `.c`, so callers should read implementation comments before changing match policy.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-internal.h`
- **Purpose:** Core internal `sd_device` object layout and low-level mutator prototypes.
- **Important symbols/config:** Large `struct sd_device` state: identity fields, cached uevent/db/sysattr/property/tag/devlink data, iterator generations, parent/children cache, lifecycle flags (`sealed`, `db_loaded`, `is_initialized`, etc.); DB version constants.
- **Dependencies:** `iterator.h`, `sd-device.h`, container types (`Hashmap`, `Set`, `OrderedHashmap`).
- **Integration role:** Central data model consumed by all sd-device internals (construction, monitor, enumerator, DB IO).
- **Risks/study notes:** Many invariants are flag-driven and lazy-loaded; mutation must keep generation counters and “outdated” flags synchronized.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-monitor-private.h`
- **Purpose:** Private monitor construction/sending APIs and netlink group enum.
- **Important symbols/config:** `MonitorNetlinkGroup` (`NONE`, `KERNEL`, `UDEV`) and helpers for address exchange/unicast trust.
- **Dependencies:** `sd-forward.h`, sockaddr union type usage in implementation.
- **Integration role:** Internal extension layer used by tests and monitor implementation internals.
- **Risks/study notes:** `_INVALID = -EINVAL` pattern mirrors internal enum validation style across module.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-monitor.c`
- **Purpose:** Netlink-based device event monitor: socket lifecycle, event-loop integration, filter setup (BPF + userspace), send/receive framing.
- **Important symbols/config:** `sd_device_monitor` state (socket/address/filter sets, multicast bookkeeping, callback/event objects); `monitor_netlink_header` with magic/hash/bloom fields; `UDEV_MONITOR_MAGIC`.
- **Dependencies:** Linux netlink/filter headers, sd-event, `device-private` parsing (`device_new_from_nulstr`), shared filter helpers, UID namespace mapping checks.
- **Integration role:** Receives kernel/udev events into `sd_device`, applies filter chain (`subsystem/devtype`, tag, sysattr, parent), delivers callback; also used for userspace forwarding via `device_monitor_send`.
- **Risks:** Security-sensitive sender validation (PID/group/SCM credentials/UID namespace) and parser bounds checks are critical; BPF only accelerates subsystem/tag, while sysattr/parent remain userspace-filtered (possible buffer pressure).
- **Study notes:** Trace lifecycle `new -> filter_add -> filter_update -> start -> receive`; stop/start drops/restores multicast groups and flushes queued data.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-private.c`
- **Purpose:** Internal device mutation, parsing from strv/nulstr, DB read/write/index maintenance, tag/devlink/property bookkeeping.
- **Important symbols/config:** `device_add_property*`, `device_new_from_{strv,nulstr}`, `device_verify`, `device_update_db`, `device_read_db_internal`, generation helpers, action string table.
- **Dependencies:** Parsers (`safe_atou*`, `extract_first_word`), file/db helpers, set/hashmap/string utilities, time/user helpers.
- **Integration role:** Bridge between raw event/property streams and consistent `sd_device` object state; persistence layer under `/run/udev/data` and `/run/udev/tags`.
- **Risks:** DB format parsing/writing must stay backward-compatible (`V:` versioning); partial parse failures are often logged-and-continued, so callers must tolerate incomplete metadata.
- **Study notes:** Understand split between runtime properties vs DB properties; empty/non-empty value semantics affect both visibility and persistence.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-private.h`
- **Purpose:** Internal API surface for non-public sd-device operations.
- **Important symbols/config:** Constructors from low-level encodings, sysattr typed getters, cache helpers, DB lifecycle, tag/devlink/property mutation, trigger/open helpers.
- **Dependencies:** Public `sd-device.h` plus forward declarations.
- **Integration role:** Shared internal header tying together `sd-device.c`, monitor, enumerator, utility code, and tests.
- **Risks/study notes:** Function set is broad; when changing signatures/semantics, impact spans multiple translation units and tests.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-util.c`
- **Purpose:** Helper utilities around `sd_device` for devnode resolution/opening, logging fields, subsystem/devtype predicates, seat lookup, mutable-property policy.
- **Important symbols/config:** `devname_from_devnum`, `device_open_from_devnum`, `device_make_log_fields`, `device_is_subsystem_devtype`, `device_property_can_set`.
- **Dependencies:** `device-private` constructors/getters, devnum/fd/string utilities.
- **Integration role:** Convenience layer reused by monitor/logging/tests and callers needing consistent checks.
- **Risks/study notes:** `device_property_can_set` encodes protected keys; changes alter what userspace may override.

## `sources/base-system/systemd/src/libsystemd/sd-device/device-util.h`
- **Purpose:** Macros + declarations for utility and iteration patterns.
- **Important symbols/config:** Iteration macros (`FOREACH_DEVICE_PROPERTY`, `FOREACH_DEVICE_TAG`, `FOREACH_DEVICE`, etc.), device-aware log wrappers, subsystem/devtype helper declarations.
- **Dependencies:** Public `sd-device` API and logging.
- **Integration role:** Ergonomic layer standardizing iteration/log style across codebase/tests.
- **Risks/study notes:** Iterator macros assume stable generation behavior; mutating collections during iteration can terminate traversal by design.

## `sources/base-system/systemd/src/libsystemd/sd-device/sd-device.c`
- **Purpose:** Core implementation of public sd-device API: creation from multiple identities, lazy metadata loading, sysattr IO/cache, parent/child traversal, property/tag/devlink APIs, trigger and safe open semantics.
- **Important symbols/config:** Object init/free, `device_set_syspath` verification/chase logic, constructors (`from_syspath/devnum/ifname/subsystem+sysname/device_id/path`), uevent/db parsing, sysattr cache (`SysAttrCacheEntry`), iterator generation guards, `sd_device_open` diskseq checks.
- **Dependencies:** Large set of filesystem/netlink/path/parse helpers; internal APIs from `device-private.h` and struct layout from `device-internal.h`.
- **Integration role:** Foundation library used by enumerator and monitor; defines correctness/security boundaries for path validation and metadata trust.
- **Risks:** Path chasing and sysfs verification are subtle; cached error/value behavior can mask transient changes until cache clear; lazy-loading plus sealing flags create state-dependent behavior that is easy to misuse.
- **Study notes:** Key flows: creation -> `device_set_syspath` -> lazy `device_read_uevent_file`/`device_read_db`; also review property/tag/devlink generation counters for iterator validity.

## `sources/base-system/systemd/src/libsystemd/sd-device/test-device-util.c`
- **Purpose:** Unit/integration tests for utility predicates, logging macros, and subsystem/devtype/sysname helper behavior across device classes.
- **Important symbols/config:** `TEST(log_device_full)`, `TEST(device_in_subsystem_devtype_sysname_startswith)`, `DEFINE_TEST_MAIN_WITH_INTRO`.
- **Dependencies:** Real `/sys` presence and live device objects (`net/lo`, block enumeration).
- **Integration role:** Guards semantic contracts of helper predicates and logging wrappers.
- **Risks/study notes:** Environment-sensitive expectations (mounted `/sys`, available devices) can vary in containers/CI.

## `sources/base-system/systemd/src/libsystemd/sd-device/test-sd-device-monitor.c`
- **Purpose:** End-to-end monitor tests: start/stop, send/receive, filter variants (subsystem/tag/sysattr/parent), filter removal, running-state checks.
- **Important symbols/config:** Test scaffolding `prepare_monitor`, `prepare_loopback`, `send_by_enumerator`, callback-driven event exit.
- **Dependencies:** Root privileges, writable `/sys`, loopback netdev, optional `sda`; private monitor APIs for unicast setup.
- **Integration role:** Verifies monitor protocol framing + filter correctness + event-loop interaction.
- **Risks/study notes:** Several tests intentionally limit sent-device count due to non-BPF sysattr/parent filtering and potential `EAGAIN` buffer pressure.

## `sources/base-system/systemd/src/libsystemd/sd-device/test-sd-device-thread.c`
- **Purpose:** Threading sanity test around reference/unreference behavior for `sd_device`.
- **Important symbols/config:** Creates loopback device, iterates properties, unrefs from a pthread, checks pointer cleared.
- **Dependencies:** `pthread`, loopback device availability.
- **Integration role:** Minimal regression check for cross-thread unref safety expectations.
- **Risks/study notes:** Narrow coverage; it checks one unref path rather than full concurrent access safety of mutable operations.

