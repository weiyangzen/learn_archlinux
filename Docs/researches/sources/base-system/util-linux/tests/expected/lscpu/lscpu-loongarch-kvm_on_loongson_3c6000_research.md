# Research: sources/base-system/util-linux/tests/expected/lscpu/lscpu-loongarch-kvm_on_loongson_3c6000

Source group: `group-009348-fefb5d61ee42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `lscpu-arm-A510-A710-A715-X3`
- **Purpose:** Golden `lscpu` expected output for a heterogeneous ARM big.LITTLE system (A510/A710/A715/X3), including per-cluster frequency/capability differences.
- **Important symbols/config:** Multiple repeated `Model name` blocks with different `Core(s) per socket` and MHz ranges; common ARMv8+ flags (`i8mm`, `bf16`, `bti`, `paca/pacg`); vulnerability lines include one explicit vulnerable state (`Spectre v2` with unprivileged eBPF).
- **Dependencies/integration role:** Validates `lscpu` handling of mixed-core ARM topology and vulnerability reporting, plus parsable CPU/Core/Socket/cache tables under two mapping modes.
- **Risks/study notes:** Repeated labels (`Model name`, `Core(s) per socket`) are easy to mis-aggregate; second parsable table changes socket mapping materially; good fixture for regression tests around hybrid-core summarization.

### `lscpu-armv7`
- **Purpose:** Baseline ARMv7 expected output (small, non-NUMA, 2 CPUs).
- **Important symbols/config:** ARMv7-era flags (`swp`, `thumb`, `neon`, `vfpv4`), single model block (`Cortex-A15`), minimal topology columns (no cache columns in parsable table).
- **Dependencies/integration role:** Exercises legacy ARM formatting path and compact parsable schema.
- **Risks/study notes:** Good control sample for ensuring modern feature logic does not leak into older arches.

### `lscpu-loongarch-kvm_on_loongson_3c6000`
- **Purpose:** LoongArch virtualized/large-core-count expected output (32 CPUs, 32 sockets, NUMA 1 node).
- **Important symbols/config:** LoongArch flags (`lsx`, `lasx`, `lbt_*`), extensive vulnerability matrix all “Not affected,” per-CPU unique socket/core/cache IDs.
- **Dependencies/integration role:** Verifies LoongArch decoder paths, cache-instance counting, and vulnerability field support on this arch.
- **Risks/study notes:** `Core(s) per socket: 1` with `Socket(s): 32` is unusual but intentional; parsable rows are identity-like and can hide grouping bugs.

### `lscpu-loongarch-loongson_3a5000_hv`
- **Purpose:** LoongArch HV variant expected output with compact 4-core topology.
- **Important symbols/config:** Model `Loongson-3A5000-HV`, flags include `lvz` virtualization-related capability, 4 per-core private caches + shared L3.
- **Dependencies/integration role:** Confirms LoongArch model/flag rendering and cache hierarchy formatting in a simpler topology.
- **Risks/study notes:** No vulnerability section here unlike the prior LoongArch fixture; test coverage should not assume vulnerabilities are always present.

### `lscpu-ppc-qemu`
- **Purpose:** Minimal PPC expected output under QEMU.
- **Important symbols/config:** Single CPU, legacy model string (`740/750`), parsable table variant where `Socket` becomes `-` in second block.
- **Dependencies/integration role:** Checks PPC legacy parsing and missing/unknown socket normalization.
- **Risks/study notes:** `-` placeholder handling is critical for stable parsable output comparisons.

### `lscpu-ppc64-POWER7`
- **Purpose:** PPC64 POWER7 SMP expected output (16 CPUs, SMT4-like layout via threads/core and multi-socket).
- **Important symbols/config:** `Thread(s) per core: 4`, cache instances tied to 4 core groups, NUMA single node, alternate parsable table collapses socket and remaps core IDs (0,4,8,12).
- **Dependencies/integration role:** Exercises POWER-specific topology interpretation and alternate parse-mode normalization.
- **Risks/study notes:** Core ID remapping between tables is a regression hotspot for parsable mode changes.

### `lscpu-ppc64-POWER7-64cpu`
- **Purpose:** Large PPC64 POWER7 virtualized fixture (64 CPUs) with pHyp metadata.
- **Important symbols/config:** `Hypervisor vendor: pHyp`, `Virtualization type: para`, NUMA shows node1 present but empty CPU list.
- **Dependencies/integration role:** Validates high-CPU-count formatting, virtualization fields, and odd NUMA list edge cases.
- **Risks/study notes:** Empty `NUMA node1 CPU(s):` must round-trip exactly; second parsable table again uses `Socket: -` and remapped core IDs.

### `lscpu-rv64-linux`
- **Purpose:** Small RISC-V expected output with SMT (`Thread(s) per core: 2`).
- **Important symbols/config:** ISA `rv64imafdc`, shared L2, second parsable table uses `Core`/`Socket` as `-`.
- **Dependencies/integration role:** Covers RISC-V ISA line rendering and fallback topology when core/socket metadata are unavailable.
- **Risks/study notes:** Mixed availability of topology fields is a key parser/output compatibility case.

### `lscpu-rv64-milkvpioneer`
- **Purpose:** Large RISC-V NUMA fixture (64 CPUs, 4 NUMA nodes).
- **Important symbols/config:** Vendor/model placeholders (`Vendor ID: 0x5b7`, `Model name: -`), ISA includes vector extension (`rv64imafdcv`), two parsable tables differ strongly in core numbering patterns.
- **Dependencies/integration role:** Tests RISC-V large topology and NUMA distribution rendering.
- **Risks/study notes:** Non-monotonic/altered core IDs in second table are deliberate; fragile area for sort/normalization logic.

### `lscpu-rv64-visionfive2`
- **Purpose:** RISC-V desktop-class board fixture with richer ISA extensions.
- **Important symbols/config:** Extended ISA tokens (`zba`, `zbb`, `zicntr`, etc.), one shared L2, second parsable table has altered core IDs (`0->3`, `3->4` pattern).
- **Dependencies/integration role:** Validates extension-string serialization and per-CPU cache-instance mapping.
- **Risks/study notes:** Core-ID inconsistencies across parse blocks should be treated as expected fixture behavior, not data corruption.

### `lscpu-s390-kvm`
- **Purpose:** s390 KVM guest expected output.
- **Important symbols/config:** s390-specific fields (`Socket(s) per book`, `Book(s)`, `Dispatching mode`), hypervisor lines (`KVM/Linux`, `KVM`), second parsable table collapses sockets to `-` and cores to `0`.
- **Dependencies/integration role:** Exercises s390 topology vocabulary and virtualization metadata printing.
- **Risks/study notes:** Book/socket semantics differ from x86/ARM assumptions; avoid generic topology assumptions in parser tests.

### `lscpu-s390-lpar`
- **Purpose:** s390 LPAR expected output with offline CPU reporting.
- **Important symbols/config:** Explicit `Off-line CPU(s) list`, `Dispatching mode: vertical`, PR/SM hypervisor vendor IBM.
- **Dependencies/integration role:** Validates offline CPU list formatting and non-contiguous CPU indexing in parsable tables.
- **Risks/study notes:** Sparse CPU IDs and transformed core/socket IDs in second table are important edge cases.

### `lscpu-s390-lpar-drawer`
- **Purpose:** Advanced s390 topology fixture including drawers/books and multi-level split L2 (`L2d`/`L2i`).
- **Important symbols/config:** `Book(s) per drawer`, `Drawer(s)`, dynamic/static MHz fields, large shared `L4 cache`, `NUMA node0 CPU(s): 0-140` despite only 8 online CPUs.
- **Dependencies/integration role:** Tests uncommon s390 fields and cache label diversity.
- **Risks/study notes:** Mismatch between online CPUs and NUMA node CPU range is intentional fixture complexity; parsable second block shifts socket IDs.

### `lscpu-s390-nested-virt`
- **Purpose:** s390 nested virtualization fixture with vulnerabilities.
- **Important symbols/config:** Drawer/book fields plus KVM hypervisor metadata; vulnerability lines include mitigations for Spectre v1/v2.
- **Dependencies/integration role:** Combines s390 topology + vulnerability reporting paths in one fixture.
- **Risks/study notes:** Useful for verifying vulnerability section appears on s390 when kernel exposes it.

### `lscpu-s390-zvm`
- **Purpose:** s390 z/VM guest expected output.
- **Important symbols/config:** `Hypervisor: z/VM 6.1.0`, 4 books, horizontal dispatching, second parsable block collapses cores/sockets.
- **Dependencies/integration role:** Ensures vendor/version hypervisor strings are preserved exactly.
- **Risks/study notes:** Hypervisor string formatting/version tokenization is brittle in strict expected-output tests.

### `lscpu-sparc64`
- **Purpose:** SPARC64 fixture with non-zero/non-contiguous online CPU IDs.
- **Important symbols/config:** `On-line CPU(s) list: 6,7,10,11,14,15`, model `TI UltraSparc II`, flag `sun4u`.
- **Dependencies/integration role:** Tests CPU list parsing for sparse IDs and SPARC-specific field set.
- **Risks/study notes:** Parsable second table collapses cores to 0 with `Socket: -`; regression risk for sparse CPU ordering.

### `lscpu-vbox-win`
- **Purpose:** x86 VirtualBox-on-Windows-like guest fixture.
- **Important symbols/config:** `Hypervisor vendor: Oracle`, Intel mobile CPU model, cache labels include `L2d` (not generic `L2`), no vulnerability section.
- **Dependencies/integration role:** Validates virtualization vendor detection and cache label variations on x86.
- **Risks/study notes:** Distinguish `L2d` naming from other fixtures; do not hardcode one cache label schema.

### `lscpu-vmware_fpe`
- **Purpose:** x86 AMD under VMware fixture with richer mitigations and NUMA.
- **Important symbols/config:** AMD Opteron model, long AMD feature list (`xop`, `fma4`, etc.), NUMA 4 nodes, mitigation-heavy vulnerability lines.
- **Dependencies/integration role:** Exercises dense flags parsing, AMD virtualization/capability output, and per-node CPU partitioning.
- **Risks/study notes:** Two parsable tables differ in core numbering policy; shared-cache IDs are nontrivial and easy to regress.

### `lscpu-x86_64-64cpu`
- **Purpose:** High-core-count Intel x86_64 fixture (64 CPUs, 4 sockets, SMT2).
- **Important symbols/config:** Complex NUMA listings (`node0`, `node2`, `node3` only), repeated cache IDs across sibling threads, second parsable table remaps cores/sockets.
- **Dependencies/integration role:** Stress-tests topology normalization and cache-sharing representation at scale.
- **Risks/study notes:** Missing `node1` and strided CPU lists are intentional; parsable table comparison logic must be strict but architecture-aware.

### `lscpu-x86_64-64cpu-linux6.2`
- **Purpose:** Modern Intel laptop/server-style Linux 6.2 fixture with full vulnerability matrix.
- **Important symbols/config:** 11th Gen i7 flags include AVX-512-related tokens and `ibt`; vulnerabilities mostly mitigated/not affected; symmetric SMT mapping in parsable tables.
- **Dependencies/integration role:** Validates newer kernel-exposed fields (`Byte Order`, microcode, modern mitigations) and stable parse blocks.
- **Risks/study notes:** Long flags/vulnerability strings are sensitive to kernel/version drift; fixture likely pins exact wording.

### `lscpu-x86_64-dell_e4310`
- **Purpose:** Older Intel x86_64 laptop fixture.
- **Important symbols/config:** First-gen Core i5-era capability set (no AVX), SMT2 with 2 cores, second parse table remaps core IDs (`1 -> 2` for sibling group style).
- **Dependencies/integration role:** Regression baseline for older x86 capability formatting and basic cache topology.
- **Risks/study notes:** Useful contrast against modern x86 fixture to catch accidental backport of newer fields/labels.

### `lscpu-x86_64-epyc_7451`
- **Purpose:** Large AMD EPYC dual-socket fixture (96 CPUs) with 8 NUMA nodes and deep cache hierarchy.
- **Important symbols/config:** AMD family 23 flags, `Core(s) per socket: 24`, L3 as 16 instances, extensive CPU-to-node distribution, three parsable-style blocks (including remapped core IDs).
- **Dependencies/integration role:** Major stress fixture for large NUMA + SMT + cache-sharing correctness.
- **Risks/study notes:** Very high chance of off-by-one/remap regressions in CPU/core/socket IDs; compare by exact expected text, especially repeated halves (0-47 mirrored by 48-95).

