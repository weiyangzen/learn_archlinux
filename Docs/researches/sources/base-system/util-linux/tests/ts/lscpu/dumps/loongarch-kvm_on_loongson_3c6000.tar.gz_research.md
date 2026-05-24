# Research: sources/base-system/util-linux/tests/ts/lscpu/dumps/loongarch-kvm_on_loongson_3c6000.tar.gz

Source group: `group-009463-b03d7f04a94d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/arm-A510-A710-A715-X3.tar.gz`
- **Purpose:** `lscpu` sysroot fixture for a modern big.LITTLE ARM platform profile (A510/A710/A715/X3 naming).
- **Important symbols/config:** Archive root `arm-A510-A710-A715-X3/`; ~1233 entries; 8 CPU dirs under `sys/devices/system/cpu/cpu*`; has `proc/cpuinfo`, `proc/bus/pci/devices`, `cpufreq/`, `cache/`, `topology/`; no `sys/kernel/cpu_byteorder`.
- **Dependencies:** Consumed by the test harness via `tar`/`gzip` and `lscpu --sysroot` in [`lscpu` test driver](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lscpu/lscpu); fixture creation pattern from [`mk-input.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lscpu/mk-input.sh).
- **Integration role:** Exercises ARM topology and frequency parsing in all three test invocations: default, `--parse`, `--parse --physical`.
- **Risks:** Missing `cpu_byteorder` triggers harness line deletion for “Byte Order”, so expected output depends on harness normalization path.
- **Study notes:** Good target to study mixed-cluster cpufreq policy handling and topology reconciliation against `proc/cpuinfo`.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/armv7.tar.gz`
- **Purpose:** Legacy/32-bit ARM fixture for compatibility regression coverage.
- **Important symbols/config:** Root `armv7/`; ~116 entries; 2 CPU dirs; has `proc/cpuinfo`, `cpufreq`, `topology`; no `proc/bus/pci/devices`; no `cpu_byteorder`; no cache subtree detected.
- **Dependencies:** Same harness path (`tar -zxf`, then `lscpu --sysroot`) in [`lscpu` test driver](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lscpu/lscpu).
- **Integration role:** Covers minimal ARM sysfs layouts and reduced metadata cases.
- **Risks:** Sparse data (no cache tree, no PCI devices file) can hide parser assumptions if tests only compare normalized outputs.
- **Study notes:** Useful for checking fallback behavior when only core topology primitives are present.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/loongarch-kvm_on_loongson_3c6000.tar.gz`
- **Purpose:** Large LoongArch KVM-on-Loongson fixture for virtualization/topology richness.
- **Important symbols/config:** Root `loongarch-kvm_on_loongson_3c6000/`; ~2323 entries; 32 CPU dirs; has `proc/cpuinfo`, `proc/bus/pci/devices`, `cpu_byteorder`, node `cpumap`, `cpufreq`, `cache`, `topology`.
- **Dependencies:** Harness plus LoongArch-related `lscpu` decoding paths.
- **Integration role:** Stress fixture for NUMA/topology/cache parsing on LoongArch.
- **Risks:** Very large/complex dump increases chance of silent fixture drift and harder triage when output changes.
- **Study notes:** Prioritize node/cpu map consistency checks and KVM-related identification fields.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/loongarch-loongson_3a5000_hv.tar.gz`
- **Purpose:** Smaller LoongArch hypervisor fixture, likely focused on host-virtualized layout.
- **Important symbols/config:** Root `loongarch-loongson_3a5000_hv/`; ~309 entries; 4 CPU dirs; has `proc/cpuinfo`, `proc/bus/pci/devices`, `cpu_byteorder`, node `cpumap`, `cache`, `topology`; no `cpufreq` tree.
- **Dependencies:** Same harness; relies on sysroot byte-order file being honored.
- **Integration role:** Complements the 3c6000 dump with a lighter LoongArch scenario and different feature surface (`cpufreq` absent).
- **Risks:** Absence of `cpufreq` can expose optional-path bugs; differences vs larger LoongArch fixture can cause expectation mismatch if generalized.
- **Study notes:** Compare with the 3c6000 fixture to isolate which `lscpu` fields depend on `cpufreq` presence.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/ppc-qemu.tar.gz`
- **Purpose:** Minimal PowerPC QEMU fixture for virtualized PPC behavior.
- **Important symbols/config:** Root `ppc-qemu/`; ~64 entries; 1 CPU dir; has `proc/cpuinfo`, `proc/bus/pci/devices`, `cpufreq`, `cache`, `topology`; no `cpu_byteorder`.
- **Dependencies:** `lscpu` PPC decoding under sysroot mode; harness byte-order normalization may apply.
- **Integration role:** Baseline PPC virtual-machine case with compact metadata.
- **Risks:** Single-CPU shape may not catch SMT/core-sibling regressions.
- **Study notes:** Pair with POWER7 fixtures to distinguish “virtual minimal” vs “real/multi-core” PPC parsing paths.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/ppc64-POWER7-64cpu.tar.gz`
- **Purpose:** High-core-count POWER7 fixture (64 CPUs) for scale and SMT/topology parsing.
- **Important symbols/config:** Root `ppc64-POWER7-64cpu/`; ~2720 entries; 64 CPU dirs; has `proc/cpuinfo`, `proc/bus/pci/devices`, 2 node `cpumap` files, `cpufreq`, `cache`, `topology`; no `cpu_byteorder`.
- **Dependencies:** Same harness; stresses `--parse` and `--parse --physical` output volume/stability.
- **Integration role:** Primary large PPC64 regression fixture for multi-socket/NUMA-like mapping.
- **Risks:** Output churn risk is high because many per-CPU fields exist; normalization gaps become noisy.
- **Study notes:** Ideal for validating physical-vs-logical parse columns and sibling mask correctness.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/ppc64-POWER7.tar.gz`
- **Purpose:** Medium-size POWER7 fixture (16 CPUs) for PPC64 behavior without 64-CPU scale.
- **Important symbols/config:** Root `ppc64-POWER7/`; ~676 entries; 16 CPU dirs; has `proc/cpuinfo`, `proc/bus/pci/devices`, 1 node `cpumap`, `cpufreq`, `cache`, `topology`; no `cpu_byteorder`.
- **Dependencies:** Same harness invocation sequence.
- **Integration role:** Bridge fixture between `ppc-qemu` minimal case and 64-CPU stress case.
- **Risks:** Byte-order line normalization still depends on harness since `cpu_byteorder` is absent.
- **Study notes:** Useful control case for identifying regressions introduced only at higher CPU counts.

### FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/rv64-linux.tar.gz`
- **Purpose:** RISC-V 64-bit Linux fixture for rv64 parsing coverage.
- **Important symbols/config:** Root `rv64-linux/`; ~155 entries; 2 CPU dirs; has `proc/cpuinfo`, `cache`, `topology`; no `proc/bus/pci/devices`; no `cpufreq`; no `cpu_byteorder`.
- **Dependencies:** Harness sysroot flow; RISC-V-specific parser fields in `lscpu`.
- **Integration role:** Minimal rv64 baseline that checks support when only core topology/cache metadata is present.
- **Risks:** Missing PCI and cpufreq reduces surface area; regressions in those optional branches won’t be caught here.
- **Study notes:** Compare with other rv64 fixtures in the same directory (`rv64-visionfive2`, `rv64-milkvpioneer`) for broader RISC-V coverage.

