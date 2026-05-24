# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/daemon/sdnotify_other.go

Source group: `group-035187-5890014f8ef1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sdnotify.go`
**Purpose**
Implements core `sd_notify` message sending to systemd via `NOTIFY_SOCKET` (Unix datagram socket).

**Important symbols / configuration**
- `SdNotifyReady`, `SdNotifyStopping`, `SdNotifyReloading`, `SdNotifyWatchdog`: predefined state payloads.
- `SdNotify(unsetEnvironment bool, state string) (bool, error)`:
  - Reads `NOTIFY_SOCKET`.
  - Optional `os.Unsetenv("NOTIFY_SOCKET")`.
  - Sends raw `state` bytes to systemd socket.
  - Return contract:
    - `(false, nil)`: unsupported (env absent)
    - `(false, err)`: supported but failed
    - `(true, nil)`: sent successfully

**Dependencies**
- Stdlib only: `net`, `os`.

**Integration role**
- Low-level primitive used by services/container runtime components to report lifecycle and watchdog state to systemd.
- Acts as transport layer; caller composes protocol payload text.

**Risks / edge cases**
- Uses whatever `state` string caller provides (no validation/format guard).
- `NOTIFY_SOCKET` unset behavior is silent success-ish (`false, nil`), so callers must check boolean.
- Unsetting env can affect later notification attempts in same process.

**Study notes**
- Focus on `unixgram` use and the tri-state return semantics; they are key to caller behavior.

---

## `sdnotify_other.go`
**Purpose**
Non-Unix fallback for monotonic timestamp helper.

**Important symbols / configuration**
- Build tag: `//go:build !unix`.
- `SdNotifyMonotonicUsec() string` always returns `""`.

**Dependencies**
- None.

**Integration role**
- Keeps API surface consistent across platforms while explicitly disabling monotonic timestamp support where unavailable.

**Risks / edge cases**
- Callers must handle empty string and avoid assuming monotonic metadata exists.

**Study notes**
- This file is purely portability glue via build constraints.

---

## `sdnotify_unix.go`
**Purpose**
Unix implementation of monotonic timestamp payload fragment for `sd_notify`.

**Important symbols / configuration**
- Build tag: `//go:build unix`.
- `SdNotifyMonotonicUsec() string`:
  - Calls `unix.ClockGettime(unix.CLOCK_MONOTONIC, &ts)`.
  - Returns `MONOTONIC_USEC=<microseconds>\n`.
  - Returns `""` if monotonic clock unavailable.

**Dependencies**
- `golang.org/x/sys/unix`
- Stdlib `strconv`

**Integration role**
- Helper for composing richer notify payloads (notably during reload flows, e.g., with `SdNotifyReloading`).

**Risks / edge cases**
- Empty string fallback requires caller-side conditional composition.
- Includes trailing newline intentionally; callers concatenating fields must account for formatting.

**Study notes**
- The timestamp source is monotonic clock, not wall time; good for ordering/duration semantics.

---

## `watchdog.go`
**Purpose**
Parses systemd watchdog env vars and reports whether current process should send watchdog pings, and at what interval.

**Important symbols / configuration**
- `SdWatchdogEnabled(unsetEnvironment bool) (time.Duration, error)`:
  - Reads `WATCHDOG_USEC`, `WATCHDOG_PID`.
  - Optional unsetting of both env vars.
  - Converts `WATCHDOG_USEC` to positive microsecond duration.
  - If `WATCHDOG_PID` is set, only enables when it matches `os.Getpid()`.
  - Return contract:
    - `0,nil`: disabled/not this PID
    - `0,err`: parse/validation failure
    - `interval,nil`: enabled

**Dependencies**
- Stdlib: `errors`, `fmt`, `os`, `strconv`, `time`.

**Integration role**
- Decision point before periodic `SdNotify(..., SdNotifyWatchdog)` loop; informs heartbeat cadence (`interval/2` per comments).

**Risks / edge cases**
- Uses `strconv.Atoi` (platform `int` width); extremely large values can overflow parse.
- Env vars are process-global; unsetting can impact later checks or child-process behavior.
- Invalid env values convert to hard errors rather than silent disable.

**Study notes**
- Understand the PID gate: watchdog may be configured for a specific process in multiprocess setups.

