# Research: sources/virtualization-containers/qemu/tests/functional/sh4eb/test_r2d.py

Source group: `group-036851-4481bdf4efb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/sh4eb/meson.build`

**Purpose**
- Declares which SH4 big-endian system tests belong to the `thorough` functional test set.

**Important symbols/configuration**
- `tests_sh4eb_system_thorough = [ 'r2d' ]`
- Only `r2d` is currently registered for this architecture/profile.

**Dependencies**
- Meson test-discovery conventions used by QEMU’s test build system.
- Implicitly depends on a matching test implementation (`test_r2d.py`) being present and wired by higher-level Meson logic.

**Integration role**
- Acts as the manifest hook that enables the SH4EB `r2d` functional scenario to run in thorough CI/test pipelines.

**Risks**
- Very narrow coverage: a single scenario can miss regressions in other SH4EB machine paths.
- Naming drift risk: if test script/machine name changes without Meson update, coverage silently drops.

**Study notes**
- Cross-check where `tests_*_thorough` lists are consumed to understand gating/CI inclusion rules.
- Compare with sibling arch Meson files to identify expected breadth and missing cases.

---

### `sources/virtualization-containers/qemu/tests/functional/sh4eb/test_r2d.py`

**Purpose**
- Functional boot test for SH4 big-endian `r2d`: boots a Linux kernel + initramfs and verifies console-level lifecycle to reboot.

**Important symbols/configuration**
- `class R2dEBTest(LinuxKernelTest)`: test fixture based on QEMU functional test harness.
- `ASSET_TGZ = Asset(<url>, <sha256>)`: pinned external rootfs/kernel bundle source with integrity hash.
- `test_sh4eb_r2d()` flow:
  - `self.set_machine('r2d')`
  - `self.archive_extract(self.ASSET_TGZ)`
  - `self.vm.add_args('-append', 'console=ttySC1 noiotrap')`
  - `self.launch_kernel(..., console_index=1, wait_for='Type exit when done')`
  - `exec_command_and_wait_for_pattern(self, 'exit', 'Restarting system')`
- Entrypoint: `LinuxKernelTest.main()` for standalone execution.

**Dependencies**
- Internal harness APIs from `qemu_test`: `LinuxKernelTest`, `Asset`, `exec_command_and_wait_for_pattern`.
- External artifact host: `https://landley.net/bin/mkroot/0.8.11/sh4eb.tgz`.
- QEMU support for machine `r2d` and serial console `ttySC1`.

**Integration role**
- Provides the concrete test named in SH4EB Meson manifest (`r2d`), contributing runtime validation of machine boot + interactive shell + reboot behavior.

**Risks**
- External network dependency can cause flakiness/outages despite hash pinning.
- Asset version fixed at `0.8.11`; may become stale relative to emulator/kernel changes.
- Pattern-based checks (`Type exit when done`, `Restarting system`) are brittle to output text changes.
- Kernel cmdline (`noiotrap`, console index assumptions) is machine/environment specific; regressions may appear as false negatives if defaults shift.

**Study notes**
- Inspect `qemu_test` helpers to confirm retry/timeouts and failure semantics.
- Verify whether assets are cached in CI to reduce network fragility.
- Compare with little-endian SH4 or other arch boot tests to understand expected assertion depth beyond boot/restart smoke checks.

