# Research: sources/base-system/systemd/man/udev_enumerate_add_match_subsystem.xml

Source group: `group-008459-610c7915661d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/sysupdate.d.xml`
- **Purpose:** Man page for `sysupdate.d(5)`, defining `.transfer` files used by `systemd-sysupdate` for atomic-ish multi-resource updates.
- **Important symbols/config:** Three sections (`[Transfer]`, `[Source]`, `[Target]`); mandatory `Type=` and `MatchPattern=`; wildcard model centered on mandatory `@v` plus metadata wildcards (`@u`, `@f`, `@a`, `@g`, `@r`, `@t`, `@m`, `@s`, `@d`, `@l`, `@h`).
- **Dependencies:** `systemd-sysupdate(8)`, `sysupdate.features(5)`, GPT/UAPI specs, `SHA256SUMS`+`SHA256SUMS.gpg`, and optional GPG pubrings (`/usr/lib/systemd/import-pubring.pgp`, `/etc/systemd/import-pubring.pgp`).
- **Integration role:** Core schema for image-based A/B-style update orchestration across partitions/files/subvolumes and synchronized multi-transfer targets.
- **Risks:** Final rename phase is ordered but not fully atomic; bad filename ordering can expose boot entry before backing payload is complete; disabling `Verify=` weakens trust chain; mismatched `InstancesMax=` across transfers can leave incomplete version sets.
- **Study notes:** Pay special attention to source/target type compatibility matrix and feature gating (`Features=`, `RequisiteFeatures=`) because these control what actually participates in target updates.

### `sources/base-system/systemd/man/sysupdate.features.xml`
- **Purpose:** Man page for `sysupdate.features(5)`, defining optional update features via `.feature` files.
- **Important symbols/config:** `[Feature]` keys: `Description=`, `Documentation=`, `AppStream=`, `Enabled=`; default state is disabled if unspecified.
- **Dependencies:** Consumed by `systemd-sysupdate(8)` and referenced by transfers through `Features=`/`RequisiteFeatures=` in `sysupdate.d(5)`.
- **Integration role:** Lets distros ship update components that can be admin-enabled while still staying version-locked to the base target when enabled.
- **Risks:** Disabling a feature triggers cleanup/uninstall of its transfers; typoed feature names in transfers resolve to implicit disabled features.
- **Study notes:** Behavior differs from “components”: disabled features are skipped for update checks but still considered for ownership/vacuum logic.

### `sources/base-system/systemd/man/sysusers.d.xml`
- **Purpose:** Man page for `sysusers.d(5)`, declarative creation of system users/groups and memberships.
- **Important symbols/config:** Line types `u`/`u!`, `g`, `m`, `r`; supports explicit IDs, `uid:gid`, `uid:group`, or ID-from-path ownership probing; strict name syntax and precedence rules.
- **Dependencies:** Applied by `systemd-sysusers`; directly edits local passwd/group databases (not LDAP/NIS-backed identity sources).
- **Integration role:** Packaging-time/boot-time account provisioning for system services; pairs with `tmpfiles.d` for actual home/state directory creation.
- **Risks:** UID/GID collisions or poor naming can clash with admin users; using non-local identity assumptions can fail early boot resolution.
- **Study notes:** Strongly idempotent by design; overrides are mostly for blocking vendor-created accounts, not routine edits.

### `sources/base-system/systemd/man/tc.xml`
- **Purpose:** Shared manpage fragment documenting traffic-control directive fields.
- **Important symbols/config:** `Parent=`/`Handle=` for qdisc context; `Parent=`/`ClassId=` for traffic class context; class IDs use `major:minor` hex form.
- **Dependencies:** Linux `tc`/qdisc/class semantics and whichever systemd network config pages include this fragment.
- **Integration role:** Reusable XML include to avoid duplicating directive docs across network man pages.
- **Risks:** `Parent=` appears in multiple contexts with slightly different meaning; misreading context can cause wrong hierarchy binding.
- **Study notes:** Treat this file as partial schema documentation, not a standalone full configuration guide.

