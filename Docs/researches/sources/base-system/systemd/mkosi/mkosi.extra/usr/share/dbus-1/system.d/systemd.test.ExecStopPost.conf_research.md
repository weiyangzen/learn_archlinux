# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.ExecStopPost.conf

Source group: `group-008504-e0d49d91537b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.ExecStopPost.conf`

**Purpose**
- Defines a D-Bus system bus policy for a test bus name used by systemd test coverage around `ExecStopPost`.
- Restricts ownership of the bus name to `root`.

**Important symbols / configuration**
- XML D-Bus config with `busconfig` root.
- `policy user="root"`: policy block applies only to root.
- `allow own="systemd.test.ExecStopPost"`: permits root to claim that well-known bus name.
- Includes standard D-Bus busconfig DTD declaration and SPDX license comment (`LGPL-2.1-or-later`).

**Dependencies**
- Consumed by `dbus-daemon` on the **system bus** via `/usr/share/dbus-1/system.d/`.
- Relies on D-Bus policy parsing and bus-name ownership semantics.
- Indirectly tied to systemd test assets in `mkosi.extra` image content.

**Integration role**
- Acts as test fixture configuration in mkosi-built environments.
- Enables a privileged test component/process to own `systemd.test.ExecStopPost` during execution, likely for validating `ExecStopPost` behavior that interacts with D-Bus.

**Risks / considerations**
- If installed outside intended test context, it grants an extra bus-name ownership permission to root (low risk but unnecessary in production).
- Filename/location indicates test-specific scope; accidental packaging into production images could create policy clutter.
- No explicit deny rules here; behavior depends on broader default/system policies.

**Study notes**
- Verify where/when this file is included in mkosi build profiles to confirm it is test-only.
- Cross-reference test units/scripts that request `systemd.test.ExecStopPost` to understand call flow and assertions.
- Compare with adjacent `systemd.test.*` D-Bus policy files for consistent privilege boundaries.

