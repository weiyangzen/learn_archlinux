# Research: sources/virtualization-containers/qemu/tests/functional/x86_64/test_pc_cpu_hotplug_props.py

Source group: `group-036854-e0a30b6ec4e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/meson.build`
- **Purpose:** Defines x86_64 functional test inventory and per-test timeout overrides for QEMU’s Meson test wiring.
- **Important symbols/config:** `test_x86_64_timeouts` (custom long-running tests), `tests_x86_64_system_quick`, `tests_x86_64_system_thorough`, and `if not get_option('asan')` gate for `memlock`.
- **Dependencies:** Meson options (`asan`) and test names matching Python test modules.
- **Integration role:** Entry point that decides which tests run in quick vs thorough suites in CI/local workflows.
- **Risks:** Name drift between this list and actual test files silently drops coverage; sanitizer-specific exclusions can hide regressions.
- **Study notes:** Treat this file as the authoritative suite map before tracing individual tests.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_acpi_bits.py`
- **Purpose:** End-to-end ACPI/SMBIOS validation by booting BIOS Bits ISO and parsing batch test summary.
- **Important symbols/config:** `BITS_TIMEOUT`, `QEMUBitsMachine` (injects `isa-debugcon`), `BITS_INTERNAL_VER/BITS_COMMIT_HASH/BITS_TAG`, `ASSET_BITS`, `-icount auto`, `-machine smbios-entry-point-type=32`.
- **Dependencies:** `xorriso`, `mformat`, grub tooling from downloaded artifacts, biosbits config/scripts under test data, debugcon log parsing.
- **Integration role:** Catches firmware table regressions that unit tests may miss; runs as a thorough x86_64 system test.
- **Risks:** External artifact/tag coupling is brittle; regex-based `grub-mkrescue` patching can break with upstream script format changes; Python2-in-guest script flow is legacy-sensitive.
- **Study notes:** Start with `setUp()` pipeline (`archive_extract` → copy scripts/config → build ISO) and `parse_log()` failure criteria.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_bad_vmstate.py`
- **Purpose:** Golden-output regression test for `scripts/vmstate-static-checker.py` using intentionally incompatible JSON dumps.
- **Important symbols/config:** `EXPECTED_OUTPUT` multiline literal; expected exit code `13`.
- **Dependencies:** Python interpreter (`sys.executable`), checker script path, fixture JSON files in `data/vmstate-static-checker`.
- **Integration role:** Guards checker diagnostics stability and compatibility checks across machine type vmstate dumps.
- **Risks:** Exact-string comparison is fragile to wording/order changes; can fail on benign message formatting updates.
- **Study notes:** This is a tool-behavior lock test, not a VM runtime test.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_cpu_model_versions.py`
- **Purpose:** Validates x86 CPU model alias/version contracts and selected CPU property behavior (`arch-capabilities`).
- **Important symbols/config:** `validate_aliases()`, `validate_variant_aliases()`, `query-cpu-definitions`, `query-cpus-fast`, `qom-get`, machine types `pc` and `none`.
- **Dependencies:** QMP CPU model/query commands and stable model naming conventions (Haswell/Broadwell/EPYC/Cascadelake families).
- **Integration role:** Prevents accidental ABI/compatibility drift in model aliasing exposed to users/migration.
- **Risks:** Hard-coded expectations can become stale when model policy evolves; broad assertion matrix increases maintenance burden.
- **Study notes:** Distinguish strict fixed alias checks (`pc`) from regex-based version-flexible checks (`none`).

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_cpu_queries.py`
- **Purpose:** Sanity checks CPU query APIs by expanding every defined CPU model.
- **Important symbols/config:** `query-cpu-definitions`, `query-cpu-model-expansion type='full'`, validation of `unavailable-features`.
- **Dependencies:** QMP support for CPU definition and expansion commands.
- **Integration role:** Cheap API consistency check for CPU model metadata and expansion logic.
- **Risks:** Minimal semantic coverage; mostly catches gross API regressions.
- **Study notes:** Useful baseline before deeper CPU-model tests.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_hotplug_blk.py`
- **Purpose:** Verifies virtio block hotplug/unplug in a Linux guest via sysfs and kernel messages.
- **Important symbols/config:** `blockdev-add` (`null-co`), `device_add`/`device_del`, bridge topology (`pcie-pci-bridge`), `/sys/block/vda` polling.
- **Dependencies:** KVM, Fedora kernel/initrd assets, guest emergency shell.
- **Integration role:** Exercises QMP block/device lifecycle plus guest-visible enumeration.
- **Risks:** Console pattern timing and sysfs polling can be flaky under load.
- **Study notes:** `assert_no_vda()` before plug is key to proving transition, not just existence.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_hotplug_cpu.py`
- **Purpose:** Tests CPU hotplug/hot-unplug from QMP with guest-side CPU directory checks.
- **Important symbols/config:** `-smp ... maxcpus=2`, `device_add` `Haswell-x86_64-cpu`, `device_del`, `/sys/devices/system/cpu/cpu1`.
- **Dependencies:** KVM, Linux guest with CPU hotplug support.
- **Integration role:** Validates x86 CPU topology/device-add path and guest kernel reaction.
- **Risks:** Depends on guest kernel message text (`CPU1 has been hot-added`) and sysfs timing.
- **Study notes:** Uses negative precondition (`cpu1` absent) then positive/negative transitions.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_intel_iommu.py`
- **Purpose:** Functional Intel IOMMU validation across multiple boot parameter modes (`strict`, `pt`, caching mode).
- **Important symbols/config:** `IOMMU_ADDON` on virtio devices, `-device intel-iommu,intremap=on`, `kernel_irqchip=split`, cmdline checks for `intel_iommu=on`.
- **Dependencies:** KVM, user-mode networking, Fedora kernel/initrd/cloud image assets, guest tools (`dhclient`, `sha256sum`).
- **Integration role:** Covers IOMMU enablement plus practical disk/network integrity with DMA remapping.
- **Risks:** Network/download steps and chroot/mount choreography increase flake surface.
- **Study notes:** `run_and_check()` is the shared verification core; per-test methods only vary IOMMU knobs.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_kvm_xen.py`
- **Purpose:** Runs Xen-paravirt guest scenarios on KVM Xen emulation and validates interrupt modes/options.
- **Important symbols/config:** `-accel kvm,xen-version=...`, `xen-disk`, kernel params variants (`pci=nomsi`, `noapic`, `xen_no_vector_callback`, `+xen-vapic`).
- **Dependencies:** KVM with Xen support, QEMU `CONFIG_XEN_EMU`, external kernel/rootfs assets.
- **Integration role:** Ensures KVM Xen guest path stays usable across IRQ delivery configurations.
- **Risks:** Environment-dependent skips are common; string-match on launch errors is brittle.
- **Study notes:** `run_and_check()` centralizes boot assertions; tests differ by interrupt expectations in `/proc/interrupts`.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_linux_initrd.py`
- **Purpose:** Regression tests for initrd size handling against kernel capability differences.
- **Important symbols/config:** Two Fedora kernels (`F18` old, `F28` newer), sparse temp initrd around 2 GiB boundary, expected error regex.
- **Dependencies:** External kernel assets, host tempfile behavior.
- **Integration role:** Validates QEMU bootloader/initrd loading constraints and error reporting.
- **Risks:** 2+ GiB sparse file behavior can vary by filesystem; second test marked flaky and skipped.
- **Study notes:** First test is negative-path deterministic; second is behavioral smoke and currently non-blocking.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_mem_addr_space.py`
- **Purpose:** Stress-tests memory layout/address-space limit logic across CPU phys-bits, machine versions, vendor behavior, and CXL windows.
- **Important symbols/config:** `ensure_64bit_binary()`, many `-m ...,slots=1,maxmem=...` thresholds, CPU feature toggles (`pse36`, `pae`, `phys-bits`), machine variants (`q35`, `pc-q35-7.0/7.1`), CXL args.
- **Dependencies:** QEMU startup validation logs (`phys-bits too low`) and memory device support (`pc-dimm`, backend RAM, CXL bus).
- **Integration role:** Guards complex memory map arithmetic and boundary regressions causing crashes or wrong accept/reject decisions.
- **Risks:** Highly assumption-driven thresholds; upstream layout policy changes may require wide test updates.
- **Study notes:** Pairwise fail/pass tests encode expected boundary edges; read docstrings for derivation rationale.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_memlock.py`
- **Purpose:** Validates `-overcommit mem-lock=` behaviors using `/proc/<pid>/status` (`VmLck`, `VmRSS`, `VmSize`).
- **Important symbols/config:** `STATUS_VALUE_PATTERN`, Linux-only decorators, locked-memory prerequisite, modes `off/on/on-fault`.
- **Dependencies:** Linux `/proc`, working `mlock` semantics, test framework skip helper for locked memory limits.
- **Integration role:** Confirms runtime memory locking policy maps to observable process accounting.
- **Risks:** Host memory pressure and allocator behavior can skew RSS ratio heuristics; ASAN incompatibility handled in Meson.
- **Study notes:** Assertions are ratio/range-based rather than exact values by design.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_migration.py`
- **Purpose:** x86_64 wrapper that runs generic migration tests on `microvm` over TCP/UNIX/exec channels.
- **Important symbols/config:** Inherits `MigrationTest`; three transport-specific method calls.
- **Dependencies:** Shared `migration.py` framework for actual orchestration and assertions.
- **Integration role:** Ensures architecture-specific machine selection still passes common migration paths.
- **Risks:** Coverage depends almost entirely on base class depth; this file is thin glue.
- **Study notes:** Start analysis in `migration.py` for substantive behavior.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_multiprocess.py`
- **Purpose:** x86-targeted invocation of generic multiprocess QEMU test flow.
- **Important symbols/config:** x86 kernel/initrd assets; `do_test(..., 'pc')`; command line includes `rdinit=/bin/bash`.
- **Dependencies:** `multiprocess.Multiprocess` base logic and Fedora assets.
- **Integration role:** Confirms multiprocess architecture path on x86 machine type.
- **Risks:** Thin adapter; failures typically originate in shared multiprocess infrastructure.
- **Study notes:** Treat this as parameterization layer.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_netdev_ethtool.py`
- **Purpose:** Runs guest `ethtool -t` offline tests for emulated NICs, primarily `igb`.
- **Important symbols/config:** `timeout=45`, custom kernel/rootfs assets, kernel `init=/usr/sbin/ethtool -- -t eth1 offline`, expected console pattern `PASS`.
- **Dependencies:** Guest image with required NIC drivers and `ethtool`, QEMU device model support.
- **Integration role:** Device functional smoke test for NIC self-test path.
- **Risks:** Skipped tests indicate known incomplete emulation for other cards; PASS/FAIL string matching is coarse.
- **Study notes:** `common_test_code()` is reusable pattern for per-device validation.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_pc_cpu_hotplug_props.py`
- **Purpose:** Verifies CPU hotplug works without explicitly specifying `die-id` on PC.
- **Important symbols/config:** `-smp 1,...,maxcpus=8`; add one `qemu64-x86_64-cpu` with socket/core/thread IDs only; expect 2 CPUs.
- **Dependencies:** QMP `query-cpus-fast`.
- **Integration role:** Compatibility guard for CPU hotplug property defaults on x86.
- **Risks:** Narrow scenario; does not test broader topology combinations.
- **Study notes:** Simple but important ABI/CLI behavior check.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_rebuild_vmfd.py`
- **Purpose:** Tests KVM VMFD rebuild-on-reset feature and related subsystem hooks.
- **Important symbols/config:** `-machine q35,x-change-vmfd-on-reset=on`, tracepoints (`kvm_reset_vmfd`, `kvmpit_post_vmfd_change`, `vmbus_handle_vmfd_change`), reset paths (console reboot and QMP `system_reset`).
- **Dependencies:** KVM, host CPU features (for Hyper-V case), external UKI/OVMF artifacts.
- **Integration role:** Newer functional coverage for post-reset KVM state rebuild semantics.
- **Risks:** Strong dependence on trace/log text; external artifacts from personal GitLab paths may be fragile.
- **Study notes:** `check_logs()` is the key oracle; test variants validate subsystem callbacks.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_replay.py`
- **Purpose:** Record/replay boot validation using blkreplay and net replay filter on x86 machines.
- **Important symbols/config:** `run_rr(..., shift=5)`, `filter-replay`, qcow2 overlay creation via `qemu-img`, machine-specific block device choice (`virtio-blk` vs `ide-hd`).
- **Dependencies:** `replay_kernel.ReplayKernelBase`, `qemu-img`, external tuxboot kernel/rootfs.
- **Integration role:** Ensures deterministic replay pipeline remains functional for x86 boot workloads.
- **Risks:** Storage/network replay timing can be flaky; one test already marked flaky.
- **Study notes:** Observe how runtime image is transformed from compressed rootfs to raw-backed qcow2 overlay.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_reverse_debug.py`
- **Purpose:** x86 wrapper for reverse debugging smoke test (`pc`, BIOS-only start).
- **Important symbols/config:** Calls `reverse_debugging(gdb_arch='x86-64')`; marked flaky with issue reference.
- **Dependencies:** `reverse_debugging.ReverseDebugging` base class and GDB integration path.
- **Integration role:** Ensures reverse-execution debugging infrastructure works on x86 target.
- **Risks:** Flaky status indicates instability in replay/debug timing or tooling interactions.
- **Study notes:** Core logic is in shared base, not this wrapper.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_tuxrun.py`
- **Purpose:** Boots known-good tuxrun-style x86 images as a baseline integration test.
- **Important symbols/config:** `common_tuxrun()` with `q35`, CPU `Nehalem`, IDE root drive, no wait-for-shutdown.
- **Dependencies:** `TuxRunBaselineTest` framework and tuxboot assets.
- **Integration role:** Broad smoke test aligning with external LKFT/tuxrun workflows.
- **Risks:** External artifact availability/versioning can affect stability.
- **Study notes:** This is primarily a compatibility baseline, not deep feature validation.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_vfio_user_client.py`
- **Purpose:** Validates vfio-user PCI client path using two VMs (server VM hosts libvfio-user example; client VM consumes `vfio-user-pci`).
- **Important symbols/config:** `EXPECTED_SERVER_LINES`, virtio-serial bridge via UNIX socket, JSON-style `-device vfio-user-pci` config, server log scraping.
- **Dependencies:** Two concurrent VMs, external kernel/rootfs from test repo, guest tools (`socat`, gpio server binary/module support).
- **Integration role:** End-to-end integration without requiring host-native vfio-user server deployment.
- **Risks:** Multi-VM orchestration and exact expected log lines are fragile; bare `except:` on client launch can hide exception types.
- **Study notes:** Main oracle is presence of sampled server debug lines, not full device functional exercise.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_vhost_user_bridge.py`
- **Purpose:** Tests `contrib/vhost-user-bridge` with guest networking, TFTP download, and HTTP upload verification.
- **Important symbols/config:** Dynamic ports via `Ports`, hub topology (`socket` + `user` netdev via `hubport`), memfd shared memory, host/guest UUID hash checks.
- **Dependencies:** Built `contrib/vhost-user-bridge` binary, KVM, multiple netdev backends, guest busybox tools (`tftp`, `sha256sum`).
- **Integration role:** Host utility + guest networking integration test for vhost-user bridge path.
- **Risks:** Heavy environment coupling (binary presence, networking timing, subprocess lifecycle).
- **Study notes:** `assemble_vubr_args()` adds `stdbuf` to preserve log ordering; useful for debugging flakes.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_virtio_balloon.py`
- **Purpose:** Validates virtio-balloon guest stats lifecycle before/after driver load and across system reset.
- **Important symbols/config:** `UNSET_STATS_VALUE`, QMP `qom-set` polling interval, `qom-get guest-stats`, BIOS-phase reset assumption aided by `-boot menu=on`.
- **Dependencies:** KVM, Fedora kernel/initrd/cloud image, guest root mount/chroot sequence, virtio-balloon module.
- **Integration role:** Ensures stats plumbing correctness and reset semantics for balloon telemetry.
- **Risks:** Contains race-sensitive reset-stop window acknowledged in comments; timing retries mitigate but don’t remove flake risk.
- **Study notes:** Distinguish expected stat keys vs always-unset keys in `assert_running_stats()`.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_virtio_gpu.py`
- **Purpose:** Tests virgl capability via `virtio-vga-gl` and `vhost-user-vga` paths.
- **Important symbols/config:** `pick_default_vug_bin()`, EGL headless display, memfd-backed machine for vhost-user case, socketpair FD passing to `vhost-user-gpu`.
- **Dependencies:** KVM, virgl-capable environment, built `contrib/vhost-user-gpu`, external kernel/initrd.
- **Integration role:** GPU virtualization feature smoke tests spanning in-process and vhost-user backend models.
- **Risks:** Frequently environment-limited (VirGL availability); launch failures converted to skips.
- **Study notes:** Subprocess + inherited FD handling is central in vhost-user mode.

### `sources/virtualization-containers/qemu/tests/functional/x86_64/test_virtio_version.py`
- **Purpose:** Checks virtio PCI device ID/interface behavior across modern/transitional/legacy variants and naming aliases.
- **Important symbols/config:** Virtio/PCI ID constants, `run_device()` with `query-pci`, `check_all_variants()`, `check_modern_only()`, `qom-list-types` interface checks.
- **Dependencies:** QMP `query-pci` and `qom-list-types`, device models supporting variant options.
- **Integration role:** Compatibility test for user-visible virtio device type semantics and PCI IDs.
- **Risks:** One assertion appears ineffective: `self.assertEqual(dev_trans, dev_trans)` is tautological and may miss intended comparison; hard-coded IDs require updates if policy changes.
- **Study notes:** Strong coverage of CLI/device-model compatibility contract; review and possibly fix the tautological assertion.

