# Research: sources/base-system/systemd/test/test-fstab-generator/test-21-swap-netdev.fstab.expected/remote-fs.target.requires/dev-sdx1.swap

Source group: `group-009130-48a4be5f4839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-21-swap-netdev.fstab.expected/remote-fs.target.requires/dev-sdx1.swap`

**Purpose**
- This is an expected generated unit file used by a `systemd-fstab-generator` test (`test-21-swap-netdev`).
- It validates how an `/etc/fstab` swap entry with `_netdev` is translated into a `.swap` unit and wiring under `remote-fs.target.requires`.

**Important symbols / configuration**
- `[Unit]`
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` records provenance.
  - `SourcePath=/etc/fstab` ties generated output back to fstab.
  - `After=blockdev@dev-sdx1.target` enforces ordering after the block device target appears.
- `[Swap]`
  - `What=/dev/sdx1` sets the swap device.
  - `Options=_netdev` preserves fstab semantics indicating network-related device handling.

**Dependencies**
- Implicit dependency on `systemd-fstab-generator` behavior and parser rules.
- Ordering dependency on `blockdev@dev-sdx1.target`.
- Placement under `remote-fs.target.requires` indicates integration with remote-fs boot ordering logic in this test scenario.

**Integration role**
- Acts as a golden/fixture artifact for regression testing: generator output is compared against this exact unit content.
- Confirms that `_netdev` swap entries are not treated as generic local swap only, but integrated with remote-fs target linkage expectations for boot sequencing.

**Risks / fragility**
- Highly sensitive to formatting and exact field output; minor generator output changes can fail tests.
- Device-path-specific fixture (`/dev/sdx1`) may hide edge cases for UUID/LABEL or mapped devices.
- If generator dependency logic evolves, this expected file may become stale and produce false negatives.

**Study notes**
- Compare this fixture with non-`_netdev` swap expected outputs to isolate `_netdev` effects.
- Check companion test inputs (`*.fstab`) and target directory layout to understand why this unit is required by `remote-fs.target`.
- Track whether `After=blockdev@...` is consistently emitted across device naming forms.

