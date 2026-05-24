# Research: sources/base-system/systemd/src/timedate/org.freedesktop.timedate1.service

Source group: `group-008861-8e900cbe2d97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/timedate/hwclock-util.c`
- Purpose: thin RTC access layer for reading/writing hardware clock via `/dev/rtc` using Linux `RTC_RD_TIME`/`RTC_SET_TIME` ioctls.
- Important symbols:
- `hwclock_get(struct tm *tm)`: opens RTC, reads into caller-provided `struct tm` (input+output), maps driver `EINVAL` to `-ENODATA`, sets `tm_isdst = -1`.
- `hwclock_set(const struct tm *tm)`: opens RTC and writes time.
- Dependencies: Linux RTC kernel API (`<linux/rtc.h>`), `ioctl`, systemd error/fd helpers (`RET_NERRNO`, `_cleanup_close_`).
- Integration role: used by `timedated` property/method paths (`RTCTimeUSec`, `SetTime`, `SetLocalRTC`, timezone changes when RTC is local).
- Risks:
- hardcoded `/dev/rtc` path (systems exposing only `/dev/rtc0` may depend on symlink/device setup).
- timezone fields in `struct tm` are intentionally not initialized by RTC read; callers must handle correctly.
- `-ENODATA` handling relies on kernel/driver behavior mapping.
- Study notes: important invariant is RTC values are treated as calendar fields, with UTC/local interpretation decided by higher-level logic (`timedated.c`).

### `sources/base-system/systemd/src/timedate/hwclock-util.h`
- Purpose: public interface for RTC utility functions within timedate component.
- Important symbols:
- `int hwclock_get(struct tm *tm);`
- `int hwclock_set(const struct tm *tm);`
- Dependencies: forward declaration path through `shared-forward.h` for `struct tm`.
- Integration role: decouples low-level RTC ioctl code from daemon logic.
- Risks: minimal; ABI is simple and pointer-mutating behavior of `hwclock_get` must be understood by callers.
- Study notes: header signals `hwclock_get` mutates provided struct beyond plain output semantics.

### `sources/base-system/systemd/src/timedate/meson.build`
- Purpose: build/install wiring for timedate daemon, CLI, and DBus/polkit metadata.
- Important configuration:
- Builds `systemd-timedated` (libexec, DBus-enabled) from `timedated.c` + `hwclock-util.c` when `ENABLE_TIMEDATED`.
- Builds `timedatectl` when `ENABLE_TIMEDATECTL`, with `libm` dependency.
- Installs `org.freedesktop.timedate1.{conf,service,policy}` only if timedated enabled.
- Dependencies: Meson templates (`libexec_template`, `executable_template`), feature flags from `conf`.
- Integration role: ties code to runtime policy/service activation assets.
- Risks: feature-flag mismatches can produce client/server asymmetry (e.g., CLI present without daemon or missing DBus policy install).
- Study notes: `timedatectl` links `libm` mainly for math in NTP status formatting (`exp2`, etc.).

### `sources/base-system/systemd/src/timedate/org.freedesktop.timedate1.conf`
- Purpose: DBus bus policy for ownership and messaging around `org.freedesktop.timedate1`.
- Important configuration:
- `root` can own service name and send/receive to it.
- default context allows send/receive (method calls/signals) but not owning.
- Dependencies: DBus daemon policy loader.
- Integration role: allows unprivileged clients to talk to timedated while restricting bus-name ownership.
- Risks: authorization is not here; real privilege gating is polkit in daemon methods.
- Study notes: this file governs bus routing permissions, not per-method authorization decisions.

### `sources/base-system/systemd/src/timedate/org.freedesktop.timedate1.policy`
- Purpose: polkit action definitions for privileged timedate operations.
- Important configuration:
- Actions: `set-time`, `set-timezone`, `set-local-rtc`, `set-ntp`.
- Defaults are `auth_admin_keep` for any/inactive/active sessions.
- `set-time` implies `set-timezone` and `set-ntp`.
- Dependencies: polkitd + daemon calls to `bus_verify_polkit_async_full(...)` with matching action IDs.
- Integration role: central auth policy consumed by `timedated` DBus methods.
- Risks:
- broad `auth_admin_keep` can keep authorization cached longer than some environments want.
- implication chain means granting time changes also grants timezone/NTP toggling.
- Study notes: action IDs must stay aligned with strings used in `timedated.c`.

