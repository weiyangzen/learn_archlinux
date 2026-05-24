# Research: sources/base-system/shadow/tests/system/tests/privileged/test_privileged_useradd.py

Source group: `group-007270-ab8d224ff11c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/system/tests/privileged/test_privileged_useradd.py`

### Purpose
Privileged system test validating `useradd --btrfs-subvolume-home` behavior in Shadow’s test framework. It checks that creating a user with this flag creates `/home/<user>` and that the home is a Btrfs subvolume.

### Important symbols / configuration
- `pytestmark`:
  - `pytest.mark.privileged`: requires elevated privileges.
  - `pytest.mark.topology(KnownTopology.ShadowPrivileged)`: binds test to privileged Shadow topology.
- `test_useradd__btrfs_subvolume_home(shadow: Shadow)`:
  - Uses `shadow.host.btrfs.loopback_mount("/home")` context to provide Btrfs-backed `/home`.
  - Calls `shadow.useradd("tuser --btrfs-subvolume-home")`.
  - Assertions:
    - `shadow.fs.exists("/home/tuser")`
    - `shadow.host.btrfs.subvolume_exists("/home", "tuser")`

### Dependencies
- `pytest`
- Internal framework:
  - `framework.roles.shadow.Shadow`
  - `framework.topology.KnownTopology`
  - `shadow.host.btrfs` helpers (`loopback_mount`, `subvolume_exists`)
  - `shadow.fs.exists`
  - `shadow.useradd`

### Integration role
Acts as an end-to-end privileged regression test for `useradd` Btrfs integration. It validates real filesystem semantics via topology/role abstractions, not just command exit status.

### Risks / gaps
- Hardcoded username `tuser` may collide if cleanup/isolation is weak.
- Verifies existence and subvolume status only; does not validate ownership, permissions, or `/etc/passwd` fields.
- Assumes Btrfs loopback mount helper is reliable; failures there could mask `useradd` behavior.
- No explicit negative-path coverage (e.g., unsupported FS, missing flag behavior comparison).

### Study notes
- This is a topology-scoped privileged test, so failures may be environment/topology-related before app logic.
- The `loopback_mount("/home")` wrapper is central: understanding its lifecycle/cleanup is important when diagnosing flakes.
- Naming pattern `test_useradd__...` suggests focused feature slices for `useradd`; adjacent tests likely cover other flags/options.

