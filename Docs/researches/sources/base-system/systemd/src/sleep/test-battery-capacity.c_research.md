# Research: sources/base-system/systemd/src/sleep/test-battery-capacity.c

Source group: `group-008830-90777f7c335f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sleep/battery-capacity.c`

- **Purpose**: Implements battery-capacity snapshotting and suspend-interval estimation logic used by suspend-then-hibernate when hardware battery trip alarms are unavailable or combined with timer logic.
- **Important symbols/configuration**:
  - `DISCHARGE_RATE_FILEPATH`: persistent cache at `/var/lib/systemd/sleep/battery_discharge_percentage_rate_per_hour`.
  - `system_battery_identifier_hash()`: binds stored discharge rates to machine+battery identity using sysattrs (`manufacturer`, `model_name`, `serial_number`) + machine/product IDs via SipHash.
  - `fetch_batteries_capacity_by_name()`, `get_capacity_by_name()`: read/store per-battery percentage keyed by `POWER_SUPPLY_NAME`.
  - `estimate_battery_discharge_rate_per_hour()`: computes `%/hour` from pre/post suspend capacities and elapsed boot-time.
  - `get_total_suspend_interval()`: estimates remaining suspend time from prior rates, subtracts 30-minute safety buffer.
  - `battery_trip_point_alarm_exists()`: verifies all batteries expose positive `alarm` sysattr (ACPI `_BTP`-style support).
- **Dependencies**:
  - `sd-device` enumeration and sysattr/property reads.
  - `battery-util.*` helpers (`battery_enumerator_new`, `battery_read_capacity_percentage`, power state helpers).
  - systemd utility layers: hashmap, parsing, file I/O, safe integer parse, time arithmetic, SipHash, ID128.
- **Integration role**:
  - Called from `sleep.c` custom suspend loop to decide wake timer durations and to refine future estimates across cycles.
  - Persistent file allows reuse across boots/sessions while reducing cross-device contamination via hash matching.
- **Risks/edge cases**:
  - Stored rates are rejected outside `(0,200)`, so extreme scenarios are dropped.
  - Rate file format is strict; malformed lines abort reads for that attempt.
  - Integer-like pointer encoding (`CAPACITY_TO_PTR`) relies on valid `0..100` capacity contract.
  - If battery names change between cycles, matching fails (`-ENOENT`) and estimation falls back.
  - File writes are append-like after first write in loop (`trunc=false`), creating one line per battery hash.
- **Study notes**:
  - Good candidate to inspect with `test-battery-capacity.c` and live `/sys/class/power_supply/*`.
  - Safety buffer (`-30min`) is a policy choice; check if configured elsewhere or intentionally hardcoded.

## `sources/base-system/systemd/src/sleep/battery-capacity.h`

- **Purpose**: Public interface for battery capacity/rate estimation used by sleep orchestration code.
- **Important symbols**:
  - Exposes five APIs: capacity fetch/get, suspend interval estimate, discharge-rate estimation update, alarm capability probe.
- **Dependencies**:
  - `hashmap.h`, and implicitly `usec_t` type availability from included compilation context.
- **Integration role**:
  - Included by `sleep.c` and tests; acts as the contract boundary for battery estimation subsystem.
- **Risks**:
  - Header does not include `time-util.h`; relies on transitive includes for `usec_t` in consumers.
- **Study notes**:
  - Keep this API stable if other sleep components or future daemons consume these helpers.

## `sources/base-system/systemd/src/sleep/meson.build`

- **Purpose**: Build wiring for `systemd-sleep` and its battery-capacity test.
- **Important symbols/configuration**:
  - `systemd-sleep` executable sources: `sleep.c`; extracted companion object: `battery-capacity.c`.
  - Test target `test-battery-capacity.c` linked with object set `['systemd-sleep']`.
  - Optional install of sample `sleep.conf` to `pkgconfigfiledir` when `install_sysconfdir_samples` is enabled.
- **Dependencies**:
  - Meson templates `libexec_template` and `test_template` defined in higher-level build scripts.
- **Integration role**:
  - Ensures battery estimation logic is compiled into runtime binary and separately testable.
- **Risks**:
  - Using `extract`/object reuse can hide linkage coupling; changes in `sleep.c` object contents may affect test linkage behavior.
- **Study notes**:
  - Verify whether tests run in CI with privileges/hardware assumptions (battery presence).

