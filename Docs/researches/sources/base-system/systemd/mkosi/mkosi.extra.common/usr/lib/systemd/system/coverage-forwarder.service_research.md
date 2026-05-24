# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/coverage-forwarder.service

Source group: `group-008488-990945af94ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/coverage-forwarder.service`

**Purpose**
- Defines a late-shutdown/transition `oneshot` unit that runs `coverage-forwarder` to push coverage data into the journal before system teardown.

**Important symbols / configuration**
- `[Unit] Description=...`: intent is explicit: preserve/forward coverage data at shutdown time.
- `ConditionEnvironment=COVERAGE_BUILD_DIR`: unit is skipped unless this environment variable is present, gating behavior to coverage-enabled environments.
- `DefaultDependencies=no`: disables implicit ordering/deps; unit relies on explicit ordering only.
- `After=systemd-journald.socket` + `Requires=systemd-journald.socket`: ensures journald socket exists and is required for execution.
- `After=shutdown.target initrd-switch-root.target`
- `Before=final.target initrd-switch-root.service`: positions execution near end-of-life and during initrd switch-root path.
- `[Service] Type=oneshot`, `ExecStart=/usr/lib/systemd/coverage-forwarder`: single-run helper binary/script.
- `[Install] WantedBy=final.target initrd-switch-root.target`: unit is pulled in by both normal final shutdown and initrd switch-root flows.

**Dependencies**
- Hard runtime dependency: `systemd-journald.socket`.
- Functional dependency: executable `/usr/lib/systemd/coverage-forwarder` must exist and be runnable.
- Conditional dependency on environment setup: `COVERAGE_BUILD_DIR` must be exported into unit environment context.

**Integration role**
- Acts as a bridge between test/coverage collection and systemd journal persistence at teardown.
- Integrated into both shutdown (`final.target`) and initrd root handoff (`initrd-switch-root.target`), suggesting use in both regular booted systems and early boot/test images (mkosi context).

**Risks / edge cases**
- If `COVERAGE_BUILD_DIR` is missing/mis-scoped, unit silently won’t run (potentially lost coverage forwarding).
- With `DefaultDependencies=no`, incorrect explicit ordering elsewhere can break execution timing.
- If journald socket is unavailable late in shutdown, forwarding may fail despite ordering intent.
- Failures in `/usr/lib/systemd/coverage-forwarder` could drop coverage data unless separately retried/logged.

**Study notes**
- Verify where `COVERAGE_BUILD_DIR` is injected (kernel cmdline, drop-in, manager env, or test harness).
- Inspect `/usr/lib/systemd/coverage-forwarder` for failure handling, idempotency, and output format.
- Check companion units/timers for coverage collection lifecycle to ensure this is the terminal handoff step.

