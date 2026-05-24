# Research: sources/virtualization-containers/qemu/tests/functional/aarch64/test_device_passthrough.py

Source group: `group-036826-48347de25dd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/meson.build`
- Purpose: Declares aarch64 functional test grouping and per-test timeout overrides for Meson.
- Important symbols/config: `test_aarch64_timeouts` (long runners like `rme_*`, `sbsaref*`, `smmu`), `tests_aarch64_system_quick` (`migration`, `vmstate`), `tests_aarch64_system_thorough` (full matrix).
- Dependencies: Meson test harness naming must match Python test module discovery.
- Integration role: Controls CI profile breadth and runtime budget.
- Risks: Name drift between list entries and actual tests silently drops coverage or causes failures.
- Study notes: Useful map of expected expensive tests and platform coverage intent.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_aspeed_ast2700a1.py`
- Purpose: End-to-end boot and peripheral validation for `ast2700a1-evb` OpenBMC images, including vbootrom path.
- Important symbols/config: `AST2x00MachineSDK`; assets `ASSET_SDK_V1101_AST2700A1*`; boot helpers (`enable_ast2700_pcie2`, `verify_vbootrom_firmware_flow`); QOM temp sensor writes.
- Dependencies: `QemuSystemTest`, console command helpers, Aspeed OpenBMC release tarballs, `e1000e` on `pcie.2`.
- Integration role: Validates AST2700 A1 board model, firmware chain, I2C temp device plumbing, PCIe networking.
- Risks: Fragile string-matching on boot logs/U-Boot prompt; hardcoded credentials; external asset availability.
- Study notes: Good reference for staged firmware loading via `loader` devices and in-guest functional checks.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_aspeed_ast2700a2.py`
- Purpose: Same validation pattern as A1 but for `ast2700a2-evb` images and variants.
- Important symbols/config: assets `ASSET_SDK_V1101_AST2700A2*`; identical helper flow (U-Boot interruption, PCIe enable, i2c temp checks).
- Dependencies: Same `qemu_test` APIs and OpenBMC artifacts (different image names/checksums).
- Integration role: Regression coverage for A2 machine-specific boot behavior and peripherals.
- Risks: Near-duplicate with A1 can diverge unintentionally; strict log expectations can break on benign firmware text changes.
- Study notes: Candidate for shared base class consolidation across A1/A2.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_aspeed_ast2700fc.py`
- Purpose: Tests AST2700FC boot plus coprocessor (SSP/TSP Zephyr) bring-up.
- Important symbols/config: `load_ast2700fc_coprocessor`, console switching (`console_index=1/2`), Zephyr `version`/memory-read checks.
- Dependencies: `QemuSystemTest`, AST2700 default image asset, multiple virtual consoles.
- Integration role: Extends Aspeed coverage beyond host Linux boot into auxiliary core firmware execution.
- Risks: Relaunching VM with different console assumptions is timing-sensitive; exact Zephyr version string is brittle.
- Study notes: Demonstrates multi-core firmware injection with per-CPU `loader,file=...,cpu-num=`.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_device_passthrough.py`
- Purpose: Validates nested passthrough data integrity for both VFIO group and `iommufd` attachment paths.
- Important symbols/config: embedded `GUEST_SCRIPT` and `NESTED_GUEST_SCRIPT`; random host-created disk images; nested `qemu-system-aarch64` invocation with `-object iommufd`.
- Dependencies: `QemuSystemTest`, prebuilt stack tarball, guest userspace tools (`lsblk`, `diff`, VFIO bind paths), TCG with virtualization features in guest stack.
- Integration role: Functional correctness test for ARM passthrough plumbing and `iommufd` path parity.
- Risks: Highly environment-sensitive nested scenario; script assumptions about NVMe naming and sysfs layout.
- Study notes: Clear pattern for self-contained nested test orchestration using `virtfs` shared host directory.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_hotplug_pci.py`
- Purpose: Tests PCI hotplug/hot-unplug of `virtio-net-pci` on aarch64 `virt`.
- Important symbols/config: Debian installer kernel/initrd assets; explicit `pcie-root-port` (`id=pcie.1`); QMP `device_add`/`device_del`.
- Dependencies: `LinuxKernelTest`, `edk2-aarch64-code.fd`, shell in initrd, TCG.
- Integration role: Covers dynamic PCI lifecycle and guest device enumeration updates.
- Risks: Counting interfaces (`wc -l`) can fail if base initrd network naming changes.
- Study notes: Compact example of QMP hotplug validation from guest-visible state.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_imx8mm_evk.py`
- Purpose: Boots `imx8mm-evk` by extracting kernel/initrd/dtb blobs from a Debian cloud image at fixed offsets.
- Important symbols/config: offset/size constants (`KERNEL_OFFSET`, `DTB_OFFSET`, etc.), custom `extract()`, SD drive on `bus=2`.
- Dependencies: `LinuxKernelTest`, Debian tar.xz artifact layout stability.
- Integration role: Platform smoke test for NXP i.MX8MM board model and boot path.
- Risks: Hardcoded byte offsets are fragile to upstream image repacks.
- Study notes: Pattern emphasizes deterministic artifact slicing rather than package-native kernel assets.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_imx8mp_evk.py`
- Purpose: Same strategy as imx8mm for `imx8mp-evk`.
- Important symbols/config: distinct DTB offset/size (`DTB_OFFSET=0x64F51000`, `DTB_SIZE=45*1024`).
- Dependencies: Same Debian image and `LinuxKernelTest` mechanisms.
- Integration role: Separate board-model regression target for i.MX8MP.
- Risks: Same offset fragility and dependency on image internal layout.
- Study notes: Parallel structure with imx8mm suggests shared helper potential.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_kvm.py`
- Purpose: Runs a small kvm-unit-tests subset on aarch64 with `kvm-arm.mode` = `nvhe` and `vhe`.
- Important symbols/config: `_launch_guest`, `_smoketest_kvm`, custom prompt (`PS1`) for robust command completion checks.
- Dependencies: `LinuxKernelTest`, `VMLaunchFailure`, prebuilt Buildroot image with `/usr/share/kvm-unit-tests`.
- Integration role: Verifies KVM guest behavior and nested virtualization mode handling in functional suite.
- Risks: Accelerator capability variability; skip path depends on exact launch failure text.
- Study notes: Good example of graceful capability-based skip vs hard fail.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_migration.py`
- Purpose: Architecture-specific wrapper around generic migration tests.
- Important symbols/config: `Aarch64MigrationTest` calls `migration_with_tcp_localhost/unix/exec` on machine `quanta-gsj`.
- Dependencies: external `migration.MigrationTest`.
- Integration role: Ensures migration transport coverage executes on an aarch64 machine target.
- Risks: Coverage depth depends entirely on shared base class; minimal local assertions.
- Study notes: Thin adapter file, useful as entry point to inspect core migration logic elsewhere.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_multiprocess.py`
- Purpose: Runs generic multiprocess QEMU test flow with aarch64 kernel/initrd assets.
- Important symbols/config: `Aarch64Multiprocess.test_multiprocess`, `do_test(..., 'virt,gic-version=3')`.
- Dependencies: `multiprocess.Multiprocess` base and Fedora 31 boot artifacts.
- Integration role: Architecture-specific invocation of shared multiprocess validation.
- Risks: Old archived assets can disappear or become slow mirrors.
- Study notes: Another thin binding; shared behavior should be studied in `multiprocess.py`.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_raspi3.py`
- Purpose: Boots Raspberry Pi 3 UEFI firmware on `raspi3b` and checks firmware banner.
- Important symbols/config: asset ZIP extraction of `RPI_EFI.fd`; `loader,file=...,force-raw=true`; console index 1.
- Dependencies: `LinuxKernelTest`, external RPi3 UEFI release artifact.
- Integration role: Firmware-level sanity check for raspi3 machine emulation.
- Risks: Strict version string (`v1.15`) ties test to specific firmware output.
- Study notes: Minimal boot test, no OS payload required.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_raspi4.py`
- Purpose: Two raspi4 tests: kernel boot with rootwait path and initrd boot with in-guest checks.
- Important symbols/config: Debian firmware `.deb` members (`kernel8.img`, DTB), initrd asset, command-line variants, `-no-reboot`.
- Dependencies: `LinuxKernelTest`, console command helper.
- Integration role: Validates raspi4 basic boot and guest interaction (cpuinfo/iomem/halt).
- Risks: Commented TODO indicates shutdown behavior instability; outputs depend on kernel/device-tree details.
- Study notes: Demonstrates mixed passive-console and active-shell validation styles.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_replay.py`
- Purpose: Record/replay boot test using block and net replay filters on `virt`.
- Important symbols/config: `run_rr(...)`, `blkreplay` drive wrapper, `filter-replay` on netdev, qcow2 overlay creation.
- Dependencies: `ReplayKernelBase`, `qemu-img`, Buildroot kernel/rootfs assets.
- Integration role: Verifies determinism/replay pipeline for aarch64 guest boot path.
- Risks: Tooling availability (`qemu-img`), replay sensitivity to host/feature differences.
- Study notes: Clean template for replay-specific device graph setup.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_reverse_debug.py`
- Purpose: Runs reverse debugging functional path on aarch64.
- Important symbols/config: `ReverseDebuggingAArch64.test_aarch64_virt` with `gdb_arch='aarch64'`.
- Dependencies: shared `reverse_debugging.ReverseDebugging` framework, Fedora kernel asset.
- Integration role: Architecture adapter to ensure reverse execution/debug pipeline works on ARM64.
- Risks: Most logic external; local test only checks integration entry.
- Study notes: Follow base class for checkpoints/reverse-step assertions.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_rme_sbsaref.py`
- Purpose: Boots FEAT_RME environment on `sbsa-ref` and launches nested realm guest.
- Important symbols/config: `-cpu max,x-rme=on`, dual pflash (`SBSA_FLASH*.fd`), generated `startup.nsh` to run `lkvm --realm`.
- Dependencies: `QemuSystemTest`, prebuilt RME SBSA stack tarball, `virtfs` host sharing.
- Integration role: End-to-end realm enablement test for sbsa-ref firmware+host+nested guest chain.
- Risks: Multi-artifact orchestration and UEFI shell automation can be timing-sensitive.
- Study notes: Shows EFI-side boot scripting rather than kernel `-append`.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_rme_virt.py`
- Purpose: FEAT_RME nested realm test on `virt` machine.
- Important symbols/config: secure virt machine (`secure=on, virtualization=on, gic-version=3`), `-bios flash.bin`, `nokaslr` workaround for known issue.
- Dependencies: prebuilt RME virt stack, `virtfs`, TCG, console helpers.
- Integration role: Core realm feature regression on generic virt platform.
- Risks: Depends on external stack and known sporadic bug workaround; nested launch failure surfaces as boot timeout/panic.
- Study notes: Simpler than sbsa-ref variant since it uses kernel append directly.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_sbsaref.py`
- Purpose: Boots TF-A + EDK2 firmware chain on `sbsa-ref` and verifies key stage messages.
- Important symbols/config: shared `fetch_firmware()` expands pflash volumes to 256MiB; checks BL1/BL2/BL31/UEFI sequence.
- Dependencies: two compressed firmware assets from Linaro share, `interrupt_interactive_console_until_pattern`.
- Integration role: Foundational firmware-chain smoke test reused by other sbsa-ref OS tests.
- Risks: Tight coupling to exact firmware log strings/versions; heavy pflash size assumptions.
- Study notes: Central helper imported by Alpine/FreeBSD tests.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_sbsaref_alpine.py`
- Purpose: Boots Alpine ISO on sbsa-ref through firmware path, with CPU variant coverage.
- Important symbols/config: `boot_alpine_linux(cpu=None)`, tests for default, `max,pauth-impdef=on`, and slow `max`.
- Dependencies: `fetch_firmware` from `test_sbsaref`, Alpine ISO asset, `skipSlowTest`.
- Integration role: Full-stack OS boot validation on sbsa-ref beyond firmware-only checks.
- Risks: ISO/network fetch cost; pauth emulation timeouts explicitly acknowledged.
- Study notes: Good template for CPU-feature matrix with selective slow marking.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_sbsaref_freebsd.py`
- Purpose: Boots FreeBSD 14.1 bootonly image on sbsa-ref with CPU/pauth variants.
- Important symbols/config: `boot_freebsd14`, compressed ISO uncompress path, multiple test variants plus slow-marked max modes.
- Dependencies: `fetch_firmware`, FreeBSD archive asset, `skipSlowTest`.
- Integration role: Cross-OS validation of sbsa-ref firmware/boot compatibility.
- Risks: Archived OS image availability; output string changes (`Welcome to FreeBSD!`) could break.
- Study notes: Mirrors Alpine structure for easier comparative maintenance.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_smmu.py`
- Purpose: Comprehensive SMMUv3 functional matrix (kernel versions with/without range invalidation, plus passthrough/nostrict modes).
- Important symbols/config: `common_vm_setup`, `run_and_check`, `IOMMU_ADDON`, accelerator auto-selection (`hvf`/`kvm`), file/hash integrity checks, HTTP download verification.
- Dependencies: `LinuxKernelTest`, multiple Fedora assets, EDK2 firmware from build tree, guest networking.
- Integration role: Deep validation of IOMMU behavior across storage, net, iommu groups, and kernel cmdline variants.
- Risks: High flakiness potential due to long interactive flow and distro behavior differences; relies on host accel availability (skips otherwise).
- Study notes: Most thorough device-path test in this group; valuable for diagnosing SMMU regressions.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_tcg_plugins.py`
- Purpose: Verifies TCG plugin execution and instruction counting during aarch64 kernel boot.
- Important symbols/config: `PluginKernelBase.run_vm`, plugin log parsing via `mmap`+regex (`insns: <count>`), icount variant test.
- Dependencies: plugin-enabled QEMU build, `libinsn` plugin, Buildroot kernel asset.
- Integration role: Confirms plugin interface operational and usable with deterministic boot workloads.
- Risks: Regex assumes log format; skip decision depends on specific launch error text.
- Study notes: Good reusable pattern for plugin tests with post-run logfile assertions.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_tuxrun.py`
- Purpose: Boots known-good tuxrun baseline images for arm64 and arm64be.
- Important symbols/config: `common_tuxrun(...)`, `wait_for_shutdown=False`, per-endianness assets.
- Dependencies: `TuxRunBaselineTest`, TCG, tuxboot-hosted artifacts.
- Integration role: Baseline regression guard aligned with LKFT/tuxrun ecosystem.
- Risks: External artifact lifecycle and network availability.
- Study notes: Lightweight confidence tests, useful for quick broad sanity.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_virt.py`
- Purpose: Mixed virt-machine functional suite: full Alpine boot and basic kernel/initrd smoke for GIC v2/v3.
- Important symbols/config: custom `wait_for_console_pattern` with panic fail message; `common_aarch64_virt(machine)` creates scratch qcow2 and runs guest commands.
- Dependencies: `QemuSystemTest`, `qemu-img`, EDK2 firmware from build tree, Linaro kernel asset.
- Integration role: Core `virt` platform health checks spanning firmware, block, rng, interrupts, and command execution.
- Risks: Command output assumptions in guest shell; external assets.
- Study notes: Central general-purpose aarch64 virt regression target.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_virt_aarch64_off.py`
- Purpose: Boots AArch32 kernel on aarch64 CPU with `aarch64=off` under TCG.
- Important symbols/config: `-cpu max,aarch64=off`, kernel cmdline echo validation.
- Dependencies: `LinuxKernelTest`, archived Fedora armhfp kernel.
- Integration role: Guards mixed-width execution path on aarch64 virt model.
- Risks: Narrow assertion (command-line print) may miss deeper functional issues.
- Study notes: Explicitly avoids KVM due to host capability dependence.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_virt_gpu.py`
- Purpose: Tests virtio GPU modes (virgl, blob resources, venus/vulkan) with headless Weston workloads.
- Important symbols/config: `_launch_virt_gpu`, dual display backends (`egl-headless`, `dbus,gl=on`), `_run_virt_weston_test`, host `vulkaninfo` gate and NVIDIA skip.
- Dependencies: `LinuxKernelTest`, zstd/vulkaninfo host tools, virgl/venus-capable host stack, rootfs+kernel assets.
- Integration role: High-value graphics acceleration coverage on aarch64 virt.
- Risks: Strong host-environment sensitivity and many skip/failure branches.
- Study notes: Good catalog of practical skip heuristics for heterogeneous GPU hosts.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_virt_vbsa.py`
- Purpose: Runs Arm VBSA conformance in both UEFI app mode and Linux ACS mode.
- Important symbols/config: `append_firmware_blobs`, EFI FAT image creation with `mtools`, ACS disk prep and grub default patch, log parsing for summary/fail count.
- Dependencies: `QemuSystemTest`, `qemu-img`, `mformat/mcopy/mmd`, `sfdisk/jq/sed`, large ACS assets.
- Integration role: Conformance-oriented test coverage beyond simple boot smoke.
- Risks: Heavy external tooling and image-manipulation complexity; typo string `"Enviroment"` preserved from source may indicate brittle menu matching context.
- Study notes: Most elaborate artifact-prep pipeline; strong reference for compliance test automation.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_xen.py`
- Purpose: Boots multiple Xen versions with dom0 kernel and checks for expected dom0 rootfs failure point.
- Important symbols/config: `launch_xen`, `guest-loader` device to provide dom0 kernel, tests for Xen 4.11/4.14/4.15 assets.
- Dependencies: `LinuxKernelTest`, TCG with `virtualization=on`, Xen binaries extracted from deb archives.
- Integration role: Hypervisor-on-hypervisor boot-path sanity for aarch64 virtualization stack.
- Risks: Assertion is “vaguely sane” style; checks panic absence and expected VFS error rather than full dom0 boot.
- Study notes: Useful compatibility sweep across Xen versions.

### `sources/virtualization-containers/qemu/tests/functional/aarch64/test_xlnx_versal.py`
- Purpose: Boots Ubuntu installer kernel/initrd on AMD Versal virt machine variants and checks early kernel security message.
- Important symbols/config: `common_aarch64_amd_versal_virt(machine)`, test targets `amd-versal-virt` and `amd-versal2-virt`, fixed success pattern `Checked W+X mappings: passed`.
- Dependencies: `LinuxKernelTest`, Ubuntu ports netboot assets, TCG.
- Integration role: Board-model smoke coverage for Versal virtual platforms.
- Risks: Old installer asset paths may be unstable; minimal assertion depth.
- Study notes: Straightforward bring-up test for new machine types.

