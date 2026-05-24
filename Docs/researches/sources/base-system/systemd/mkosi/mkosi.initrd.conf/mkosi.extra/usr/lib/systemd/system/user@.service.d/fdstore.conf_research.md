# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf

Source group: `group-008537-d00bda01c6b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf`

### Purpose
Drop-in override for `user@.service` inside the **initrd mkosi test environment** so FD store behavior is retained during tests. It prevents stored file descriptors from being discarded in initrd runs.

### Important symbols / configuration
- `[Service]`
- `FileDescriptorStoreMax=20`  
  Sets per-service FD store capacity to 20 descriptors.
- `FileDescriptorStorePreserve=yes`  
  Preserves FD store content across service manager reexec/reload boundaries relevant to initrd test flow.

### Dependencies
- Relies on systemd unit drop-in semantics (`user@.service.d/*.conf`).
- Effective only when this file is included in the mkosi initrd image build.
- Depends on systemd supporting FD store directives for service units.

### Integration role
- Test-only environment customization under mkosi/initrd extras.
- Targets `user@.service` specifically, likely for tests validating FD store persistence/transfer semantics in early boot/initrd context.
- Complements upstream/default unit behavior that otherwise drops FD store content in this environment.

### Risks
- Hardcoded low cap (`20`) may be insufficient if tests/services evolve to store more FDs.
- Scope is narrow to initrd image; divergence from host/rootfs behavior can hide non-initrd regressions.
- If unit naming/path changes upstream, drop-in may silently stop applying.

### Study notes
- Verify application with `systemctl cat user@.service` inside the built initrd test environment.
- Track which tests require FD store preservation to detect future stale config.
- If failures appear around dropped descriptors, first confirm this drop-in is present in the generated image and loaded at runtime.

