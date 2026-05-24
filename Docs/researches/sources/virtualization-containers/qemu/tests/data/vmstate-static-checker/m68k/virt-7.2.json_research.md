# Research: sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/m68k/virt-7.2.json

Source group: `group-036816-4afe4dba1a7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/m68k/virt-7.2.json`

**Purpose**
- Static vmstate manifest for QEMU machine `virt-7.2` on `m68k`, used by vmstate checker tests to validate migration-state schema (device names, versions, fields, and subsections).
- Encodes expected serialization layout, not runtime behavior.

**Important symbols / configuration**
- Top-level machine marker: `vmschkmachine.Name = "virt-7.2"`.
- Per-device schema keys (`Name`, `version_id`, `minimum_version_id`, `Description`).
- `Description.Fields` entries define field name, introduction/removal version, existence flag, and serialized size.
- `Description.Subsections` represent optional/feature-gated state blocks (`cpu/fpu`, `cpu/68040_mmu`, `fw_cfg/dma`, etc.).
- Many CPU variants share near-identical schema: `m68000/010/020/030/040/060`, `any-m68k-cpu`, `m68k-cpu`.
- Versioned change examples explicitly captured:
  - `fw_cfg*`: `cur_offset` exists at older version and is marked non-existent at `version_id: 2`.
  - `goldfish_rtc`: `tick_offset` appears at `version_id: 3`.
- Composite/embedded structures are represented recursively (`freg`/`freg_tmp`, `Fifo8`), with some marker fields of size `0` (e.g., `virtio` in `virtio-serial-device`).

**Dependencies**
- Depends on QEMU VMState naming/version conventions and device model identifiers matching this machine definition.
- Depends on migration code keeping field versions/subsections consistent with this snapshot.
- Consumed by test tooling under `vmstate-static-checker` rather than production execution.

**Integration role**
- Acts as a golden reference for migration compatibility checks for `m68k virt-7.2`.
- Bridges machine composition (CPU + platform devices like `fw_cfg`, `goldfish_*`, IRQ controller, virtio serial) with expected migration ABI.

**Risks**
- High drift risk: repeated CPU schemas across many variants can become inconsistent during updates.
- Misinterpreting `field_exists` semantics could hide regressions in added/removed fields.
- Size/version mismatches in nested structs can break migration compatibility silently until checker data is updated.
- Device rename/key changes would invalidate mapping even if underlying state is unchanged.

**Study notes**
- Compare this file against adjacent machine-version manifests (e.g., `virt-7.1`, `virt-8.x`) to isolate migration ABI deltas.
- Prioritize review of version-transition fields (`fw_cfg.cur_offset`, `goldfish_rtc.tick_offset`) and subsection gating.
- Treat duplicated CPU blocks as candidates for generation/templating in test-data maintenance workflows.

