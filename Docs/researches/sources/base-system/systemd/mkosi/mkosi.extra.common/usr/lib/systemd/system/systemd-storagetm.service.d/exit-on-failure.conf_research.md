# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-storagetm.service.d/exit-on-failure.conf

Source group: `group-008491-14939dda4828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `exit-on-failure.conf` ([sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-storagetm.service.d/exit-on-failure.conf](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-storagetm.service.d/exit-on-failure.conf))

### Purpose
A systemd drop-in override for `systemd-storagetm.service` that sets a hard failure policy.

### Important symbols / configuration
- `[Unit]`
- `FailureAction=exit`
  - Tells systemd to trigger the `exit` failure action if this unit fails.

### Dependencies
- Depends on systemd unit semantics (`FailureAction=` in unit files).
- Applies only in combination with the base `systemd-storagetm.service` unit (this file is a `.d` drop-in, not a standalone unit).

### Integration role
- Acts as a policy layer in mkosi’s extra common image content.
- Ensures failure of `systemd-storagetm.service` escalates beyond normal restart/fail state into manager-level exit behavior.

### Risks / operational impact
- Aggressive failure handling: a single service failure can terminate the manager context.
- May reduce debuggability in unstable environments because the system can exit quickly after failure.
- Behavior impact depends on manager context (system vs user/containerized runtime), so test in target boot/runtime mode.

### Study notes
- Confirm what `systemd-storagetm.service` does in this tree to assess whether `exit` is appropriate severity.
- Check for complementary settings in the main unit (`Restart=`, `OnFailure=`, dependencies) to understand full failure flow.
- Validate expected behavior in mkosi-built images with an intentional failure test.

