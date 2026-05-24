# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/process/process.go

Source group: `group-035177-81f423739229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/process/process.go`

**Purpose**
- Defines a `Process` model and helpers to collect per-PID metadata from `/proc` (stat, status, cmdline, label, PID namespace) and derive runtime metrics (start time, elapsed time, CPU time).
- Provides batch construction (`FromPIDs`) with race-tolerant handling for disappearing processes.

**Important Symbols / Behavior**
- `type Process`: core struct with raw proc-derived fields (`Stat`, `Status`, `CmdLine`, `Label`, `PidNS`) plus resolved host identity fields (`Huser`, `Hgroup`).
- `New(pid, joinUserNS)`: orchestrates parsing pipeline; ignores PID-namespace permission errors only.
- `FromPIDs(pids, joinUserNS)`: skips `os.ErrNotExist` / `unix.ESRCH` to handle `/proc` race conditions.
- `LookupUID` / `LookupGID`: parse numeric IDs, attempt name lookup, fall back to numeric string if lookup fails.
- `SetHostData()`: maps effective UID/GID (`Status.Uids[1]`, `Status.Gids[1]`) to host names.
- `StartTime()`, `ElapsedTime()`, `CPUTime()`: convert kernel clock-tick values using `host.ClockTicks()` and `host.BootTime()`.

**Dependencies**
- Internal:
  - `github.com/containers/psgo/internal/proc` for all `/proc` parsing.
  - `github.com/containers/psgo/internal/host` for boot time and clock tick frequency.
- External:
  - `github.com/moby/sys/user` for UID/GID name resolution.
  - `golang.org/x/sys/unix` for `ESRCH` error matching.
  - Standard libs: `os`, `strconv`, `time`, `errors`, `fmt`.

**Integration Role**
- Acts as the normalization layer between low-level proc parsing and higher-level process/report formatting in psgo/podman code paths.
- Encapsulates error policy decisions (what to fail on vs. tolerate) that directly affect process listing robustness under container/runtime churn.

**Risks / Edge Cases**
- Time precision loss: `StartTime` and `CPUTime` divide ticks to whole seconds (truncation), dropping sub-second precision.
- `SetHostData` assumes `Status.Uids`/`Status.Gids` have at least two entries; relies on parser guarantees.
- `parsePIDNamespace` only suppresses permission errors; other transient read errors still fail `New`.
- UID/GID lookup intentionally hides lookup errors by returning numeric IDs, which may mask NSS/environment issues.
- Minor doc typo: comment says `StarTime` while method is `StartTime`.

**Study Notes**
- Review `proc.ParseStatus` contract for `joinUserNS` and UID/GID array layout to confirm `SetHostData` safety.
- Check `host.ClockTicks()`/`host.BootTime()` implementations for namespace/container semantics and monotonicity assumptions.
- If higher precision is needed, consider tick-to-duration conversion without truncating to seconds.