## `sources/base-system/systemd/src/sleep/sleep.c`

- **Purpose**: Main implementation of `systemd-sleep` verbs (`suspend`, `hibernate`, `hybrid-sleep`, `suspend-then-hibernate`) including pre/post hooks, EFI resume metadata, and suspend-to-hibernate control loops.
- **Important symbols/configuration**:
  - `execute()`: core path writing `/sys/power/*`, running `system-sleep` hooks, locking homed homes, structured logging.
  - `execute_s2h()`: orchestrates suspend-then-hibernate with two strategies:
    - Hardware-assisted path (battery alarm/APM wake + optional timeout timer).
    - `custom_timer_suspend()` fallback using estimated discharge rates.
  - `write_efi_hibernate_location()`: stores JSON metadata in EFI variable `HibernateLocation`.
  - `check_wakeup_type()`: parses DMI wakeup byte to detect APM timer wake.
  - `verb_operate()`: verb dispatch plus optional user-session freezer (`SYSTEMD_SLEEP_FREEZE_USER_SESSIONS`).
- **Dependencies**:
  - Extensive systemd internal libs (bus, unit freezer, sleep config parsing, hibernation device selection, file/IO/time helpers).
  - Kernel sysfs/proc interfaces: `/sys/power/state`, `/sys/power/mem_sleep`, `/sys/power/disk`, DMI raw table.
  - EFI support gated by `ENABLE_EFI`.
- **Integration role**:
  - Top-level control plane for system sleep transitions; consumes battery-capacity subsystem to improve suspend-then-hibernate behavior when hardware support is limited.
- **Risks/edge cases**:
  - DMI wakeup type parsing depends on SMBIOS table layout assumptions; failures are logged and may alter path choice.
  - Timer/manual wake discrimination relies on immediate `fd_wait_for_event(..., timeout=0)` checks.
  - Behavior varies significantly with AC power and `HibernateOnACPower`.
  - On failed hibernate in some flows, it falls back to suspend; operationally safe but may surprise policy expectations.
  - Uses many best-effort calls (hooks/home locking) that ignore failures by design.
- **Study notes**:
  - Map config-to-code: `sleep.conf` fields to `SleepConfig` usage points (`hibernate_delay_usec`, `suspend_estimation_usec`, allow flags, modes/states).
  - For debugging, follow structured log IDs `SD_MESSAGE_SLEEP_START/STOP`.

## `sources/base-system/systemd/src/sleep/sleep.conf`

- **Purpose**: Sample/default configuration template for sleep policy.
- **Important configuration knobs**:
  - Operation allows: `AllowSuspend`, `AllowHibernation`, `AllowSuspendThenHibernate`, `AllowHybridSleep`.
  - Kernel target settings: `SuspendState`, `HibernateMode`, `MemorySleepMode`.
  - S2H timing/power policy: `HibernateDelaySec`, `HibernateOnACPower`, `SuspendEstimationSec`.
- **Dependencies**:
  - Parsed by `parse_sleep_config()` (in other source files) and consumed by `sleep.c`.
- **Integration role**:
  - Administrative policy surface controlling which sleep operations are permitted and how S2H timing behaves.
- **Risks**:
  - Misconfiguration can disable operations or cause undesired hibernate timing.
- **Study notes**:
  - Use `systemd-analyze cat-config systemd/sleep.conf` to inspect effective merged config including drop-ins.

## `sources/base-system/systemd/src/sleep/test-battery-capacity.c`

- **Purpose**: Basic runtime test for battery-capacity helpers; validates enumeration and suspend-interval retrieval behavior.
- **Important symbols**:
  - `TEST(fetch_batteries_capacity_by_name)`:
    - fetches map
    - logs capacities
    - calls `get_total_suspend_interval()` twice with 1s gap
    - accepts `>=0` or `-ENOENT` for interval.
  - `intro()` warns when non-root.
- **Dependencies**:
  - Real system battery/sysfs/environment; not a pure unit test.
  - test framework macros (`DEFINE_TEST_MAIN_WITH_INTRO`).
- **Integration role**:
  - Smoke/regression check for helper API contracts and non-crashing behavior on target hosts.
- **Risks**:
  - Environment-sensitive; can be flaky or non-informative on systems without batteries or required permissions.
- **Study notes**:
  - Treat as integration smoke test, not deterministic correctness proof of discharge estimation math.

