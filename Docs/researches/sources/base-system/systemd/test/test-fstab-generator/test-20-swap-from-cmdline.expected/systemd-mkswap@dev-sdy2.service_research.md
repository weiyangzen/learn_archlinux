# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy2.service

Source group: `group-009112-5dc7e1f76018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy1.swap`

- **Purpose**: Expected generated swap unit for `/dev/sdy1` from kernel cmdline parsing in `systemd-fstab-generator` tests.
- **Important symbols/config**:
  - `[Unit] SourcePath=/proc/cmdline` ties provenance to kernel parameters.
  - `After=blockdev@dev-sdy1.target` ensures device readiness ordering.
  - `[Swap] What=/dev/sdy1` defines swap target.
- **Dependencies**:
  - Documentation references `fstab(5)` and `systemd-fstab-generator(8)`.
  - Implicit dependency on block device unit `blockdev@dev-sdy1.target`.
- **Integration role**: Baseline case for plain cmdline-defined swap with no extra options.
- **Risks**: Ordering regressions if `After=` naming or device escaping changes.
- **Study notes**: Compare with `sdy2/sdy3` to see when `Options=` triggers additional helper services.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap`

- **Purpose**: Expected swap unit including makefs behavior for `/dev/sdy2`.
- **Important symbols/config**:
  - `[Swap] Options=x-systemd.makefs` is the key variant.
  - `After=blockdev@dev-sdy2.target` device ordering.
- **Dependencies**:
  - Same cmdline/fstab-generator docs and cmdline source.
  - Option implies coupling to generated `systemd-mkswap@dev-sdy2.service`.
- **Integration role**: Verifies generator emits swap unit options that require pre-activation formatting workflow.
- **Risks**: If option parsing or option propagation changes, mkswap orchestration can silently break.
- **Study notes**: Read alongside corresponding `systemd-mkswap@dev-sdy2.service` expected file.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap`

- **Purpose**: Expected swap unit for `/dev/sdy3` with makefs + nofail semantics.
- **Important symbols/config**:
  - `[Swap] Options=x-systemd.makefs,nofail`.
  - `nofail` indicates boot should tolerate activation failure.
- **Dependencies**:
  - Same base generator dependencies as other swap units.
  - Expected mkswap companion service for formatting path.
- **Integration role**: Tests multi-option handling and preservation of comma-separated option ordering/content.
- **Risks**: Incorrect merge/normalization of options could drop `nofail` or `x-systemd.makefs`.
- **Study notes**: Useful diff target versus `dev-sdy2.swap` to isolate `nofail` behavior.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy4.swap`

- **Purpose**: Another plain swap unit expectation for `/dev/sdy4` without extra options.
- **Important symbols/config**:
  - Standard `[Unit]` metadata and `SourcePath=/proc/cmdline`.
  - `[Swap] What=/dev/sdy4`.
- **Dependencies**:
  - `After=blockdev@dev-sdy4.target`.
- **Integration role**: Additional baseline coverage across multiple cmdline swap entries/devices.
- **Risks**: Device-specific escaping/naming regressions across multiple entries.
- **Study notes**: Redundant-looking fixtures can catch indexing/order bugs in multi-entry generation.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy5.swap`

- **Purpose**: Expected swap unit for `/dev/sdy5` carrying initrd-related option.
- **Important symbols/config**:
  - `[Swap] Options=x-initrd.mount` marks initrd-stage relevance.
  - Standard cmdline source and device ordering.
- **Dependencies**:
  - `After=blockdev@dev-sdy5.target`.
  - Semantic dependency on initrd-aware handling in generator/manager.
- **Integration role**: Validates option passthrough for initrd-specific swap metadata from cmdline.
- **Risks**: Initrd option misinterpretation can affect early-boot behavior.
- **Study notes**: Distinct from makefs path; no companion mkswap service expected here.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy2.service`

- **Purpose**: Expected generated oneshot unit that prepares swap signature on `/dev/sdy2`.
- **Important symbols/config**:
  - `Description=Make Swap on %f`, template-style semantics.
  - `DefaultDependencies=no` for controlled early/explicit ordering.
  - `BindsTo=%i.device`, `After=%i.device` ties lifecycle to backing block device.
  - `Before=dev-sdy2.swap` guarantees formatting before swap activation.
  - `ExecStart=/usr/lib/systemd/systemd-makefs swap /dev/sdy2`.
  - `TimeoutSec=infinity`, `RemainAfterExit=yes`.
- **Dependencies**:
  - `systemd-makefs` binary and template service behavior (`systemd-mkswap@.service(8)`).
  - Conflicts/ordering with `shutdown.target`.
- **Integration role**: Materializes `x-systemd.makefs` into an actionable pre-swap service unit.
- **Risks**: Ordering mistakes could activate swap before makefs; hardcoded binary path sensitivity.
- **Study notes**: Compare with `dev-sdy3` variant to confirm only target device/swap unit differ.

## `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy3.service`

- **Purpose**: Same generated mkswap service pattern for `/dev/sdy3`.
- **Important symbols/config**:
  - Identical structure to sdy2 service, with:
    - `Before=dev-sdy3.swap`
    - `ExecStart=... /dev/sdy3`
- **Dependencies**:
  - `%i.device` binding/order and `shutdown.target` conflict/order.
  - Requires `systemd-makefs`.
- **Integration role**: Confirms per-device instantiation of mkswap helper when `x-systemd.makefs` appears on cmdline-defined swap.
- **Risks**: Template instantiation or device-unit naming bugs can break per-device generation.
- **Study notes**: Together with `dev-sdy3.swap`, this fixture pair validates option-to-helper-service pipeline end to end.

