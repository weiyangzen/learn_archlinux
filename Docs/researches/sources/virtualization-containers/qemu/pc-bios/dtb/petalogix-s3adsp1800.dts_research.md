# Research: sources/virtualization-containers/qemu/pc-bios/dtb/petalogix-s3adsp1800.dts

Source group: `group-036546-78dce48dbc49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/dtb/bamboo.dtb`
- **Purpose**: Compiled DTB blob for the AMCC Bamboo (PowerPC 440EP) machine used by QEMU firmware/boot flows.
- **Important symbols/config**: Encodes `model/compatible=amcc,bamboo`, `cpu@0` (`PowerPC,440EP`), `UIC` interrupt controller, PLB/OPB buses, UART/I2C/ZMII, PCI bridge, and `chosen/linux,stdout-path`.
- **Dependencies**: Consumed by firmware/kernel DT parsers; generated from `bamboo.dts` via `dtc`.
- **Integration role**: Runtime hardware description artifact installed under QEMU `dtb/` data dir.
- **Risks**: Binary-only editing is error-prone; numeric cells are opaque in raw dump; drift risk if `.dts` changes without regeneration.
- **Study notes**: Use `.dts` as source of truth; use `dtc -I dtb -O dts` for diff-friendly inspection.

### `sources/virtualization-containers/qemu/pc-bios/dtb/bamboo.dts`
- **Purpose**: Source DTS for AMCC Bamboo board topology.
- **Important symbols/config**: `UIC0`, `SDR0`, `CPR0`, `plb/opb` hierarchy, `UART0/1`, `IIC0/1`, `EBC0`, `PCI0`, `chosen` stdout on `serial@ef600300`.
- **Dependencies**: Linux/QEMU PowerPC 44x bindings (`ibm,*`, `ns16550`, etc.); compiled by `dtc`.
- **Integration role**: Defines static peripherals and IRQ/range mappings used when booting guests emulating this board.
- **Risks**: Hard-coded clocks/speeds and interrupt lines can cause subtle boot/device failures if QEMU model changes; comments indicate nonstandard ERPN behavior.
- **Study notes**: Track bus address translation (`ranges`) and PCI `interrupt-map` first; that controls most bring-up issues.

### `sources/virtualization-containers/qemu/pc-bios/dtb/canyonlands.dtb`
- **Purpose**: Compiled DTB for AMCC Canyonlands (PowerPC 460EX).
- **Important symbols/config**: Includes multi-UIC cascade, L2 cache node, MAL/EMAC/RGMII/TAH stack, USB/EHCI/OHCI/OTG, SATA+DMA, PCIX/PCIE/MSI, flash/NAND partitions.
- **Dependencies**: Built from `canyonlands.dts`; consumed by boot firmware/kernel.
- **Integration role**: Full runtime board description for a complex 460EX platform in QEMU.
- **Risks**: Dense interrupt-map/dma-ranges and multi-root PCI* topology are brittle; binary inspection obscures intent.
- **Study notes**: Validate against `.dts` for cascaded interrupts and PCIe legacy IRQ swizzle logic.

### `sources/virtualization-containers/qemu/pc-bios/dtb/canyonlands.dts`
- **Purpose**: Detailed DTS for Canyonlands/460EX board.
- **Important symbols/config**: `UIC0..UIC3` cascade, `CPM0/L2C0`, crypto/RNG, MAL + dual EMAC, USB OTG interrupt-map, AHB DMA + SATA DMA linkage, NOR/NAND partition tables, PCIX + 2xPCIE + MSI controller.
- **Dependencies**: Relies on U-Boot patching (`clock-frequency`, `memory`, MAC addresses, some ranges); Linux PPC4xx bindings.
- **Integration role**: Canonical hardware graph for guest boot and driver probing.
- **Risks**: Many runtime-filled fields mean behavior depends on firmware cooperation; typo-preservation (`check-execption`) is intentional compatibility debt; complex IRQ parentage can regress easily.
- **Study notes**: Separate static DT facts from U-Boot-populated fields when debugging boot issues.

### `sources/virtualization-containers/qemu/pc-bios/dtb/meson.build`
- **Purpose**: Build/install orchestration for DTB artifacts.
- **Important symbols/config**: `dtbs` list, optional `dtc` discovery, per-file `custom_target` compile (`-I dts -O dtb`), fallback `install_data(dtbs)` when `dtc` missing.
- **Dependencies**: Meson, `dtc`, QEMU build variables (`have_system`, `qemu_datadir`, `install_blobs`).
- **Integration role**: Ensures DTBs are either regenerated from DTS or shipped as prebuilt blobs.
- **Risks**: If `dtc` absent, stale prebuilt `.dtb` may diverge from `.dts`; only listed DTBs are handled.
- **Study notes**: This file is the synchronization gate between source DTS edits and installed runtime blobs.

### `sources/virtualization-containers/qemu/pc-bios/dtb/pegasos1.dtb`
- **Purpose**: Compiled DTB for QEMU Pegasos1 CHRP PowerPC machine.
- **Important symbols/config**: CHRP root metadata, partial CPU/memory placeholders, single PCI host with ISA bridge and legacy devices (serial/8042/rtc/timer/fdc/lpt).
- **Dependencies**: Generated from `pegasos1.dts`, with additional runtime fill-in by board code.
- **Integration role**: Baseline firmware-visible tree for Pegasos1 emulation.
- **Risks**: Partial tree by design; missing runtime augmentation can break OS expectations.
- **Study notes**: Prefer DTS/comments to understand what board code is expected to inject.

