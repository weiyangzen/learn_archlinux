# Research: sources/base-system/systemd/test/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.swap

Source group: `group-009124-338dc301b2c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.swap`

### Purpose
Expected generated `.swap` unit output for a `systemd-fstab-generator` test case (`test-21-swap-netdev`). It verifies how an `/etc/fstab` swap entry with `_netdev` is translated into a unit file.

### Important symbols / configuration
- `[Unit]`
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`: traces origin and behavior docs.
  - `SourcePath=/etc/fstab`: records generator input source.
  - `After=blockdev@dev-sdx1.target`: ordering dependency on device availability.
- `[Swap]`
  - `What=/dev/sdx1`: swap device path.
  - `Options=_netdev`: preserves fstab option signaling network-device semantics.

### Dependencies
- Implicit dependency on `systemd-fstab-generator` behavior.
- Ordering ties to `blockdev@dev-sdx1.target`.
- Depends on swap unit semantics in systemd (`.swap` unit handling).

### Integration role
This file acts as a golden expected artifact in the test suite: generator output is compared against it to detect regressions in swap unit generation, especially handling of `_netdev`.

### Risks / edge considerations
- Device naming (`/dev/sdx1`) is static test data; real systems may use stable IDs/UUIDs.
- If generator logic changes around `_netdev` handling or dependency wiring, this expected file may need synchronized updates.
- Ordering only shows `After=`; test may not cover all runtime dependency implications of network-backed block devices.

### Study notes
- Good minimal example of fstab-to-unit translation structure.
- Highlights that test expectations include both metadata (`SourcePath`, docs) and operational fields (`What`, `Options`, `After`).
- Useful anchor when studying how systemd generator encodes swap entries with special mount-like options.