### `sources/base-system/systemd/man/threads-aware.xml`
- **Purpose:** Shared threading-safety policy snippet for APIs/manpages.
- **Important symbols/config:** Distinguishes “thread-agnostic” (`strict`) vs “thread-safe” (`safe`) sections; explicit `getenv()`/`setenv()` concurrency warning.
- **Dependencies:** POSIX env APIs and any man pages that include this fragment.
- **Integration role:** Centralizes thread-safety disclaimers used by multiple docs.
- **Risks:** Concurrent `setenv()` alongside APIs using `getenv()` can create undefined behavior.
- **Study notes:** Critical for callers building multithreaded wrappers around documented functions.

### `sources/base-system/systemd/man/timedatectl.xml`
- **Purpose:** Full CLI man page for `timedatectl(1)`.
- **Important symbols/config:** Core commands (`status`, `show`, `set-time`, `set-timezone`, `set-local-rtc`, `set-ntp`) and timesyncd-specific commands (`timesync-status`, `show-timesync`, `ntp-servers`, `revert`); options like `--monitor`, `--property=`, `--all`, `--value`.
- **Dependencies:** `systemd-timedated.service`, optionally `systemd-timesyncd.service`, plus RTC and timezone files (`/etc/adjtime`, `/etc/localtime`).
- **Integration role:** User/admin front-end for time control and NTP service toggling in systemd environments.
- **Risks:** `set-local-rtc 1` is documented as problematic; system/RTC synchronization direction can surprise if `--adjust-system-clock` is misunderstood.
- **Study notes:** Distinguish human-readable `status` vs machine-readable `show`/`show-timesync` for automation.

### `sources/base-system/systemd/man/timesyncd.conf.xml`
- **Purpose:** Man page for `timesyncd.conf(5)` and drop-ins configuring `systemd-timesyncd`.
- **Important symbols/config:** `[Time]` keys `NTP=`, `FallbackNTP=`, `RootDistanceMaxSec=`, `PollIntervalMinSec=`, `PollIntervalMaxSec=`, `ConnectionRetrySec=`, `SaveIntervalSec=`.
- **Dependencies:** `systemd-timesyncd.service`, `systemd-networkd.service` (for per-interface NTP servers), `systemd.time(7)` parsing.
- **Integration role:** Primary policy surface for NTP source preference and sync behavior.
- **Risks:** Aggressive poll/retry tuning can increase load or destabilize sync; bad server lists can force fallback behavior.
- **Study notes:** Drop-in precedence follows standard systemd config layering; empty-string assignment resets list options.

### `sources/base-system/systemd/man/tmpfiles.d.xml`
- **Purpose:** Man page for `tmpfiles.d(5)`, declarative filesystem object creation/cleanup/permissions/attributes.
- **Important symbols/config:** Extensive type matrix (`f`, `d`, `D`, `e`, `v/q/Q`, `L`, `C`, `r/R`, `z/Z`, `t/T`, `a/A`, `k/K`, etc.) plus modifiers (`+`, `!`, `-`, `=`, `~`, `^`, `$`), aging syntax, and specifiers.
- **Dependencies:** `systemd-tmpfiles(8)` units (`setup`/`clean`), SELinux/xattrs/ACL/capabilities tools, btrfs features for subvolume/qgroup behavior.
- **Integration role:** Foundational early-boot and maintenance mechanism; also used by static node setup workflows and user tmpfiles mode.
- **Risks:** Destructive operations (`R`, `D`, purge-marked `$`) and boot-only lines (`!`) are easy to misuse; ordering and overrides matter significantly.
- **Study notes:** Prefer service `RuntimeDirectory=`/`StateDirectory=` family for service-coupled paths; reserve tmpfiles for cross-service or lifecycle-independent objects.

