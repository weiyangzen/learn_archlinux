# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-journald.service.d/10-stdout-tty.conf

Source group: `group-008548-53c22e5bee0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-journald.service.d/10-stdout-tty.conf`

### Purpose
Drop-in override for `systemd-journald.service` used in mkosi sanitizer builds to preserve sanitizer diagnostics that would otherwise be lost.

### Important symbols / configuration
- `[Service]`: systemd unit service section.
- `StandardOutput=kmsg`:
  - Redirects journald’s `stdout` to kernel message buffer (`/dev/kmsg` path via systemd abstraction).
  - Intended workaround because sanitizer output defaults to `stderr`, and this environment notes journald’s `stderr` is effectively discarded (`/dev/null`).

### Dependencies
- `systemd` unit drop-in mechanism (`*.service.d/*.conf`).
- Kernel log buffer (`kmsg`) availability.
- Sanitizer-instrumented journald binary/runtime in mkosi sanitizer scenario.

### Integration role
- Lives under mkosi sanitizer extras, so it is likely injected only for sanitizer-focused images/tests rather than normal production units.
- Ensures sanitizer crash/runtime reports from journald become visible via journal/kernel log path, improving debugging signal during system image validation.

### Risks / caveats
- Routing stdout to `kmsg` can increase kernel log noise.
- Potential log duplication/feedback complexity if journald is also ingesting kernel messages.
- Behavior is environment-specific; assumptions about `stderr` handling may not hold outside this mkosi setup.
- If left enabled beyond sanitizer workflows, could affect operational logging characteristics.

### Study notes
- Verify effective unit with `systemctl cat systemd-journald.service` in built image.
- Confirm message flow by triggering a sanitizer report and checking `journalctl -k` and regular `journalctl`.
- Check whether companion drop-ins alter `StandardError` or journald kernel input settings to avoid unintended loops.

