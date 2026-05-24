# Research: sources/virtualization-containers/qemu/docs/system/riscv/microblaze-v-generic.rst

Source group: `group-036185-0c9a62362246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/system/riscv/microblaze-v-generic.rst`
- **Purpose:** Introduces QEMU’s `amd-microblaze-v-generic` RISC-V machine for AMD MicroBlaze-V and gives a minimal U-Boot boot example.
- **Important symbols/configuration:** Machine `-M amd-microblaze-v-generic`; CPU profile is RV32I + `Zicsr` + `Zifencei` + `m/a/f/c`; example loads SPL at `0x80000000`, U-Boot at `0x80200000`, DTB at `0x83000000`, RAM `-m 2g`.
- **Dependencies:** `qemu-system-riscv32`, U-Boot artifacts (`u-boot-spl.bin`, `u-boot.img`), external `system.dtb`.
- **Integration role:** Board-specific target for validating MicroBlaze-V-compatible software flows in QEMU, especially early boot staging via `-device loader`.
- **Risks:** Hardcoded load addresses can mismatch firmware layout; doc only states RV32 config while MicroBlaze-V can be 32/64-bit in hardware; limited device list may not match full silicon expectations.
- **Study notes:** Verify how loader addresses map to machine memory map; confirm whether board model currently supports 64-bit variant or only RV32 path in practice.

### `sources/virtualization-containers/qemu/docs/system/riscv/microchip-icicle-kit.rst`
- **Purpose:** Documents `microchip-icicle-kit` machine, boot source selection rules (`-bios`/`-kernel`), DTB requirements, and current HSS limitations.
- **Important symbols/configuration:** E51 + 4 U54; default RAM 1537 MiB with init sanity check; firmware truth table (`hss.bin`, OpenSBI `fw_dynamic`, kernel image, or user BIOS); direct boot requires user-supplied DTB with `/cpus`, `/memory`, and `riscv,clint0`.
- **Dependencies:** OpenSBI generic `fw_dynamic`, U-Boot build outputs (`u-boot.bin`, `u-boot.dtb`), optional SD image and GEM NIC config.
- **Integration role:** Emulates a real SoC board with stricter DTB/firmware expectations than fully-generic `virt`.
- **Risks:** HSS path is explicitly broken (clock/memory-controller gaps; SD read failures); DTB mismatch with `-smp` or `-m` will break boot; console may appear silent if `stdout-path` doesn’t match `-serial` setup.
- **Study notes:** Treat HSS support as known-regression territory; prioritize OpenSBI+U-Boot direct-kernel workflows for reliable CI/emulation coverage.

### `sources/virtualization-containers/qemu/docs/system/riscv/mips.rst`
- **Purpose:** Brief note on MIPS-developed RISC-V support via `boston-aia` board and example Linux boot command.
- **Important symbols/configuration:** Machine `-M boston-aia`; CPU example `-cpu mips-p8700`; topology via `-smp x,cores=y,threads=z`; up to 64 harts; AIA PLIC/CLINT plus MIPS CPS/GCR/CPC blocks.
- **Dependencies:** `qemu-system-riscv64`, payload kernel (`fw_payload.bin`), rootfs image.
- **Integration role:** Specialized board profile bridging MIPS RISC-V CPU model/topology with AIA-capable platform emulation.
- **Risks:** Very sparse documentation; ambiguity in “boot code if no `-bios`” behavior; easy to misconfigure SMT/core counts without matching guest expectations.
- **Study notes:** Needs deeper cross-read with implementation docs/code to clarify boot ROM behavior and exact AIA interrupt model details.

