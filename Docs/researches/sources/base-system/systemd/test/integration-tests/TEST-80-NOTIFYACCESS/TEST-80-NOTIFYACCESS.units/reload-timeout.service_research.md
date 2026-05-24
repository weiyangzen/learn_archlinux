# Research: sources/base-system/systemd/test/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/reload-timeout.service

Source group: `group-009022-a60c891fffdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `fdstore-nopin.service`
- **Purpose:** Defines a `Type=notify` test service that exercises fdstore behavior **without pinning across stop/start**.
- **Important config/symbols:**  
  - `NotifyAccess=all` allows notifications from any process in the cgroup.  
  - `FileDescriptorStoreMax=10` caps stored FDs.  
  - `FileDescriptorStorePreserve=restart` preserves FD store on restart only.  
  - `ExecStart=.../fdstore-pin.sh 0` selects non-pinned mode via arg `0`.
- **Dependencies:** `systemd-notify` behavior from script; systemd manager fdstore implementation.
- **Integration role:** One half of an A/B pair with `fdstore-pin.service` for preserve semantics comparison.
- **Risks:** Relies on shared `/tmp` state in script; test isolation matters.
- **Study notes:** Contrast expected `LISTEN_FDS` on 3rd invocation against pinned variant.

## `fdstore-pin.service`
- **Purpose:** Same test shape as above, but validates fdstore behavior **with persistent pinning**.
- **Important config/symbols:**  
  - `Type=notify`, `NotifyAccess=all`, `FileDescriptorStoreMax=10`.  
  - `FileDescriptorStorePreserve=yes` keeps fdstore over restart and stop/start.  
  - `ExecStart=.../fdstore-pin.sh 1` enables pinned path.
- **Dependencies:** Same as nopin service; script branch controlled by `PINNED=1`.
- **Integration role:** Positive case for persistent FD handoff.
- **Risks:** If cleanup fails, stale `/tmp/fdstore-*` files can skew later runs.
- **Study notes:** Primary expectation difference is `LISTEN_FDS=1` on invocation `N=2`.

## `fdstore-pin.sh`
- **Purpose:** Stateful verifier for fdstore persistence across three lifecycle events for pinned vs non-pinned services.
- **Important symbols/configuration:**  
  - Inputs: `PINNED` (`$1`), `COUNTER=/tmp/fdstore-invoked.$PINNED`, `FILE=/tmp/fdstore-data.$PINNED`.  
  - Uses `LISTEN_FDS` to assert whether systemd passed stored FD.  
  - Sends FD via `systemd-notify --fd=3 --fdname=...`.  
  - Final readiness via `systemd-notify --ready`.
- **Dependencies:** Bash, `/proc/self/fd/3`, systemd socket/fdstore env (`LISTEN_FDS`), `systemd-notify`.
- **Integration role:** Core oracle for `FileDescriptorStorePreserve` semantics in the unit tests.
- **Risks:**  
  - Global `/tmp` paths can collide across concurrent runs.  
  - `set -e` means any transient mismatch hard-fails test.  
  - Assumes fd number `3` mapping and exact content `"waldi"`.
- **Study notes:** Branch logic:  
  - `N=0`: create file, store FD.  
  - `N=1`: expect FD restored.  
  - `N=2`: expect restored only when `PINNED=1`; otherwise no FD.

## `fdstore-pin.target`
- **Purpose:** Aggregation target to start/order both fdstore test services.
- **Important config/symbols:**  
  - `Wants=fdstore-pin.service fdstore-nopin.service` pulls both in.  
  - `After=...` ensures target activation sequencing after both services.
- **Dependencies:** The two service units.
- **Integration role:** Single synchronization handle for test harness to exercise both scenarios together.
- **Risks:** `After=` controls ordering, not success; failed units may still allow target activation depending on harness expectations.
- **Study notes:** Useful for parallel scenario setup with shared assertion timeline outside this file.

## `notify.service`
- **Purpose:** Wrapper unit for `test.sh`, validating notify access and message acceptance/rejection paths.
- **Important config/symbols:**  
  - `Type=notify`, `NotifyAccess=all`, `ExecStart=.../test.sh`.
- **Dependencies:** `test.sh`, systemd notify protocol.
- **Integration role:** Entry point for main NOTIFYACCESS behavioral test sequence.
- **Risks:** Broad `NotifyAccess=all` is intentional for test but not production-safe default.
- **Study notes:** Actual logic lives in script; this unit mainly defines execution and notify mode.

## `reload-timeout.service`
- **Purpose:** Exercises `Type=notify-reload` behavior under reload signaling and timeout constraints.
- **Important config/symbols:**  
  - `Type=notify-reload` enables reload-state notifications.  
  - `TimeoutStartSec=40` sets startup/reload timing bound.  
  - `ExecStart=.../reload-timeout.sh`.
- **Dependencies:** `reload-timeout.sh`, systemd reload notify handling.
- **Integration role:** Dedicated scenario for READY/RELOADING transitions and signal timing.
- **Risks:** Timing-sensitive; tight or loaded environments may expose flakes.
- **Study notes:** Pair with script’s FIFO handshake and SIGHUP logic for full behavior.

## `reload-timeout.sh`
- **Purpose:** Simulates repeated reload cycles with SIGHUP handling and explicit notify state transitions.
- **Important symbols/configuration:**  
  - `COUNTER` incremented in `sighup_handler()`; writes `hupN` to `/tmp/syncfifo1`.  
  - `wait_for_signal notify_flag` runs `sleep infinity`, optionally emits `--ready`, then waits/terminates based on whether handler already fired.  
  - Emits `systemd-notify --reloading` multiple times; final cycle sends `--reloading --ready`.
- **Dependencies:** `/tmp/syncfifo1` and `/tmp/syncfifo2` coordination, signal delivery from manager/harness, `systemd-notify`.
- **Integration role:** Stress-tests reload sequencing and race handling for notify-reload services.
- **Risks:**  
  - FIFO protocol must match harness exactly (`sync_in ready`).  
  - Race still possible despite mitigation comments.  
  - Uses long-running sleeps; cleanup relies on external control.
- **Study notes:** The script explicitly documents and mitigates SIGHUP-before-child-ready races.

## `test.sh`
- **Purpose:** End-to-end NOTIFYACCESS permission test across main process changes, subprocess sends, and malformed error fields.
- **Important symbols/configuration:**  
  - FIFO sync helpers: `sync_out` -> `/tmp/syncfifo1`, `sync_in` <- `/tmp/syncfifo2`.  
  - Process identity manipulations: `systemd-notify --pid="$BASHPID"`, `MAINPID=$$`.  
  - Access change: `systemd-notify "NOTIFYACCESS=main"` then later `"NOTIFYACCESS=none"`.  
  - Sends accepted and intentionally bogus messages (`BOGUS1/2/3`, malformed `ERRNO/BUSERROR/VARLINKERROR` values).
- **Dependencies:** Bash subshell semantics, systemd notify credential checks, FIFO-driven external harness orchestration.
- **Integration role:** Primary behavioral script validating which notifications are honored or dropped under changing notify access and sender identity.
- **Risks:**  
  - Strong dependence on bash execution details (explicit workaround for subshell tail-command `execve` optimization).  
  - Non-ASCII/error payload tests may vary by parsing/validation layer.  
  - FIFO deadlock risk if harness steps diverge.
- **Study notes:** Key assertions are implicit (via harness/journal), not local `test` commands; review corresponding integration harness for pass/fail criteria.

