# Research: sources/virtualization-containers/qemu/tests/functional/mips64/test_tuxrun.py

Source group: `group-036839-487c0c94cf30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/mips64/meson.build`

**Purpose**
- Declares MIPS64 functional test metadata for QEMU’s Meson test harness.

**Important symbols / configuration**
- `test_mips64_timeouts = { 'malta': 240 }`
  - Overrides timeout for `malta` test to 240s (likely slower boot/network/download path).
- `tests_mips64_system_thorough = ['malta', 'tuxrun']`
  - Registers two “thorough” system tests for this target.

**Dependencies**
- Consumed by QEMU Meson test infrastructure; names must match Python test modules/cases discovered under `tests/functional/mips64`.

**Integration role**
- Bridge between Python test implementations and CI scheduling/runtime behavior (selection + timeout policy).

**Risks**
- Timeout only declared for `malta`; `tuxrun` may still be vulnerable to infra slowness if defaults are too strict.
- Name drift between this list and Python tests can silently reduce coverage.

**Study notes**
- Compare with sibling arch `meson.build` files to understand default timeout inheritance and “thorough” suite semantics.


### `sources/virtualization-containers/qemu/tests/functional/mips64/test_malta.py`

**Purpose**
- Functional boot test for big-endian 64-bit MIPS Malta using a Debian Wheezy kernel/disk image pair.

**Important symbols / configuration**
- `MaltaMachineConsole(LinuxKernelTest)`: test class using QEMU functional test base.
- `ASSET_WHEEZY_KERNEL`, `ASSET_WHEEZY_DISK`: pinned URLs + SHA256 checksums for reproducible artifacts.
- `@skipFlakyTest(".../issues/3109")`: test is currently marked flaky and skipped with issue link.
- `test_wheezy()`:
  - Fetches assets.
  - Builds cmdline from `KERNEL_COMMON_COMMAND_LINE + 'console=ttyS0 root=/dev/sda1'`.
  - Calls `mips_check_wheezy(...)` with:
    - `cpuinfo='MIPS 20Kc'`
    - expected initrd path
    - hash (`hsum`) for validation of downloaded file.

**Dependencies**
- Internal framework: `qemu_test.LinuxKernelTest`, `Asset`, `skipFlakyTest`.
- Shared helper: `mips.test_malta.mips_check_wheezy`.
- External network artifacts from `people.debian.org`.

**Integration role**
- Validates legacy Debian guest boot path and Malta emulation correctness (console, storage, CPU identity, initrd retrieval integrity).

**Risks**
- Hard dependency on external host and old Wheezy artifacts; potential availability/bitrot risk.
- Skipped due to flakiness: coverage gap persists until issue 3109 is resolved.
- Legacy guest/userspace may hide regressions relevant to newer kernels.

**Study notes**
- Inspect `mips_check_wheezy` for exact pass/fail conditions (login prompts, checksum flow, command execution).
- Review how `skipFlakyTest` is reported in CI to avoid false confidence in platform stability.


### `sources/virtualization-containers/qemu/tests/functional/mips64/test_tuxrun.py`

**Purpose**
- Boots known-good tuxboot/tuxrun-style MIPS64 images to emulate LKFT-like kernel regression boot baseline.

**Important symbols / configuration**
- `TuxRunMips64Test(TuxRunBaselineTest)`: leverages generic tuxrun baseline workflow.
- `ASSET_MIPS64_KERNEL`, `ASSET_MIPS64_ROOTFS`: pinned buildroot artifacts (`20241119`) with checksums.
- `test_mips64()` configuration:
  - `self.set_machine('malta')`
  - `self.root = "sda"`
  - `self.wait_for_shutdown = False`
  - `common_tuxrun(..., drive="driver=ide-hd,bus=ide.0,unit=0")` (IDE root disk wiring).

**Dependencies**
- Internal framework: `qemu_test.Asset`, `qemu_test.tuxruntest.TuxRunBaselineTest`.
- External artifacts: `storage.tuxboot.com`.

**Integration role**
- Provides modern, standardized boot smoke test complementary to Wheezy test; aligns QEMU validation with tuxrun/LKFT ecosystem behavior.

**Risks**
- External artifact URL/date pin can expire or be pruned; CI fragility if mirror policy changes.
- `wait_for_shutdown=False` means test may assert boot success without full lifecycle/shutdown coverage.
- Machine/drive assumptions (`malta` + IDE bus/unit) are strict; platform config changes can break test unexpectedly.

**Study notes**
- Check `common_tuxrun` to understand default kernel args, success markers, and timeout/retry behavior.
- Compare this test’s coverage against `test_malta.py` to identify overlap vs unique regression signal.