### `sources/base-system/systemd/src/timedate/org.freedesktop.timedate1.service`
- Purpose: DBus service activation descriptor mapping name to systemd unit.
- Important configuration:
- `Name=org.freedesktop.timedate1`
- `SystemdService=dbus-org.freedesktop.timedate1.service`
- `Exec=/bin/false` (handoff to systemd activation path, not direct daemon launch)
- `User=root`
- Dependencies: system bus activation + systemd DBus activation bridge.
- Integration role: ensures requests to bus name activate the proper systemd unit.
- Risks: misconfigured unit alias/activation path would break on-demand startup.
- Study notes: `/bin/false` is intentional in systemd-managed DBus activation patterns.

### `sources/base-system/systemd/src/timedate/timedatectl.c`
- Purpose: CLI client for querying/changing timedate and timesyncd state over DBus.
- Important symbols/configuration:
- Core verbs: `status`, `show`, `set-time`, `set-timezone`, `list-timezones`, `set-local-rtc`, `set-ntp`.
- Timesyncd verbs: `timesync-status`, `show-timesync`, `ntp-servers`, `revert`.
- `StatusInfo` and `NTPStatusInfo` model DBus properties.
- `print_status_info`/`print_ntp_status_info` render human-readable table output.
- Parser flags: `--monitor`, `--adjust-system-clock`, `--property/-P`, `--value`, `--all`, transport options (`--host`, `--machine`).
- Dependencies: heavy use of `sd-bus`, `sd-event`, systemd bus/property mapping and table-format helpers.
- Integration role:
- talks to `org.freedesktop.timedate1` (timedated) and `org.freedesktop.timesync1` (timesyncd).
- also touches network manager DBus path (`GetLinkByName`, `SetLinkNTP`, `RevertLinkNTP`) via bus locator constants.
- Risks:
- mixed transport semantics: when remote and `TimeUSec` unavailable, status may degrade to warning/`n/a`.
- NTP status decode assumes strict struct signatures; DBus interface drift would break parsing.
- `--monitor` keeps event loop running and depends on terminal capabilities for clean refresh UX.
- Study notes: good reference for DBus method signatures used by timedated; check `bus_timedate` call signatures for compatibility audits.

### `sources/base-system/systemd/src/timedate/timedated.c`
- Purpose: privileged DBus service implementing timedate control (timezone, system clock, RTC mode, NTP enablement, timezone listing).
- Important symbols/configuration:
- `Context` holds timezone state, local RTC flag, polkit registry, DBus-call cache, in-flight SetNTP calls, tracked NTP units.
- NTP unit discovery:
- env override `SYSTEMD_TIMEDATED_NTP_SERVICES` (colon-separated), otherwise `.list` files from `systemd/ntp-units.d`.
- DBus interface/vtable at `/org/freedesktop/timedate1` with properties:
- `Timezone`, `LocalRTC`, `CanNTP`, `NTP`, `NTPSynchronized`, `TimeUSec`, `RTCTimeUSec`.
- Methods:
- `SetTime`, `SetTimezone`, `SetLocalRTC`, `SetNTP`, `ListTimezones`.
- Uses asynchronous polkit checks (`bus_verify_polkit_async_full`).
- Dependencies:
- kernel clock APIs (`clock_settime`, `adjtimex`), RTC helpers (`hwclock_*`), systemd manager DBus APIs for unit start/stop/enable/disable, bus/event framework.
- Integration role:
- server-side counterpart to `timedatectl`.
- coordinates between wall-clock/RTC state and systemd-managed NTP services.
- emits property-changed signals for clients.
- Risks:
- NTP toggling is async and stateful (`SET_NTP_IN_FLIGHT_MAX`, job tracking); race/queue saturation returns `EAGAIN`.
- enabling NTP selects first loaded candidate unit; ordering of discovered units affects behavior.
- RTC/localtime transitions are complex and can silently log-and-continue on conversion or RTC errors.
- time set is refused if before `TIME_EPOCH` (build-time guard), which may surprise in recovery scenarios.
- Study notes:
- `context_update_ntp_status` cache suppression within one DBus transaction is a key optimization/consistency point.
- `ntp_synced()` intentionally ignores `STA_UNSYNC` and uses `maxerror < 16s` heuristic.

