# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/99-SYSTEMD_UNIT_PATH.conf

Source group: `group-008502-689409ef77e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/99-SYSTEMD_UNIT_PATH.conf`

- **Purpose**
  - Drop-in override for `user@.service` that forwards `SYSTEMD_UNIT_PATH` into the service environment.
  - Enables tests or boot scenarios to control where user manager units are discovered.

- **Important symbols / configuration**
  - `[Service]`
  - `PassEnvironment=SYSTEMD_UNIT_PATH`: whitelists this host environment variable for the service process.

- **Dependencies**
  - Depends on systemd service drop-in semantics (`*.service.d/*.conf` merge behavior).
  - Effective only if `SYSTEMD_UNIT_PATH` is actually set in the spawning environment.

- **Integration role**
  - Part of mkosi extra rootfs customization for systemd test/runtime behavior.
  - Influences `user@.service` startup context without editing the main unit file.

- **Risks**
  - Environment-coupled behavior: missing or unexpected `SYSTEMD_UNIT_PATH` can change unit resolution unexpectedly.
  - Test/prod drift if this drop-in exists only in test images.

- **Study notes**
  - Verify precedence with other `user@.service.d` drop-ins.
  - Confirm where `SYSTEMD_UNIT_PATH` is set in the mkosi/test pipeline.

---

### `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf`

- **Purpose**
  - Configures `user@.service` for fd-store persistence in tests, especially across initrd → rootfs transition.

- **Important symbols / configuration**
  - `[Service]`
  - `FileDescriptorStoreMax=20`: allows storing up to 20 FDs.
  - `FileDescriptorStorePreserve=yes`: preserves fdstore contents across restart/reexec boundaries relevant to transition tests.

- **Dependencies**
  - Relies on systemd fdstore feature support in `user@.service`.
  - Tied to test cases that exercise fdstore behavior during boot phase handoff.

- **Integration role**
  - Ensures mkosi-built rootfs has matching unit behavior required by fdstore tests.
  - Prevents fdstore loss when moving from initrd system context to rootfs context.

- **Risks**
  - Hardcoded low cap (`20`) may be insufficient for expanded test coverage.
  - Setting is broad for `user@.service`; could mask issues if test assumptions differ from default distro behavior.

- **Study notes**
  - Cross-check test expectations for exact FD counts and preservation semantics.
  - Review whether this override should be test-only gated or documented as intentional divergence from defaults.