### `sources/virtualization-containers/qemu/docs/system/riscv/shakti-c.rst`
- **Purpose:** Describes `shakti_c` machine and two boot paths: baremetal via `-bios` and OpenSBI test payload.
- **Important symbols/configuration:** Single C-class core; CLINT/PLIC/UART; machine boots via standard `-bios`; examples use `-nographic`.
- **Dependencies:** Shakti SDK artifacts (`loopback.shakti`) or prebuilt binaries, OpenSBI generic build with externally supplied `shakti.dtb`.
- **Integration role:** Minimal reference board for Shakti ecosystem bring-up and UART-focused baremetal validation.
- **Risks:** Instructions pin old OpenSBI tag (`v0.9`); reliance on external/precompiled binaries may reduce reproducibility; DTB provenance is external.
- **Study notes:** Good target for smoke tests (UART loopback); verify whether newer OpenSBI/device-tree combinations still boot without local patches.

### `sources/virtualization-containers/qemu/docs/system/riscv/sifive_u.rst`
- **Purpose:** Comprehensive operational guide for `sifive_u` covering Linux/VxWorks/U-Boot, DTB behavior, boot modes, and storage-image flows.
- **Important symbols/configuration:** Machine `-M sifive_u`; options `serial=`, `start-in-flash`, `msel=[6|11]`; supports 64-bit (E51+U54) and 32-bit variant (E31+U34); auto-generated DTB unless `-dtb`; real-hardware-compatible U-Boot flow expects `-smp 5 -m 8G`.
- **Dependencies:** OpenSBI `fw_dynamic`, U-Boot SPL/ITB, Linux/VxWorks kernels, `genimage` for SD/SPI images, optional tap networking.
- **Integration role:** High-fidelity board emulation for realistic multi-stage RISC-V bootflow testing (ZSBL -> SPL -> OpenSBI+U-Boot proper).
- **Risks:** Many paths are version-sensitive (“tested at time of writing”); DTB incompatibility can cause silent/early failures; incorrect serial/OTP handling causes MAC collisions in multi-VM subnet setups.
- **Study notes:** Separate “realistic boot-media flow” from “quick S-mode test flow” when designing tests; ensure memory/core counts match chosen boot strategy.

### `sources/virtualization-containers/qemu/docs/system/riscv/virt.rst`
- **Purpose:** Defines the generic `virt` machine, default device model, boot workflows, machine options, and common guest bring-up patterns.
- **Important symbols/configuration:** Up to 512 RV32GC/RV64GC cores; default hypervisor extension enabled; auto DTB generation; options include `aclint=`, `acpi=`, `aia=`, `aia-guests=`, `iommu-sys=`; pflash images must be exactly 32 MiB.
- **Dependencies:** OpenSBI (default BIOS path for S-mode payloads), Linux/U-Boot images, optional edk2 pflash images, optional swtpm for TPM, optional riscv-iommu devices.
- **Integration role:** Primary virtualization-first RISC-V platform in QEMU, used when hardware-specific quirks are not needed.
- **Risks:** User DTB must match `-smp`/`-m` and CLINT requirements; AIA behavior differs with TCG vs KVM/irqchip mode; outdated kernel patch references may mislead modern setups.
- **Study notes:** Strong baseline for regression suites; useful to isolate guest issues from board-specific emulation constraints seen on vendor boards.

### `sources/virtualization-containers/qemu/docs/system/riscv/xiangshan-kunminghu.rst`
- **Purpose:** Introduces `xiangshan-kunminghu` FPGA-prototype-compatible machine and its required boot packaging model.
- **Important symbols/configuration:** Up to 16 cores; CLINT + IMSIC + APLIC (AIA-style interrupt stack); boot via `-bios` using monolithic payload like `fw_payload.bin`.
- **Dependencies:** OpenSBI/platform firmware build that links firmware + kernel + FDT into one image.
- **Integration role:** Board model for XiangShan Kunminghu ecosystem, emphasizing FPGA-prototype parity and AIA-era interrupt architecture.
- **Risks:** Requires pre-linked single payload (less flexible than separate `-kernel`/`-dtb` workflows); sparse operational guidance beyond one command example.
- **Study notes:** Confirm expected payload layout/toolchain in XiangShan/OpenSBI build scripts before automation; validate SMP/AIA behavior under higher hart counts.