### `sources/base-system/systemd/man/tpm2-crypttab.sh`
- **Purpose:** Practical shell recipe for TPM2 enrollment and `crypttab` integration with LUKS2.
- **Important symbols/config:** Uses `systemd-cryptenroll`, `systemd-cryptsetup`, `udevadm` stable links, `/etc/crypttab`, `/etc/fstab`, and initramfs rebuild commands (`dracut`, `update-initramfs`).
- **Dependencies:** TPM2 hardware, LUKS2 volume, systemd cryptsetup stack, distro-specific initramfs tooling.
- **Integration role:** Example operational flow complementing manpage docs; not executable as-is due placeholders (`/dev/sdXn`, UUID ellipses).
- **Risks:** Copy-paste without replacing placeholders is dangerous; binding only to PCR 7 has policy implications; editing `crypttab`/`fstab` incorrectly can break boot.
- **Study notes:** Emphasizes stable `/dev/disk/by-uuid` identifiers and explicit post-change validation steps.

### `sources/base-system/systemd/man/udev.conf.xml`
- **Purpose:** Man page for `udev.conf(5)` and `udev.conf.d` global daemon tuning.
- **Important symbols/config:** `udev_log=`, `children_max=`, `exec_delay=`, `event_timeout=`, `resolve_names=`, `timeout_signal=`.
- **Dependencies:** Consumed by `systemd-udevd`; some knobs mirror daemon CLI options.
- **Integration role:** Global policy control for event parallelism, latency, naming resolution strategy, and timeout behavior.
- **Risks:** High `exec_delay`/low `children_max` can stall coldplug; `resolve_names=never` forces root ownership fallback; too short `event_timeout` can kill legitimate helpers.
- **Study notes:** Config layering mirrors other systemd configs with `/etc` overriding vendor defaults.

### `sources/base-system/systemd/man/udev.xml`
- **Purpose:** Core `udev(7)` reference for rule syntax, matching, assignment, substitutions, and event behavior.
- **Important symbols/config:** Operators (`==`, `!=`, `=`, `+=`, `-=`, `:=`), major match keys (`ACTION`, `SUBSYSTEM`, `ATTR{}`, `ENV{}`, etc.), assignment keys (`SYMLINK`, `OWNER/GROUP/MODE`, `RUN`, `IMPORT`, `OPTIONS`), and substitution variables (`%k`, `%E{}`, `$env{}`, etc.).
- **Dependencies:** `systemd-udevd`, kernel uevents/sysfs, rule directories with precedence and masking semantics.
- **Integration role:** Central contract for device naming, permissions, tagging, and integration hooks used by distro/device stacks.
- **Risks:** Long-running `RUN`/`PROGRAM` actions block processing and are sandbox-restricted; conflicting symlink names and excessive tags can cause unpredictable/inefficient behavior.
- **Study notes:** Parent-matching keys (`KERNELS`, `SUBSYSTEMS`, `ATTRS`, `DRIVERS`) must match on the same ancestor device in a rule.

### `sources/base-system/systemd/man/udev_device_get_syspath.xml`
- **Purpose:** `libudev` API doc for querying core properties from `udev_device`.
- **Important symbols/config:** Accessors for syspath/sysname/devnode/devnum/devtype/subsystem/driver/action and parent traversal; `udev_device_get_is_initialized()`.
- **Dependencies:** `libudev.h`, objects created by device-constructor APIs.
- **Integration role:** Read-side API layer for consumers inspecting device metadata and hierarchy.
- **Risks:** Many getters can return `NULL`; returned strings are lifetime-bound to the device object; initialization status can be false for devices without matching rules.
- **Study notes:** File has no detailed Description section, so return-value and ownership semantics are the key practical contract.