### `sources/virtualization-containers/qemu/pc-bios/dtb/pegasos1.dts`
- **Purpose**: Partial DTS template for Pegasos1.
- **Important symbols/config**: CHRP identity fields, `openprom`, empty `chosen`, placeholder memory, PCI host at `0x80000000`, ISA southbridge device IDs, legacy ISA children.
- **Dependencies**: QEMU Pegasos1 board code to populate missing values (CPU/memory/possibly bus data).
- **Integration role**: Static scaffold that board code extends into final runtime DT.
- **Risks**: Nonstandard quirks preserved (swapped subsystem IDs); several `clock-frequency = <0>` placeholders and empty strings may confuse strict consumers.
- **Study notes**: Treat as compatibility-focused minimum DT, not full physical board spec.

### `sources/virtualization-containers/qemu/pc-bios/dtb/pegasos2.dtb`
- **Purpose**: Compiled DTB for QEMU Pegasos2 CHRP machine.
- **Important symbols/config**: Adds RTAS function token table, dual PCI host bridges (`pci@80000000` and `pci@c0000000`), ISA legacy subtree with PNP compatibles.
- **Dependencies**: Built from `pegasos2.dts`, then potentially patched by board code.
- **Integration role**: Runtime firmware/kernel contract for Pegasos2 guest boot.
- **Risks**: RTAS token naming must match firmware behavior (including misspelling); binary drift risk if DTS changes.
- **Study notes**: Verify RTAS/property names exactly; OS compatibility can depend on legacy quirks.

### `sources/virtualization-containers/qemu/pc-bios/dtb/pegasos2.dts`
- **Purpose**: Partial DTS for Pegasos2 with RTAS and two PCI domains.
- **Important symbols/config**: CHRP metadata, `rtas` node with explicit token mapping, ISA bridge with PNP-compatible legacy devices, second PCI bridge block.
- **Dependencies**: QEMU board code fills remaining dynamic details; relies on CHRP/RTAS-aware guests.
- **Integration role**: More feature-complete template than Pegasos1, especially for firmware-call interfaces.
- **Risks**: Intentional typo `check-execption` must remain for compatibility; incorrect token values or bridge ranges can break boot services.
- **Study notes**: RTAS table is the key differentiator versus Pegasos1.

### `sources/virtualization-containers/qemu/pc-bios/dtb/petalogix-ml605.dtb`
- **Purpose**: Compiled DTB for Xilinx/PetaLogix MicroBlaze ML605 platform.
- **Important symbols/config**: Large vendor-parameterized CPU and AXI fabric description; AXI Ethernet+DMA+MDIO PHY, UART16550, timer, INTC, CFI flash partitions.
- **Dependencies**: Derived from `petalogix-ml605.dts`; consumed by MicroBlaze Linux boot.
- **Integration role**: Shipping hardware description for MicroBlaze guest/system boots.
- **Risks**: Huge vendor property surface (`xlnx,*`) increases mismatch risk with driver expectations; binary diffs are hard to audit.
- **Study notes**: Cross-check phandles and interrupt links in DTS when diagnosing peripheral probe failures.

### `sources/virtualization-containers/qemu/pc-bios/dtb/petalogix-ml605.dts`
- **Purpose**: DTS for ML605 MicroBlaze reference system.
- **Important symbols/config**: `cpu@0` with extensive `xlnx,*` capabilities, AXI interconnect, `axi-ethernet` linked to `axi_dma`, MDIO `phy@7`, UART16550 console, AXI timer/intc, large CFI flash timing config + partitions.
- **Dependencies**: Xilinx driver bindings (`xlnx,*`), generic bindings (`ns16550a`, `cfi-flash`, `marvell,88e1111`).
- **Integration role**: Encodes generated hardware design details likely exported from Xilinx tooling into QEMU payloads.
- **Risks**: Many tool-generated timing/config fields are fragile if hand-edited; stale MAC address/defaults can leak into tests.
- **Study notes**: Prioritize functional nodes (`interrupt-parent`, `reg`, `compatible`, phandles) over exhaustive timing fields during review.

### `sources/virtualization-containers/qemu/pc-bios/dtb/petalogix-s3adsp1800.dtb`
- **Purpose**: Compiled DTB for MicroBlaze Spartan-3A DSP 1800 style platform.
- **Important symbols/config**: PLB bus with EthernetLite, MCH EMC flash, GPIO, UARTLite, MDM debug, interrupt controller, timer; many `xlnx,*` CPU/peripheral properties.
- **Dependencies**: Generated from `petalogix-s3adsp1800.dts`.
- **Integration role**: Runtime board description artifact for MicroBlaze emulation/boot.
- **Risks**: Binary format conceals phandle and IRQ semantics; generated-property volume makes regressions hard to spot manually.
- **Study notes**: Use source DTS for meaningful analysis; DTB best treated as build output.

### `sources/virtualization-containers/qemu/pc-bios/dtb/petalogix-s3adsp1800.dts`
- **Purpose**: DTS for a MicroBlaze/PLB design labeled `testing`.
- **Important symbols/config**: MicroBlaze 7.10d CPU traits, PLB simple-bus, EthernetLite NIC, EMC flash controller, GPIO, UARTLite console (`ttyUL0`), MDM debug block, XPS INTC and timer.
- **Dependencies**: Xilinx legacy IP bindings (`xlnx,xps-*`), Linux MicroBlaze support.
- **Integration role**: Provides legacy softcore SoC topology for QEMU firmware/kernel probing.
- **Risks**: Uses numeric `interrupt-parent` phandle (`<0x01>`) plus `linux,phandle`; brittle if node ordering/labels change; many legacy properties may be obsolete for newer kernels.
- **Study notes**: This tree is a good contrast with ML605: older PLB/XPS stack vs newer AXI-heavy stack.

