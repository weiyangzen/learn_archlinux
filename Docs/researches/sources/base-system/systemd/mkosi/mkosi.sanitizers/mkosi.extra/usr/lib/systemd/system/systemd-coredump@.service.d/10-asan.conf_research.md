# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-coredump@.service.d/10-asan.conf

Source group: `group-008547-372d756e54dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-coredump@.service.d/10-asan.conf`

### Purpose
Drop-in override for the templated `systemd-coredump@.service` that conditionally loads ASAN/LSAN-related environment settings to avoid sanitizer-triggered failures during coredump processing.

### Important symbols / configuration
- `[Service]`: systemd unit section for service-level runtime config.
- `EnvironmentFile=-/usr/lib/systemd/systemd-asan-env`
  - Leading `-` means “optional file”; startup continues if missing.
  - Pulls environment variables from `systemd-asan-env` when present (likely sanitizer tuning such as LSAN suppression/behavior).

### Dependencies
- Depends on systemd drop-in loading semantics for `*.service.d/*.conf`.
- Depends on optional file:
  - `/usr/lib/systemd/systemd-asan-env`
- Tied to behavior of:
  - `systemd-coredump`
  - `get_user_creds()` path that can involve systemd NSS modules (not shown here, inferred from comment).

### Integration role
- Lives in a mkosi sanitizer-specific extra tree, so it is likely included only in sanitizer-focused build/test images.
- Provides targeted runtime mitigation for coredump handling under ASAN/LSAN instrumentation without modifying the base unit file.

### Risks
- If `systemd-asan-env` is absent or incomplete, LSAN fatal behavior may still occur.
- Global sanitizer env settings from that file could affect `systemd-coredump` behavior beyond the intended workaround.
- Comment references a specific failure mode; if call paths change upstream, this workaround may become stale.

### Study notes
- Verify contents of `/usr/lib/systemd/systemd-asan-env` to understand exact sanitizer knobs.
- Check ordering/precedence against other `systemd-coredump@.service.d` drop-ins in the image.
- Confirm in journal logs whether this drop-in is loaded in sanitizer test boots (`systemctl cat systemd-coredump@.service`).

