# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-storage-target-mode.service.d/exit-on-failure.conf

Source group: `group-008536-96218745b28f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `exit-on-failure.conf` — `.../systemd-pcrphase-storage-target-mode.service.d/exit-on-failure.conf`

**Purpose**
- This is a systemd drop-in override that sets `FailureAction=exit` for `systemd-pcrphase-storage-target-mode.service`.
- It enforces fail-fast behavior: if that unit fails, systemd is instructed to exit rather than continue normally.

**Important symbols / configuration**
- `[Unit]`: unit-level policy section.
- `FailureAction=exit`: action to take when the unit transitions to failed.

**Dependencies**
- Depends on systemd unit semantics and the existence of `systemd-pcrphase-storage-target-mode.service`.
- No additional keys, commands, or external libraries are declared in this file.

**Integration role**
- Located under `mkosi.extra/.../systemd/...service.d/`, so it is an image-build customization (mkosi) applied as a drop-in during initrd/system image composition.
- Likely used to make PCR phase/storage-target mode failures immediately visible in controlled boot/test flows.

**Risks**
- Any transient or non-critical failure in the target service can terminate the manager flow early, potentially causing boot interruption in this mode.
- Debugging may require capturing logs before exit, since failure handling is intentionally strict.

**Study notes**
- Verify effective merged unit config with `systemctl cat systemd-pcrphase-storage-target-mode.service`.
- Check where this drop-in is included in mkosi profiles to understand whether it applies only to specific test/target modes or all builds.

