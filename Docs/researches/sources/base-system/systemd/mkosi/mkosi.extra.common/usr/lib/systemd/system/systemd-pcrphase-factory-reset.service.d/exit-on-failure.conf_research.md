# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-pcrphase-factory-reset.service.d/exit-on-failure.conf

Source group: `group-008490-c873ddc0d604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-pcrphase-factory-reset.service.d/exit-on-failure.conf`

**Purpose**
- This drop-in overrides unit behavior for `systemd-pcrphase-factory-reset.service` by setting `FailureAction=exit`.
- It enforces a hard reaction on service failure instead of allowing normal continuation.

**Important symbols / configuration**
- `[Unit]`: Unit metadata/behavior section.
- `FailureAction=exit`: Tells PID 1 what to do when the unit fails; here, perform an `exit` action (terminate manager/runtime context as defined by systemd for this environment).

**Dependencies**
- Depends on systemd unit drop-in merge behavior (`*.service.d/*.conf`).
- Effective only if base unit `systemd-pcrphase-factory-reset.service` exists and is started.
- Semantics rely on systemd’s `FailureAction=` implementation and environment (system vs user manager, container/init context).

**Integration role**
- Acts as a policy hardening layer in mkosi extra config.
- Likely used to make factory-reset PCR phase failures fail-fast during image boot/provisioning/testing flows.

**Risks**
- Can cause abrupt termination on failure, reducing recoverability/debug continuity.
- Behavior can differ by runtime context; incorrect assumptions about `exit` action scope may cause unexpected shutdown/termination effects.

**Study notes**
- Verify final merged unit with `systemctl cat systemd-pcrphase-factory-reset.service`.
- Confirm exact `FailureAction=exit` behavior in the target systemd version/docs and runtime context.
- Check whether companion drop-ins also set `SuccessAction`, `OnFailure`, or restart policies that interact with this setting.

