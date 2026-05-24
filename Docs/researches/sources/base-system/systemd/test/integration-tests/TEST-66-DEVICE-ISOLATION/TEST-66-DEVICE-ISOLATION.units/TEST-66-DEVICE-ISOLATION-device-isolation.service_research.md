# Research: sources/base-system/systemd/test/integration-tests/TEST-66-DEVICE-ISOLATION/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service

Source group: `group-009008-f4bf86ef5d81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-66-DEVICE-ISOLATION/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service`

### Purpose
Defines an integration-test service that exercises systemd device isolation (`DevicePolicy=strict`) while still allowing minimal access to one device node (`/dev/null` read-only). It is intended to generate observable output indicating whether device restrictions are enforced correctly.

### Important symbols / configuration
- `[Unit] Description=Service that uses device isolation`
- `[Service] DevicePolicy=strict`  
  Denies device access by default, requiring explicit allow rules.
- `DeviceAllow=/dev/null r`  
  Only read access to `/dev/null` is granted.
- `StandardOutput=file:/tmp/TEST-66-DEVICE-ISOLATION.serviceresults`  
  Captures stdout to a deterministic test artifact file.
- `ExecStartPre=rm -f /tmp/TEST-66-DEVICE-ISOLATION.serviceresults`  
  Ensures clean output before execution.
- `ExecStart=bash -c "while true; do sleep 0.01 && echo meow >/dev/null && echo thisshouldnotbehere; done"`  
  Tight loop that repeatedly attempts write redirection to `/dev/null` and emits a marker line.

### Dependencies
- systemd service manager features: `DevicePolicy`, `DeviceAllow`, file-backed `StandardOutput`.
- Runtime tools: `bash`, `sleep`, `echo`, `rm`.
- Filesystem paths: `/dev/null`, `/tmp/TEST-66-DEVICE-ISOLATION.serviceresults`.

### Integration role
Part of `TEST-66-DEVICE-ISOLATION` integration suite. This unit likely acts as a probe workload: if device isolation blocks the `/dev/null` write path as expected (only `r` allowed), service behavior/output should reflect enforcement, and test harness can inspect `/tmp/TEST-66-DEVICE-ISOLATION.serviceresults`.

### Risks / edge cases
- Infinite loop with 10ms sleep can produce heavy log/output churn if not terminated promptly by test harness.
- Semantics depend on shell redirection opening `/dev/null` for write; failure mode may terminate shell or alter loop behavior.
- Writes to `/tmp` assume writable tmpfs and stable path handling in test environment.

### Study notes
- Key test axis is mismatch between `DeviceAllow=/dev/null r` and attempted `>/dev/null` write redirection.
- Output marker `thisshouldnotbehere` appears designed as a negative signal for failed isolation logic.
- Correlate with companion units/harness scripts in `TEST-66-DEVICE-ISOLATION` to confirm expected pass/fail conditions and cleanup behavior.

