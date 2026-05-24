# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-validatefs@.service.d/exit-on-failure.conf

Source group: `group-008492-99aab3b66f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-validatefs@.service.d/exit-on-failure.conf`

**Purpose**
- This is a systemd drop-in override for `systemd-validatefs@.service` instances.
- It sets a strict failure policy: if the unit fails, trigger manager-level `FailureAction=exit`.

**Important symbols / configuration**
- `[Unit]`
- `FailureAction=exit`: ties unit failure to an immediate exit action by the systemd manager (exact runtime effect depends on manager/environment).

**Dependencies**
- Depends on systemd unit drop-in merge behavior (`*.service.d/*.conf`).
- Applies only when `systemd-validatefs@.service` runs and enters failed state.

**Integration role**
- Located under `mkosi.extra.common`, so it is part of common image customization for mkosi-built systems.
- Acts as a policy hardening/control point to fail fast on filesystem validation failure.

**Risks**
- Can cause abrupt teardown/termination path when validation fails, reducing service continuity.
- May shorten time for post-failure diagnostics unless logs are captured externally/persistently.

**Study notes**
- Confirm where `systemd-validatefs@.service` is instantiated in this repo/image pipeline.
- Verify expected manager context (system vs user/container behavior) to understand exact semantics of `exit`.
- Check whether complementary logging/persistence is configured to preserve root-cause data after failure.

