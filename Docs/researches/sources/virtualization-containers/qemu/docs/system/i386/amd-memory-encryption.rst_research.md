# Research: sources/virtualization-containers/qemu/docs/system/i386/amd-memory-encryption.rst

Source group: `group-036181-a786ac69e231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/system/i386/amd-memory-encryption.rst`
- **Purpose:** End-to-end operator/developer guide for AMD confidential computing modes in QEMU/KVM: SEV, SEV-ES, and SEV-SNP launch flows, measurement, and command-line usage.
- **Important symbols/config:** `sev-guest` / `sev-snp-guest` objects; `MEMORY_ENCRYPT_OP` ioctls (`LAUNCH_*`, `SNP_LAUNCH_*`); `policy` bits (notably SEV-ES bit); `cbitpos`, `reduced-phys-bits`; QMP `query-sev`, `query-sev-launch-measure`.
- **Dependencies:** AMD-SP firmware APIs/specs, KVM memory-encrypt ioctls, AMD CPU support, guest firmware blobs (e.g., stateless `OVMF.fd`), optional kernel-hash path (`kernel-hashes=on`), VMSA layout definitions.
- **Integration role:** Primary reference tying QEMU CLI/QAPI to kernel/firmware attestation semantics; bridges launch config with external guest-owner verification logic.
- **Risks:** Mis-set policy/launch blobs break measurement; SEV-ES functional limits (no SMM/reboot, requires in-kernel irqchip); SNP finish inputs (`id-block`, `id-auth`, `host_data`) are security-sensitive; snapshot/migration/debug support is incomplete or TODO in doc.
- **Study notes:** Pay attention to expected measurement formula inputs (`API_*`, `BUILD`, `POLICY`, `MNONCE`, `GCTX.LD`) and where each is sourced.

## `sources/virtualization-containers/qemu/docs/system/i386/cpu.rst`
- **Purpose:** Thin wrapper page for i386 CPU docs.
- **Important symbols/config:** Only `.. include:: ../cpu-models-x86.rst.inc`.
- **Dependencies:** Entire content depends on included shared file.
- **Integration role:** Keeps i386 doc tree consistent while centralizing CPU model details elsewhere.
- **Risks:** Any consumer reading this file alone misses actual CPU guidance.
- **Study notes:** Follow the include target for substantive CPU model/feature behavior.

## `sources/virtualization-containers/qemu/docs/system/i386/hyperv.rst`
- **Purpose:** Comprehensive map of Hyper-V enlightenments exposed by QEMU/KVM for Windows/Hyper-V guests.
- **Important symbols/config:** `hv-*` CPU flags (`hv-time`, `hv-synic`, `hv-stimer`, `hv-evmcs`, etc.), dependency chains between flags, CPUID leaf remapping behavior, `hv-passthrough`, `hv-enforce-cpuid`, version/vendor ID knobs.
- **Dependencies:** KVM Hyper-V support, CPU vendor capabilities (Intel-only `hv-evmcs`, APICv/AVIC for `hv-avic`), nested virtualization paths, sometimes extra devices (`vmbus-bridge` for `hv-syndbg`).
- **Integration role:** Decision matrix for performance vs compatibility vs migration/security behavior in Windows-centric VM configs.
- **Risks:** `hv-passthrough` harms migration portability; `hv-crash` can block Windows dump generation; incorrect `hv-no-nonarch-coresharing` can misrepresent SMT safety; nested/timing features have hardware constraints.
- **Study notes:** Start from recommendation section and then selectively enable exceptions per workload (regular Windows vs nested Hyper-V/WSL2).

## `sources/virtualization-containers/qemu/docs/system/i386/kvm-pv.rst`
- **Purpose:** Documents generic KVM paravirtual CPU features for x86 guests.
- **Important symbols/config:** Default-enabled flags (`kvmclock`, `kvm-asyncpf`, `kvm-pv-eoi`, etc.), newer replacements (`kvm-asyncpf-int`), optional `kvm-pv-enforce-cpuid`.
- **Dependencies:** KVM acceleration enabled; some features tied to host kernel version; `kvm-msi-ext-dest-id` conditions include x2APIC + split irqchip.
- **Integration role:** Baseline PV feature contract for Linux guests and host CPU passthrough behavior (`-cpu host`).
- **Risks:** Deprecated flags (`kvm-mmu`, `kvm-asyncpf` path) can mislead configs; implicit passthrough may reduce migration determinism.
- **Study notes:** Treat this as capability inventory plus version floor hints, then verify host kernel support in practice.

## `sources/virtualization-containers/qemu/docs/system/i386/microvm.rst`
- **Purpose:** Defines the minimalist `microvm` machine model aimed at fast boot and low footprint.
- **Important symbols/config:** `-M microvm` options (`pit`, `pic`, `rtc`, `isa-serial`, `x-option-roms`, `auto-kernel-cmdline`), virtio-mmio device model, no PCI/ACPI.
- **Dependencies:** KVM for best experience (`kvmclock`), host kernel/initrd boot path (firmware cannot boot virtio-mmio block directly), optional CPU feature dependency (`TSC_DEADLINE`) for disabling legacy timers.
- **Integration role:** Lightweight alternative machine type for short-lived workloads and benchmarking baselines.
- **Risks:** No hotplug, no PCI-only devices, no cross-version live migration; shutdown/reboot semantics differ (triple-fault path).
- **Study notes:** Console/device choices (`ttyS0` vs `hvc0`) and kernel cmdline are critical for successful boot/debug.

