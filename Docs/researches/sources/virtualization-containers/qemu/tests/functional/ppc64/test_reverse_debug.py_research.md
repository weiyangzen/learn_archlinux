# Research: sources/virtualization-containers/qemu/tests/functional/ppc64/test_reverse_debug.py

Source group: `group-036844-7ee9d828b392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/meson.build`
- **Purpose**: Declares PPC64 functional test grouping and per-suite timeout overrides for Meson-driven test selection.
- **Important symbols/config**:
  - `test_ppc64_timeouts`: custom timeout map (`hv` highest at `1000`, others 120–480, `replay` 210).
  - `tests_ppc64_system_quick`: `migration`, `vmstate`.
  - `tests_ppc64_system_thorough`: broader platform/feature matrix (`e500`, `fadump`, `hv`, `mac99`, `powernv`, `pseries`, `replay`, `reverse_debug`, `tuxrun`).
- **Dependencies**: Meson build/test harness; names must match discovered test modules.
- **Integration role**: Controls CI runtime budgeting and which tests run in quick vs thorough lanes.
- **Risks**: Timeout drift as tests/assets change; mis-grouping can hide regressions or slow quick CI.
- **Study notes**: Cross-check these names/timeouts against current CI flake history and wall-time data.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_e500.py`
- **Purpose**: Boots Buildroot on `ppce500` with `e5500` CPU and validates end-to-end console/login/poweroff path.
- **Important symbols/config**:
  - Assets: remote `uImage` + `rootfs.ext2` with pinned SHA256.
  - VM args: `-kernel`, `-append root=/dev/vda`, virtio raw drive, `-snapshot`, `-no-shutdown`.
  - Assertions: boot banner, init, DHCP lease, login prompt, shell prompt, clean powerdown.
- **Dependencies**: `LinuxKernelTest`, `Asset`, console command helpers, network user backend.
- **Integration role**: Basic functional coverage for BookE/e500 boot path plus virtio-rootfs + usernet behavior.
- **Risks**: External asset URL availability; console string exact-match fragility.
- **Study notes**: Verify why `-no-shutdown` is needed when test already expects `Power down`.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_fadump.py`
- **Purpose**: Validates firmware-assisted dump (fadump) behavior across `pseries`, `pseries+kvm`, and `powernv10`.
- **Important symbols/config**:
  - `do_test_fadump(is_kvm, is_powernv)` orchestrates all scenarios.
  - Uses Fedora kernel/initrd assets (pinned hashes), `-m 6G`, boot args include `fadump=on crashkernel=2G rdinit=/bin/sh`.
  - Key checks: fadump reservation/support logs, RTAS registration (non-powernv), induced crash (`echo c > /proc/sysrq-trigger`), second-kernel active dump logs, `/proc/vmcore` presence.
- **Dependencies**: `LinuxKernelTest`, console regex/pattern helpers, accelerators (`kvm` or `tcg`).
- **Integration role**: Deep crash/reboot path validation for Power firmware/device-tree handoff semantics.
- **Risks**: Very timing-sensitive log checks; accelerator-dependent behavior; large-memory requirement increases CI variance.
- **Study notes**: Class fields like `msg_registered_success/failed` are currently unused; worth cleanup or future assertion wiring.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_hv.py`
- **Purpose**: Exercises nested virtualization/hypervisor features by booting Alpine guest, then launching nested `qemu-system-ppc64` with KVM in-guest.
- **Important symbols/config**:
  - Decorators: `@skipIfMissingCommands("xorriso")`, `@skipBigDataTest()`.
  - ISO asset (Alpine 3.21) extracted with `xorriso` into kernel/initramfs.
  - Host test flow: start Alpine, configure repos, install qemu package, load `kvm-hv`, run nested guest (`do_test_kvm`), shutdown.
  - Machine variants:
    - `pseries` TCG and KVM with `cap-nested-hv=on`.
    - `powernv` with explicit PCIe/NIC topology and dual nested runs (`disable_radix` variant too).
- **Dependencies**: Host tools (`xorriso`), network access in guest (`apk`), in-guest package repos, kernel module support.
- **Integration role**: High-value coverage for Power HV + nested KVM enablement and machine capability flags.
- **Risks**: Heavy external dependency surface (ISO, package mirrors, time sync for certs); host-device coupling in nested command (`/dev/nvme0n1`) is brittle.
- **Study notes**: Imported `panic_message/good_message` class fields are not used in assertions; inspect if legacy leftovers.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_mac99.py`
- **Purpose**: Boots `mac99` with PPC970-compatible kernel/rootfs and validates console/network/login/shutdown.
- **Important symbols/config**:
  - Buildroot kernel/rootfs assets (pinned).
  - VM args: `-kernel`, `root=/dev/sda`, raw drive, `-snapshot`, mandatory `-nographic` for serial.
  - Checks include OpenBIOS banner and link-up message.
