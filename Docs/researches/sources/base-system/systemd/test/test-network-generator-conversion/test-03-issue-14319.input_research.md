# Research: sources/base-system/systemd/test/test-network-generator-conversion/test-03-issue-14319.input

Source group: `group-009137-3001d3817de7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-network-generator-conversion/.gitattributes`

- **Purpose**: Applies a `generated` attribute to every file in this test directory.
- **Important symbols/configuration**: `*  generated` (glob `*` + attribute `generated`).
- **Dependencies**: Git attributes processing; any repo/tooling that interprets `generated` metadata.
- **Integration role**: Directory-level metadata for the network-generator conversion test fixtures, not runtime test logic.
- **Risks**: Meaning depends on external tooling conventions; if ignored, no functional test impact.
- **Study notes**: Check surrounding repo config/scripts to see whether `generated` affects diffs, linting, or review filters.

## FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-01-dhcp.input`

- **Purpose**: Minimal input fixture validating kernel cmdline conversion for DHCP-only boot networking.
- **Important symbols/configuration**: `ip=dhcp`.
- **Dependencies**: systemd network generator parser for kernel `ip=` syntax.
- **Integration role**: Baseline/“simple path” test case for conversion logic.
- **Risks**: Very narrow coverage; does not exercise interface naming, static addressing, DNS, or routes.
- **Study notes**: Compare expected generated output to verify defaults chosen under plain DHCP mode.

## FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.input`

- **Purpose**: Multi-line fixture for bridging two statically-described interfaces plus a bridge interface DHCP config.
- **Important symbols/configuration**:
  - Two static `ip=` entries bound to `eth0`/`eth1` with gateway/netmask/hostname and DNS fields.
  - `ip=bridge99:dhcp:1530:00:11:22:33:44:55` (bridge device with DHCP, MTU-like numeric field, MAC-like value).
  - `bridge=bridge99:eth0,eth1` (membership mapping).
- **Dependencies**: Parser support for legacy complex `ip=` fields and `bridge=` relation syntax; output generation for bridge + enslaved links.
- **Integration role**: Covers non-trivial conversion path where multiple interfaces must be correlated into one bridge topology.
- **Risks**:
  - Field-position parsing errors are easy in colon-delimited `ip=` forms.
  - Potential ambiguity around numeric/MAC fields without strict validation.
  - Ordering/correlation bugs between `ip=` records and `bridge=` mapping.
- **Study notes**: Verify produced configs correctly attach `eth0`/`eth1` to `bridge99`, and that per-link static config does not conflict with bridge DHCP behavior.

## FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-03-issue-14319.input`

- **Purpose**: Regression fixture linked to issue `14319`, combining NFS root boot args with static `ip=` network setup.
- **Important symbols/configuration**:
  - `root=/dev/nfs`
  - `nfsroot=10.99.37.240:/srv/netroot,v3,tcp`
  - `ip=10.99.37.44::10.99.10.1:255.255.0.0::enp3s0:off`
- **Dependencies**: Kernel cmdline parser handling mixed storage/network boot parameters; generator must ignore non-network keys while consuming `ip=`.
- **Integration role**: Ensures network conversion remains correct in initrd/netboot contexts where NFS root parameters are present.
- **Risks**:
  - Tokenization bugs when multiple boot args coexist on one line.
  - Regressions where `nfsroot`/`root` interfere with network field parsing.
- **Study notes**: Confirm parser isolates `ip=` correctly and generates deterministic network config for `enp3s0` in static/no-autoconf mode (`off`).

