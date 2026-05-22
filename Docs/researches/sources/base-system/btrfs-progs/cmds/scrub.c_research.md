# Research: `sources/base-system/btrfs-progs/cmds/scrub.c`

## Purpose
Implements the `btrfs scrub` command group (`start`, `cancel`, `resume`, `status`, `limit`) for checksum verification/repair orchestration, progress reporting, persistent state recording, and per-device throughput limiting.

## Important symbols and control surface
- Group registration: `DEFINE_GROUP_COMMAND_TOKEN(scrub)` with subcommands:
  - `cmd_scrub_start`, `cmd_scrub_cancel`, `cmd_scrub_resume`, `cmd_scrub_status`, `cmd_scrub_limit`.
- Core execution path: `scrub_start(...)` handles both start and resume modes.
- Thread model:
  - One scrub worker per device: `scrub_one_dev` (`BTRFS_IOC_SCRUB`).
  - Progress polling thread: `scrub_progress_cycle` (`BTRFS_IOC_SCRUB_PROGRESS`) plus optional AF_UNIX progress socket publishing.
- Persistent status file machinery:
  - Paths: `SCRUB_DATA_FILE`, `SCRUB_PROGRESS_SOCKET_PATH`.
  - Parser: `scrub_read_file` (state machine over key/value line format).
  - Writer: `scrub_write_file`, `scrub_write_progress`, temp-file rename update.
- Output/aggregation:
  - Full/raw: `print_scrub_full`.
  - Summaries/rates/ETA: `print_scrub_summary`, `print_scrub_dev`, `print_fs_stat`.
- Limit control: `read_scrub_device_limit`, `write_scrub_device_limit`, and `scrub limit` subcommand table output.

## Dependencies
- Kernel ioctl API for scrub start/progress/cancel and fs/device info.
- Sysfs helpers for `devinfo/<devid>/scrub_speed_max` throughput controls.
- pthreads, UNIX sockets, polling, file locking (`flock`) for multi-process coordination.
- Common tables/units formatting and device utilities.

## Integration role
Acts as a multi-device control plane above kernel scrub ioctls. It bridges long-running background jobs, resumable metadata persisted in `/var/lib/btrfs`, interactive status queries, and operational tuning (`--limit`, ioprio), while conforming to global command/logging framework.

## Risks and edge cases
- Concurrent state channels (kernel ioctl state + status file + progress socket) can diverge if process crashes or files are stale; code has force/staleness checks but complexity is high.
- Heavy reliance on thread synchronization and cancellation state (`pthread_setcancelstate`, mutexes) increases deadlock/race risk under maintenance.
- Status file parser is tolerant but custom and stateful; malformed data handling is nontrivial.
- Throughput limits are set then restored; failures in reset path can leave unexpected device limits.
- Backgrounding/fork + signal handling split between parent/child requires careful testing around interrupt behavior.

## Study notes
- Read `scrub_start` first (option handling, preflight checks, thread startup/join, return code semantics).
- Then inspect `scrub_progress_cycle` to understand progress publication and persistence.
- Finally map `cmd_scrub_status` and `cmd_scrub_limit` to see how historical and live data are merged for UX.
