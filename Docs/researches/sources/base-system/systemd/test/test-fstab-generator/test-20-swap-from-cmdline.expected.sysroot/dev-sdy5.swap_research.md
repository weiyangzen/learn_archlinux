# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy5.swap

Source group: `group-009114-5df6f05ccf5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy5.swap`

**Purpose**
Expected generated `.swap` unit for a swap device (`/dev/sdy5`) discovered from kernel cmdline by `systemd-fstab-generator`, likely in initrd/sysroot test context.

**Important symbols / configuration**
- `[Unit]`
- `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` links provenance/spec.
- `SourcePath=/proc/cmdline` marks cmdline as source of truth (not `/etc/fstab`).
- `After=blockdev@dev-sdy5.target` enforces ordering after device target is ready.
- `[Swap] What=/dev/sdy5`
- `[Swap] Options=x-initrd.mount` indicates initrd-related mount option propagation into swap unit options.

**Dependencies**
- Runtime dependency on generated `blockdev@dev-sdy5.target`.
- Semantic dependency on generator parsing rules for kernel cmdline swap entries and options.

**Integration role**
Serves as golden test fixture validating generator output formatting/content for cmdline-driven swap with initrd-specific option.

**Risks / edge cases**
- Device naming volatility (`/dev/sd*`) can be brittle outside controlled test envs.
- Mis-propagation of `x-initrd.mount` could alter early boot activation timing/behavior.
- If generator ordering logic changes, this expected `After=` line may fail tests.

**Study notes**
Compare against sibling expected files to isolate which cmdline options map into `[Swap] Options=` versus omitted defaults.

---

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy6.swap`

**Purpose**
Expected generated `.swap` unit for `/dev/sdy6` from kernel cmdline, covering the no-extra-options variant.

**Important symbols / configuration**
- Same `[Unit]` metadata pattern:
  - `SourcePath=/proc/cmdline`
  - `After=blockdev@dev-sdy6.target`
- `[Swap] What=/dev/sdy6`
- No `Options=` line, implying default behavior when no relevant swap options are present.

**Dependencies**
- Depends on `blockdev@dev-sdy6.target` readiness ordering.
- Depends on cmdline parser behavior that emits minimal swap unit fields when options absent.

**Integration role**
Acts as baseline fixture to ensure generator does not add unnecessary swap options and still sets correct device/order metadata.

**Risks / edge cases**
- Regression risk if generator starts emitting implicit/default `Options=` unexpectedly.
- Same device-path brittleness assumptions as other fixture files.

**Study notes**
Useful paired diff with `dev-sdy5.swap`: the key behavioral delta is presence/absence of `Options=x-initrd.mount`, clarifying option serialization rules.