## `sources/virtualization-containers/qemu/docs/system/i386/nitro-enclave.rst`
- **Purpose:** Describes QEMU `nitro-enclave` machine emulation for local testing of AWS Nitro Enclave-style EIF workloads.
- **Important symbols/config:** `-M nitro-enclave,vsock=...`; machine options (`id`, `parent-role`, `parent-id`); vhost-user-vsock chardev wiring and CID forwarding model.
- **Dependencies:** Build deps `libcbor` + `gnutls`; external vsock backend process (e.g., `vhost-device-vsock`); host-side AF_VSOCK services (heartbeat/protocol participants).
- **Integration role:** Reproduces enclave communication/attestation-adjacent environment locally without full AWS runtime.
- **Risks:** Boot/health depends on correct heartbeat and CID/port forwarding topology; external process orchestration is mandatory and easy to misconfigure.
- **Study notes:** This is operationally multi-process; test plans should include backend, host services, and guest startup sequence together.

## `sources/virtualization-containers/qemu/docs/system/i386/pc.rst`
- **Purpose:** Entry page for i440fx PC machine docs.
- **Important symbols/config:** Includes `../target-i386-desc.rst.inc`.
- **Dependencies:** Real peripheral/content details are in included file.
- **Integration role:** Stable doc anchor for classic `pc-i440fx`/`pc` machine family.
- **Risks:** Standalone read gives almost no actionable detail.
- **Study notes:** Resolve include to compare with other machine types (`q35`, `microvm`, etc.).

## `sources/virtualization-containers/qemu/docs/system/i386/sgx.rst`
- **Purpose:** Guides SGX virtualization in QEMU/KVM: CPUID exposure, EPC provisioning, launch configuration, and NUMA mapping.
- **Important symbols/config:** `memory-backend-epc`; `-M sgx-epc.N.memdev=...`; CPU flags (`+sgx`, `+sgxlc`, SGX subfeature flags); fw_cfg entry `etc/msr_feature_control`.
- **Dependencies:** Host SGX hardware + KVM SGX support + guest OS SGX stack; EPC must be explicitly allocated; CPUID-driven enumeration constraints.
- **Integration role:** Connects VM config, firmware behavior, and guest-visible SGX capability/limits.
- **Risks:** SGX not enabled by default in built-in CPU models; too many EPC sections may exceed guest kernel support; live migration is functionally possible but architecturally fragile due to key/EPC rebinding.
- **Study notes:** Distinguish “expose feature bits” from “provision EPC memory”; both are required for usable SGX guests.

## `sources/virtualization-containers/qemu/docs/system/i386/tdx.rst`
- **Purpose:** Introduces Intel TDX guest model in QEMU/KVM, including prerequisites, firmware loading, feature control boundaries, and launch restrictions.
- **Important symbols/config:** `tdx-guest` object; `confidential-guest-support=tdx0`; `KVM_CAP_VM_TYPES`/`KVM_X86_TDX_VM`; `KVM_TDX_INIT_VM`, `KVM_TDX_CAPABILITIES`, `KVM_TDX_INIT_MEM_REGION`; attributes/XFAM/CPUID config.
- **Dependencies:** Initialized TDX module on host, KVM TDX support, TDVF (typically OVMF via `-bios`), split irqchip requirement.
- **Integration role:** Defines the control plane contract between QEMU CLI and KVM TDX VM initialization.
- **Risks:** Feature requests can be forcibly overridden by TDX fixed-1 constraints; no readonly private mem, no SMM; debugging/attestation/migration marked future work.
- **Study notes:** Treat capability query as authoritative source for what can be configured rather than assuming normal VM feature controls.

## `sources/virtualization-containers/qemu/docs/system/i386/xen.rst`
- **Purpose:** Explains running Xen-oriented HVM/PV workloads atop QEMU+KVM with Xen hypercall/event-channel support.
- **Important symbols/config:** `--accel kvm,xen-version=... ,kernel-irqchip=split`; `+xen-vapic`; accelerator properties (`xen-evtchn-max-pirq`, `xen-gnttab-max-frames`); Xen PV device models (`xen-console`, `xen-net-device`, `if=xen` disk).
- **Dependencies:** Linux host kernel support (minimum and versioned optimizations), mandatory split irqchip, guest driver/bootloader behavior for PV vs emulated devices, optional Xen PV shim for PV kernels.
- **Integration role:** Compatibility layer enabling Xen-expecting guests/tools in KVM deployments.
- **Risks:** Mis-sized PIRQ/grant-table limits can bottleneck high-device or high-throughput guests; mixed Hyper-V/Xen CPUID leaf interactions can complicate guest detection logic.
- **Study notes:** Distinguish HVM-with-PV-devices flow from PV-shim boot flow; they have different boot artifacts and console expectations.

## `sources/virtualization-containers/qemu/docs/system/i386/xenpvh.rst`
- **Purpose:** Documents minimal `xenpvh` machine for Xen PVH guests emphasizing virtio-pci over broad emulation.
- **Important symbols/config:** `-machine xenpvh,...` with explicit RAM/PCI aperture parameters; relies on Xen domain attach flow (`-xen-domid`, `-xen-attach`); typical virtio-net-pci setup.
- **Dependencies:** Xen toolstack usually generates command line; guest/Xen support for provided PCIe+virtio path.
- **Integration role:** Lean machine profile for PVH mode where hardware virt is used but device model stays minimal.
- **Risks:** Manual invocation is parameter-dense and error-prone; practical usability tied to Xen toolstack orchestration.
- **Study notes:** Use as reference for machine topology/required knobs, not as a general-purpose standalone x86 machine recipe.

