# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy1.swap

Source group: `group-009119-2fd28f40bcbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy1.swap`
- **Purpose**: Golden/expected unit file for `systemd-fstab-generator` output when swap is declared via kernel cmdline; validates baseline swap unit emission.
- **Important symbols/config**:
  - `[Unit] SourcePath=/proc/cmdline` ties provenance to kernel cmdline parsing.
  - `After=blockdev@dev-sdy1.target` enforces device-availability ordering.
  - `[Swap] What=/dev/sdy1` is the core swap device binding.
- **Dependencies**: Depends on block device target `blockdev@dev-sdy1.target`; documentation references `fstab(5)` and `systemd-fstab-generator(8)`.
- **Integration role**: Located under `swap.target.requires/`, so this unit is expected to be pulled in by `swap.target` during boot transaction construction.
- **Risks**: Uses kernel-style device path (`/dev/sdy1`), which is naming-fragile compared to UUID-based addressing.
- **Study notes**: Serves as the “no extra options” control case for this test set.

### `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy2.swap`
- **Purpose**: Expected output variant proving option propagation for cmdline-defined swap.
- **Important symbols/config**:
  - Same structural fields as `dev-sdy1.swap`.
  - `[Swap] Options=x-systemd.makefs` is the distinguishing assertion.
- **Dependencies**: Same ordering dependency pattern via `After=blockdev@dev-sdy2.target`.
- **Integration role**: Confirms generator emits option-bearing swap units that are still required by `swap.target`.
- **Risks**: Option handling is sensitive; regressions could drop, rewrite, or misroute special `x-systemd.*` options.
- **Study notes**: Compare directly against `dev-sdy1.swap` to isolate option-related generator behavior.

### `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy4.swap`
- **Purpose**: Additional baseline expected swap unit from cmdline, likely covering multi-entry parsing stability.
- **Important symbols/config**:
  - `SourcePath=/proc/cmdline`
  - `After=blockdev@dev-sdy4.target`
  - `What=/dev/sdy4`
- **Dependencies**: Requires corresponding block device target before activation.
- **Integration role**: Demonstrates that multiple cmdline swap declarations should each materialize as separate required `.swap` units.
- **Risks**: Multi-device generation can regress in deduplication/order logic; fixture helps catch missing-unit scenarios.
- **Study notes**: Structurally identical to `dev-sdy1.swap`; useful for checking deterministic per-device expansion.

### `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy5.swap`
- **Purpose**: Expected output for swap entry carrying an initrd-related option from cmdline input.
- **Important symbols/config**:
  - Standard unit metadata and device ordering.
  - `[Swap] Options=x-initrd.mount` is the key behavioral marker.
- **Dependencies**: `After=blockdev@dev-sdy5.target` plus pull-in via `swap.target.requires/`.
- **Integration role**: Verifies generator behavior when cmdline swap includes initrd-scoped/systemd-style options.
- **Risks**: Early-boot option semantics are easy to mishandle; parser/normalizer changes could incorrectly strip or alter this field.
- **Study notes**: Together with `dev-sdy2.swap`, this file documents that option text is expected in generated swap units, not only device bindings.

