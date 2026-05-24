# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs-root.service.d/exit-on-failure.conf

Source group: `group-008498-2c34e002b8c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs-root.service.d/exit-on-failure.conf`

**Purpose**
- This is a systemd drop-in override for `systemd-pcrfs-root.service` that changes failure behavior.
- It sets the unit to terminate the system manager session on unit failure instead of continuing.

**Important symbols/configuration**
- `FailureAction=exit`: on service failure, PID 1/system manager executes the `exit` failure action (manager exits in applicable boot/container context).

**Dependencies**
- Requires the base unit `systemd-pcrfs-root.service` to exist.
- Depends on systemd drop-in loading semantics (`*.service.d/*.conf` merged into the unit).

**Integration role**
- Likely used in mkosi-built images/tests where failing PCR filesystem root setup should hard-stop the boot/runtime flow.
- Enforces fail-fast behavior, useful for CI/image validation so silent degradation is avoided.

**Risks**
- Aggressive failure policy: any failure in `systemd-pcrfs-root.service` can abort the manager/session, reducing recoverability/debug-at-runtime.
- Behavior impact differs by environment (container vs full OS boot), so failure consequences should be validated in target runtime.

**Study notes**
- Verify effective merged unit with `systemctl cat systemd-pcrfs-root.service`.
- Check whether other drop-ins also set `FailureAction` (last-wins merge behavior).
- Confirm intended semantics in this image type (mkosi often uses strict failure handling during build/test boot).