### `sources/base-system/systemd/man/udev_device_has_tag.xml`
- **Purpose:** `libudev` API doc for tag/property/sysattr queries and sysattr mutation.
- **Important symbols/config:** `udev_device_has_tag()`, `udev_device_has_current_tag()`, list getters, `udev_device_get_property_value()`, `udev_device_get_sysattr_value()`, `udev_device_set_sysattr_value()`.
- **Dependencies:** `libudev`, udev tag model (sticky tags vs current-event tags), sysfs.
- **Integration role:** Supports filtering/inspection tooling and controlled sysfs writes from userspace.
- **Risks:** Distinguishing sticky tag presence from current-event tag state is easy to get wrong; NUL-containing sysattrs must be handled by direct file I/O, not these string APIs.
- **Study notes:** Negative return values indicate errors for boolean-looking APIs, so callers must not treat non-1 as plain false.

### `sources/base-system/systemd/man/udev_device_new_from_syspath.xml`
- **Purpose:** `libudev` constructors and refcount APIs for `udev_device`.
- **Important symbols/config:** Constructors from syspath/devnum/subsystem+sysname/device-id/environment; ref/unref lifecycle; device-id formats (`bMAJ:MIN`, `cMAJ:MIN`, `nIFINDEX`, `+subsystem:name`).
- **Dependencies:** `libudev`, sysfs, udev DB, environment keys for uevent-based construction.
- **Integration role:** Entry point for obtaining device objects before any property/tag/enumeration operations.
- **Risks:** `udev_device_new_from_environment()` requires mandatory uevent keys (`DEVPATH`, `SUBSYSTEM`, `ACTION`, `SEQNUM`); ownership errors can leak or UAF if ref/unref discipline is wrong.
- **Study notes:** Constructor results are augmented with udev DB properties, not raw sysfs only.

### `sources/base-system/systemd/man/udev_enumerate_add_match_subsystem.xml`
- **Purpose:** `libudev` filter-builder API for `udev_enumerate`.
- **Important symbols/config:** Match/nomatch by subsystem/sysattr, property, sysname, tag, parent, and initialized state.
- **Dependencies:** `udev_enumerate` objects from `udev_enumerate_new()`.
- **Integration role:** Intermediate query-building step before scanning devices/subsystems.
- **Risks:** File documents return codes but little semantics detail; ordering/combination behavior must be inferred from broader libudev usage.
- **Study notes:** Treat as composable filter API; check negative returns rigorously.

### `sources/base-system/systemd/man/udev_enumerate_new.xml`
- **Purpose:** `libudev` lifecycle API for enumeration contexts.
- **Important symbols/config:** `udev_enumerate_new()`, `udev_enumerate_ref()`, `udev_enumerate_unref()`.
- **Dependencies:** Base `udev` context.
- **Integration role:** Starting point for device scans and filtered enumerations.
- **Risks:** Missing unref causes leaks; using a freed context after unref-to-zero is invalid.
- **Study notes:** Intentionally minimal API; all substantive behavior lives in add-match/scan APIs.

### `sources/base-system/systemd/man/udev_enumerate_scan_devices.xml`
- **Purpose:** `libudev` API for executing enumeration and accessing results.
- **Important symbols/config:** `udev_enumerate_scan_devices()`, `scan_subsystems()`, `get_list_entry()`, `add_syspath()`, `get_udev()`.
- **Dependencies:** Prepared `udev_enumerate` context and `udev_list_entry` iteration helpers.
- **Integration role:** Converts filter criteria into concrete result lists for consumers.
- **Risks:** Empty result and failure can both surface as `NULL` list entry; caller must pair with return-code checks.
- **Study notes:** `add_syspath()` allows explicit seed paths in addition to broad scans.

### `sources/base-system/systemd/man/udev_list_entry.xml`
- **Purpose:** `libudev` list-node accessor/iteration API.
- **Important symbols/config:** `get_next()`, `get_by_name()`, `get_name()`, `get_value()`.
- **Dependencies:** Lists returned by device/enumerate APIs.
- **Integration role:** Common iterator primitive that glues together most libudev query results.
- **Risks:** Returned string pointers are tied to list-entry lifetime; not safe after owning object cleanup.
- **Study notes:** This is a low-level traversal surface; robust callers should guard every pointer hop for `NULL`.