- **Dependencies**: `LinuxKernelTest`, console command helper, remote assets.
- **Integration role**: Functional legacy-Mac PPC platform sanity coverage.
- **Risks**: Console message specificity (NIC link line) can vary by driver timing.
- **Study notes**: Validate whether `root=/dev/sda` remains stable if storage model changes.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_migration.py`
- **Purpose**: Minimal PPC migration transport coverage on `mac99`.
- **Important symbols/config**:
  - Inherits `MigrationTest`; runs three transport methods:
    - `migration_with_tcp_localhost`
    - `migration_with_unix`
    - `migration_with_exec`
- **Dependencies**: `migration` framework; `Ports` imported but not directly used.
- **Integration role**: Ensures PPC machine path works with generic migration transport helpers.
- **Risks**: Thin wrapper means failures may be opaque without transport-specific local assertions.
- **Study notes**: Unused `Ports` import suggests cleanup opportunity.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_powernv.py`
- **Purpose**: Verifies Linux boot behavior across PowerNV machine generations and CPU topology/memory-mode variants.
- **Important symbols/config**:
  - Kernel/rootfs assets from `qemu-ppc-boot` (2025.02) with hashes.
  - `do_test_linux_boot()` used for panic-vs-good boot-line checks.
  - Coverage:
    - baseline boot
    - SMP/SMT
    - HPT path (`disable_radix` + `hash-mmu` expectation)
    - larger topology (`16` CPUs, 2 nodes)
    - generation-specific machines: `powernv8/9/10/11` with PCIe/NVMe/NIC/XHCI devices.
- **Dependencies**: `LinuxKernelTest`, TCG accelerator, console wait helpers.
- **Integration role**: Core platform validation for PowerNV emulation and topology handling.
- **Risks**: Console truncation noted by comments can make device-detection assertions unreliable.
- **Study notes**: `ASSET_INITRD` is used as block image (raw drive), not `-initrd`; behavior depends on test image layout.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_pseries.py`
- **Purpose**: PSeries boot matrix plus one explicit live migration continuation test.
- **Important symbols/config**:
  - Fedora 29 kernel asset (pinned hash).
  - Boot variants: default, VOF (`x-vof=on`), SMP, HPT (`disable_radix`), SMT, big NUMA setup.
  - Migration test launches separate `dest_vm` (`-incoming defer`) and `source_vm`, confirms pre-migration boot progress then post-migration continuation.
- **Dependencies**: `MigrationTest`, `wait_for_console_pattern`, VM factory (`get_vm`).
- **Integration role**: Combines platform boot correctness and migration continuity in one module.
- **Risks**: Old kernel asset may age poorly vs newer QEMU behavior; multi-VM migration tests are timing-sensitive.
- **Study notes**: Good reference for direct two-VM migration orchestration pattern in this test suite.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_replay.py`
- **Purpose**: Record/replay kernel-boot validation on PPC64 machine variants.
- **Important symbols/config**:
  - Inherits `ReplayKernelBase`; uses `run_rr(...)`.
  - `e500` path uses compressed archive asset extraction (`day19/uImage`) and is marked flaky.
  - `pseries` and `powernv` use Fedora kernel with machine-specific console args.
- **Dependencies**: Replay framework, remote assets, flaky-test suppression infra.
- **Integration role**: Coverage for determinism/replay subsystem on PPC targets.
- **Risks**: Known flaky e500 case (`issue 2523`); replay tests tend to be sensitive to nondeterministic device timing.
- **Study notes**: Compare replay command-line defaults from base class when investigating instability.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_reverse_debug.py`
- **Purpose**: PPC64 reverse-debugging smoke tests for `pseries` and `powernv`.
- **Important symbols/config**:
  - Inherits `ReverseDebugging`.
  - Uses `reverse_debugging(gdb_arch='powerpc:common64')`.
  - Both tests marked flaky (`issue 1992`).
  - Comment documents SLOF branch behavior difference on `pseries`.
- **Dependencies**: Reverse debugging framework + gdb architecture mapping.
- **Integration role**: Ensures reverse-exec debug pipeline at least remains wired on PPC64 targets.
- **Risks**: Flakiness currently suppresses strong signal; regressions may be masked.
- **Study notes**: The SLOF control-flow caveat is key context when triaging breakpoint-path differences.

## `sources/virtualization-containers/qemu/tests/functional/ppc64/test_tuxrun.py`
- **Purpose**: Reproduces tuxrun-style PPC64/PPC64LE boot environment with rich virtual hardware and baseline boot validation.
- **Important symbols/config**:
  - Inherits `TuxRunBaselineTest`.
  - `ppc64_common_tuxrun(...)` sets `pseries`, `POWER10`, `hvc0`, `spapr-vscsi`, extensive `-device` JSON topology, memory hotplug-like config, and user networking.
  - Creates temporary qcow2 via `qemu-img create`, attaches virtio-blk, then invokes `common_tuxrun(...)` with `drive="scsi-hd"`.
  - Separate kernel/rootfs assets for `ppc64` and `ppc64le` (tuxboot storage, pinned hashes).
- **Dependencies**: `qemu-img` availability, tuxrun base harness, networked asset fetch/decompression (`.zst` rootfs).
- **Integration role**: Broad integration test approximating real LKFT/tuxrun workflows and device mix.
- **Risks**: High complexity and many device flags increase maintenance burden; external storage URLs and compression tooling can fail.
- **Study notes**: Good canonical example of constructing near-production machine/device topology in functional tests.

