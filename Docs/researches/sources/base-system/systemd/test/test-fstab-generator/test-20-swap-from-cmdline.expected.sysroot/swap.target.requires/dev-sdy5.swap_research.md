# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy5.swap

Source group: `group-009115-c08e9f57ea8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy5.swap`

### Purpose
Expected generated `systemd` swap unit for `/dev/sdy5` in the `test-fstab-generator` suite, validating swap discovery from kernel cmdline (`/proc/cmdline`) in sysroot/initrd-oriented context.

### Important symbols / configuration
- `[Unit]`
- `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` ties behavior to fstab/generator semantics.
- `SourcePath=/proc/cmdline` indicates origin is kernel command line, not static `/etc/fstab`.
- `After=blockdev@dev-sdy5.target` enforces ordering after block device availability.
- `[Swap]`
- `What=/dev/sdy5` selects swap device.
- `Options=x-initrd.mount` marks initrd-relevant handling (generator-specific swap option propagation).

### Dependencies
- Runtime dependency on block device target `blockdev@dev-sdy5.target`.
- Logical inclusion under `swap.target.requires/` means activation is wired into `swap.target` requirement graph.

### Integration role
Acts as golden expected output for generator tests: confirms cmdline-driven swap units can include initrd option passthrough and correct device-ordering dependency formatting.

### Risks
- Device-name fragility (`/dev/sdy5`) can be brittle outside controlled tests.
- If generator ordering rules change, `After=` formatting may drift and break expectations.
- Misinterpretation of `x-initrd.mount` semantics could cause test false negatives if behavior differs by boot phase.

### Study notes
- Compare with sibling expected files to isolate which cmdline tokens produce `Options=`.
- Verify whether `x-initrd.mount` is preserved only for specific cmdline syntaxes or universally for swap entries tagged for initrd.

---

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy6.swap`

### Purpose
Expected generated swap unit for `/dev/sdy6` from kernel cmdline in the same test scenario, used to validate baseline swap generation without extra swap options.

### Important symbols / configuration
- `[Unit]`
- `SourcePath=/proc/cmdline` confirms cmdline origin.
- `After=blockdev@dev-sdy6.target` ensures device readiness ordering.
- `[Swap]`
- `What=/dev/sdy6`
- No `Options=` entry, implicitly testing default/minimal swap unit emission.

### Dependencies
- Depends on `blockdev@dev-sdy6.target` ordering.
- Required by `swap.target` via its location in `swap.target.requires/`.

### Integration role
Provides contrast case to `dev-sdy5.swap`: same generation pipeline, different emitted fields, helping test parser/generator handling of multiple swap entries with heterogeneous option sets.

### Risks
- Similar test brittleness around hardcoded `/dev/sdy6` naming.
- Absence of `Options=` is meaningful; accidental default option insertion in generator would break this expected artifact.

### Study notes
- Useful paired diff against `dev-sdy5.swap` to understand exactly which cmdline fragments alter `[Swap]` option output.
- Confirms generator emits per-device units independently even when sourced from one `SourcePath`.

