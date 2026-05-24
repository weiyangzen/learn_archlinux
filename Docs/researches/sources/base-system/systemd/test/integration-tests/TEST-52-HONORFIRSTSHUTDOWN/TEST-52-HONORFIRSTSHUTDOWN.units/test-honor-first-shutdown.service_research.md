# Research: sources/base-system/systemd/test/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service

Source group: `group-008989-60e695faef31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service`

### Purpose
Defines a test service used by integration test `TEST-52-HONORFIRSTSHUTDOWN` to exercise the “Honor First Shutdown” behavior.

### Important symbols / configuration
- `[Unit]`
  - `Description=Honor First Shutdown feature`
  - `After=multi-user.target`: service starts after the system reaches multi-user target.
- `[Service]`
  - `ExecStart=/usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/%N.sh`
    - `%N` expands to the unit name without suffix, resolving to the matching shell script.
  - `ExecStop=bash -c 'kill -KILL $MAINPID'`
    - force-kills the main process on stop.
  - `FailureAction=reboot`
    - on service failure, systemd triggers reboot.
- `[Install]`
  - `WantedBy=multi-user.target`: pulled in when multi-user target is started/enabled.

### Dependencies
- systemd unit processing and specifier expansion (`%N`).
- `bash` and `kill` availability.
- Test script at `/usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/`.

### Integration role
Acts as the harness unit for this integration test: it launches a long-running process and defines explicit stop/failure behavior so shutdown/failure paths can be observed.

### Risks / caveats
- `kill -KILL` bypasses graceful shutdown handlers by design.
- `FailureAction=reboot` is disruptive and test-specific; unsafe outside isolated test environments.
- Behavior depends on `$MAINPID` being correctly tracked by systemd.

### Study notes
- Check how this unit is installed/started by the surrounding test harness.
- Correlate with test assertions to see what exact “first shutdown” condition is being validated.

---

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.sh`

### Purpose
Minimal test payload process for the service; keeps the unit alive indefinitely.

### Important symbols / configuration
- Shebang: `#!/bin/bash`
- Output marker: `echo "Honor first shutdown test script"`
- Blocking behavior: `sleep infinity;`

### Dependencies
- `bash`
- `sleep` supporting `infinity` (GNU coreutils behavior expected).

### Integration role
Provides a predictable long-running `MAINPID` so the service unit can test stop/failure/shutdown logic deterministically.

### Risks / caveats
- Infinite sleep requires external termination; cannot self-complete.
- Portability concern if `sleep infinity` is unavailable on non-GNU environments.

### Study notes
- This script intentionally has no cleanup/traps; termination semantics are controlled entirely by the unit (`ExecStop`/manager behavior).

