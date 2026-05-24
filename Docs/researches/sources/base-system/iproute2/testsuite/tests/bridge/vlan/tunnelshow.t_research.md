# Research: sources/base-system/iproute2/testsuite/tests/bridge/vlan/tunnelshow.t

Source group: `group-003363-7205e08f9364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/tests/bridge/vlan/show.t`

### Purpose
Validates `bridge vlan` and `bridge vlan tunnelshow` output filtering behavior:
- Ports with no VLAN entries should not be listed in `bridge vlan`.
- Ports with VLANs but no tunnel mappings should not be listed in `bridge vlan tunnelshow` (expect header-only output).

### Important Symbols / Configuration
- `BR_DEV`, `VX0_DEV`, `VX1_DEV`: random interface names from `rand_dev`.
- `ts_ip`, `ts_bridge`, `ts_log`: test harness wrappers from `lib/generic.sh`.
- Creates:
  - Bridge device (`type bridge`).
  - Two VXLAN devices (`type vxlan`, `external`, dstports 4789/4790).
- Removes default VLAN 1 from `VX0_DEV` via `bridge vlan del ... vid 1`.

### Dependencies
- Test harness: `lib/generic.sh` (assert helpers like `test_on_not`, `test_lines_count`).
- Userland tools: `ip`, `bridge` (iproute2).
- Kernel/network support: bridge + VXLAN + VLAN filtering behavior.

### Integration Role
Acts as a regression guard for CLI dump semantics in bridge VLAN reporting, ensuring output excludes irrelevant ports and tunnel-less entries. Helps prevent noisy or incorrect `bridge vlan*` display changes.

### Risks / Fragility
- Assumes default VLAN 1 exists and can be deleted for the created enslaved port.
- Output shape assumptions (`test_lines_count 1` for header-only) can break if header formatting/output policy changes.
- Environment must support creating bridge/VXLAN interfaces and `external` VXLAN mode.

### Study Notes
- This test is primarily about *absence* checks, not content correctness of VLAN/tunnel mappings.
- The two negative cases are separated deliberately:
  - no VLAN config at all (`vlan` command),
  - no tunnel metadata (`tunnelshow` command).


## FILE: `sources/base-system/iproute2/testsuite/tests/bridge/vlan/tunnelshow.t`

### Purpose
Verifies `bridge vlan tunnelshow` handles:
- Single VLAN↔VNI mapping,
- VLAN/VNI ranges,
- Large VNI values (`> 16k`, explicitly `65556`),
- Expected summarized line count in output.

### Important Symbols / Configuration
- `BR_DEV`, `VX_DEV`: randomized bridge/VXLAN device names.
- Enables tunnel mapping support on bridge slave:
  - `ip link set dev $VX_DEV type bridge_slave vlan_tunnel on`
- Adds VLAN/tunnel entries:
  - `vid 1000` ↔ `id 1000`
  - `vid 1010-1020` ↔ `id 1010-1020`
  - `vid 1030` ↔ `id 65556`
- Assertions:
  - `test_on "1030\s+65556"` ensures large VNI appears.
  - `test_lines_count 4` constrains output structure.
- Also runs JSON dump path: `bridge -j vlan tunnelshow dev ...`.

### Dependencies
- `lib/generic.sh` test primitives.
- `ip`/`bridge` support for `vlan_tunnel` and `tunnel_info`.
- Kernel bridge/VXLAN VLAN tunnel feature availability.

### Integration Role
Covers positive-path tunnelshow behavior and serialization paths (plain + JSON). It protects against regressions in:
- parsing/programming tunnel metadata,
- printing large IDs,
- output aggregation/counting behavior.

### Risks / Fragility
- `test_lines_count 4` is formatting-sensitive; changes in line rendering or range expansion may fail test despite functional correctness.
- JSON dump is executed but not content-asserted, so JSON regressions may go undetected unless command failure occurs.
- Relies on platform support for bridge slave `vlan_tunnel on`; unsupported kernels/configs can fail setup.

### Study Notes
- Good focused coverage for boundary-ish VNI (`65556`) and range mapping behavior.
- Potential extension area: explicit assertions for JSON fields/structure, and negative tests for invalid tunnel ranges/IDs.

