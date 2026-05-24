# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/iscsi-init.service.d/10-asan.conf

Source group: `group-008545-4078497da3e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/iscsi-init.service.d/10-asan.conf`

### Purpose
Drop-in override for `iscsi-init.service` in sanitizer-enabled mkosi images. It ensures sanitizer runtime libraries are injected early enough to avoid startup failures when `iscsi-init` invokes `sh` and indirectly touches instrumented systemd NSS modules.

### Important symbols / configuration
- `[Service]`
- `EnvironmentFile=-/usr/lib/systemd/systemd-asan-env`
- Leading `-` means the environment file is optional; missing file does not fail unit loading.

### Dependencies
- `iscsi-init.service` must exist and load drop-ins from `iscsi-init.service.d/`.
- `/usr/lib/systemd/systemd-asan-env` is expected to define sanitizer-related env vars (notably `LD_PRELOAD` per comment context).
- Relies on sanitizer-built system components (ASan/possibly other sanitizers) where preload ordering matters.

### Integration role
Part of systemd’s mkosi sanitizer extras, scoped to early iSCSI init path. It is a targeted compatibility fix so sanitizer-instrumented builds remain boot/service-initialization functional instead of failing in shell/NSS resolution paths.

### Risks / caveats
- `LD_PRELOAD` can alter behavior globally for the service process tree; may mask or introduce issues specific to preload order.
- Optional env file behavior can create silent divergence: service works differently depending on whether `systemd-asan-env` is present.
- If env file contents drift (wrong library paths, incompatible sanitizer runtime), service startup regressions may reappear.

### Study notes
- Verify exact contents of `systemd-asan-env` to confirm which sanitizer libs are preloaded and for which architectures.
- Check whether other boot-critical units using shell/NSS have similar drop-ins, indicating a broader sanitizer bootstrap pattern.
- Trace failure mode mentioned in comment: shell invocation + NSS module load path under sanitizer instrumentation.

