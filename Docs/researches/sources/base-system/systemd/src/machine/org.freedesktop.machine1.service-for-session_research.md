# Research: sources/base-system/systemd/src/machine/org.freedesktop.machine1.service-for-session

Source group: `group-008728-bd39e1b5d99a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/machine/org.freedesktop.machine1.conf`

**Purpose**
Defines D-Bus bus-level ACLs for the `org.freedesktop.machine1` service (who can send/receive and which interfaces/methods are reachable).

**Important symbols/config**
- `<policy user="root">`: root may own the name and freely send/receive to it.
- `<policy context="default">`: default deny to destination `org.freedesktop.machine1`, then explicit allowlist.
- Allows generic metadata access:
  - `org.freedesktop.DBus.Introspectable`
  - `org.freedesktop.DBus.Peer`
  - `org.freedesktop.DBus.Properties` (`Get`, `GetAll`)
- Explicit method allowlists for:
  - `org.freedesktop.machine1.Manager`
  - `org.freedesktop.machine1.Machine`
  - `org.freedesktop.machine1.Image`
- `<allow receive_sender="org.freedesktop.machine1"/>` permits replies/signals from the service.

**Dependencies**
- D-Bus daemon policy engine and XML DTD.
- Method/interface names must stay synchronized with machine1 D-Bus API implementation.

**Integration role**
First authorization gate at bus level: controls *reachability* of methods before service-side checks (e.g., polkit) run.

**Risks**
- API drift: newly added methods not added here become unreachable to non-root callers.
- Over-broad method exposure relies on daemon-side policy checks; missing checks in code would become security-sensitive.

**Study notes**
Map each allowed method to service-side authorization paths in machine1 D-Bus handlers; verify privileged operations enforce polkit.

---

### `sources/base-system/systemd/src/machine/org.freedesktop.machine1.policy`

**Purpose**
Defines PolicyKit actions and default authorization behavior for machine/container/image operations in machine1.

**Important symbols/config**
- Action IDs such as:
  - `org.freedesktop.machine1.login`, `host-login`
  - `shell`, `host-shell`, `open-pty`, `host-open-pty`
  - `manage-machines`, `inspect-machines`
  - `create-machine`, `register-machine`
  - `manage-images`, `inspect-images`
- Defaults use `allow_any`, `allow_inactive`, `allow_active` with values like `auth_admin`, `auth_admin_keep`, `yes`.
- `annotate key="org.freedesktop.policykit.imply"` creates implication chains (granting one action implies others).

**Dependencies**
- polkit policy loader.
- References to login1 action IDs in implication annotations.
- gettext domain `systemd` for translatable descriptions/messages.

**Integration role**
Second authorization layer: bus allows method invocation; polkit determines whether operation is permitted for caller/session state.

**Risks**
- `allow_active=yes` on selected actions (`host-login`, `register-machine`) is intentionally permissive; must match threat model.
- Implication chains can unintentionally broaden granted capability if action boundaries change.

**Study notes**
Build a method→action matrix (which D-Bus methods check which action IDs) and verify implication graph matches intended least privilege.

---

### `sources/base-system/systemd/src/machine/org.freedesktop.machine1.service`

**Purpose**
D-Bus activation descriptor for system context, binding bus name to a systemd unit.

**Important symbols/config**
- `Name=org.freedesktop.machine1`
- `Exec=/bin/false`
- `User=root`
- `SystemdService=dbus-org.freedesktop.machine1.service`

**Dependencies**
- D-Bus service activation support.
- systemd unit `dbus-org.freedesktop.machine1.service` existing and correctly configured.

**Integration role**
Delegates activation to systemd rather than directly executing a daemon binary from D-Bus.

**Risks**
- If systemd unit alias/name mapping breaks, bus activation fails.
- `Exec=/bin/false` means direct exec fallback is intentionally nonfunctional.

**Study notes**
Trace installation/aliasing of `dbus-org.freedesktop.machine1.service` and confirm activation path in packaging/runtime layout.

---

### `sources/base-system/systemd/src/machine/org.freedesktop.machine1.service-for-session`

**Purpose**
Alternate D-Bus service descriptor for session context using the same bus name and systemd service mapping.

**Important symbols/config**
- Same as system variant except no explicit `User=root`.
- `Name=org.freedesktop.machine1`
- `Exec=/bin/false`
- `SystemdService=dbus-org.freedesktop.machine1.service`

**Dependencies**
- Session-bus handling of `.service` files.
- systemd activation target unit alias.

**Integration role**
Provides compatible activation metadata in environments where session bus files are used, while still routing to systemd-managed service.

**Risks**
- Name duplication across contexts can be confusing during debugging.
- Misdeployment could expose unexpected activation behavior in user sessions.

**Study notes**
Compare install locations and packaging rules for `*.service` vs `*-for-session` to understand when each is used.

---

### `sources/base-system/systemd/src/machine/test-machine-tables.c`

**Purpose**
Unit test validating enum/string conversion tables for machine-related types.

**Important symbols/config**
- Includes: `machine.h`, `test-tables.h`, `tests.h`
- Logging setup: `test_setup_logging(LOG_DEBUG)`
- Table checks:
  - `test_table(KillWhom, kill_whom, KILL_WHOM);`
  - `test_table(MachineClass, machine_class, MACHINE_CLASS);`
  - `test_table(MachineState, machine_state, MACHINE_STATE);`
- Returns `EXIT_SUCCESS` on pass.

**Dependencies**
- Test framework macros/functions from systemd test headers.
- Enum/table definitions in `machine.h` and associated generated/static tables.

**Integration role**
Regression guard in CI for string table completeness/roundtrip consistency when enums evolve.

**Risks**
- If new enum constants are added without table updates, test should fail (desired).
- Coverage is limited to listed tables; other machine-related mappings may be untested here.

**Study notes**
Locate `test_table` macro semantics to confirm whether it checks bidirectional mapping, sentinel handling, and invalid-value behavior.

