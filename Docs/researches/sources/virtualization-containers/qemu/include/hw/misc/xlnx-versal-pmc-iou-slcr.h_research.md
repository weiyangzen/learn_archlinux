# Research: sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-pmc-iou-slcr.h

Source group: `group-036400-3da46db4562a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/misc/unimp.h`
- **Purpose:** Declares a generic “unimplemented-device” SysBus MMIO stub used to catch accesses and log them (`LOG_UNIMP`) instead of modeling full hardware.
- **Important symbols/config:** `TYPE_UNIMPLEMENTED_DEVICE`, `UnimplementedDeviceState` (`iomem`, `name`, `size`, `offset_fmt_width`), inline helper `create_unimplemented_device(name, base, size)`.
- **Dependencies:** QOM/QDev (`qdev_new`, properties), SysBus mapping, `error_fatal`.
- **Integration role:** Board code can quickly reserve address ranges and overlay real devices later via `sysbus_mmio_map_overlap(..., -1000)`.
- **Risks:** Can hide missing device models if logs are ignored; overlap priority behavior is subtle.
- **Study notes:** Track callsites of `create_unimplemented_device` to identify platform gaps and fallback MMIO regions.

## `sources/virtualization-containers/qemu/include/hw/misc/virt_ctrl.h`
- **Purpose:** Minimal state declaration for a `virt-ctrl` system controller device.
- **Important symbols/config:** `TYPE_VIRT_CTRL`, `VirtCtrlState` with `iomem`, `irq`, `irq_enabled`.
- **Dependencies:** SysBus base class and IRQ wiring.
- **Integration role:** Likely a simple MMIO interrupt-control block in “virt” machines.
- **Risks:** Header alone does not define register semantics; `irq_enabled` policy must match implementation.
- **Study notes:** Pair with corresponding `.c` for register map and IRQ assertion/clear rules.

## `sources/virtualization-containers/qemu/include/hw/misc/vmcoreinfo.h`
- **Purpose:** Defines `vmcoreinfo` device state used to expose crash-dump metadata through fw_cfg.
- **Important symbols/config:** `TYPE_VMCOREINFO`, `VMCoreInfoState` (`has_vmcoreinfo`, `FWCfgVMCoreInfo vmcoreinfo`), `vmcoreinfo_find()`.
- **Dependencies:** QOM object lookup, `standard-headers/linux/qemu_fw_cfg.h`.
- **Integration role:** Enables kernel/kdump consumers to retrieve VM core information.
- **Risks:** `vmcoreinfo_find()` assumes singleton semantics; multiple instances create ambiguity.
- **Study notes:** Verify how and when `has_vmcoreinfo` is set and how fw_cfg entry lifecycle is managed.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-cfi-if.h`
- **Purpose:** Defines a QOM interface (`xlnx-cfi-if`) for Xilinx configuration-frame packet transfer between blocks.
- **Important symbols/config:** Packet type enums (`PACKET_TYPE_CFU`, `PACKET_TYPE_CFRAME`), register-address enums (`CFRAME_FAR`, etc.), `XlnxCfiPacket`, class callback `cfi_transfer_packet`.
- **Dependencies:** QOM interface framework, shared help-text infra.
- **Integration role:** Contract layer between CFU/CFRAME-related devices without hard compile-time coupling to concrete types.
- **Risks:** Interface is permissive (raw packet struct); producer/consumer must agree on packet interpretation and ordering.
- **Study notes:** Audit all implementers of `cfi_transfer_packet` for consistent handling of `reg_addr` and data width.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-cframe-reg.h`
- **Purpose:** Register-level model declaration for Versal Configuration Frame Control (CFRAME) plus broadcast companion block.
- **Important symbols/config:** Large `REG32/FIELD` map, `CFRAME_REG_R_MAX`, frame sizing constants (`FRAME_NUM_QWORDS`, `FRAME_NUM_WORDS`), `XlnxVersalCFrameReg`/`XlnxVersalCFrameBcastReg`, 128-bit `wfifo`, `cframes` tree, `new_f_data` FIFO, CFI linkage (`cfu_fdro`, `cframe[15]`).
- **Dependencies:** SysBus, QEMU register framework, `xlnx-cfi-if`, `xlnx-versal-cfu.h`, `fifo32`.
- **Integration role:** Central stateful endpoint for configuration frame writes/reads, error/interrupt reporting, and packet flow with CFU.
- **Risks:** High complexity in multiword (128-bit) sequencing, FIFO under/overflow, and interrupt-mask correctness; easy to diverge from silicon behavior.
- **Study notes:** Focus on command path (`FAR/FDRI/CMD/FRCNT`), error ISR/IMR interactions, and broadcast-vs-direct routing semantics.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-cfu.h`
- **Purpose:** Declarations for Versal CFU subdevices: APB control, FDRO, and SFR paths.
- **Important symbols/config:** Extensive CFU register map (`CFU_ISR/IMR/CTL/STATUS/...`), `R_MAX`, stream/wfifo sizing (`NUM_STREAM`, `WFIFO_SZ`), structs `XlnxVersalCFUAPB`, `XlnxVersalCFUFDRO`, `XlnxVersalCFUSFR`, helper `update_wfifo(...)`.
- **Dependencies:** SysBus, register framework, CFI interface, FIFO32.
- **Integration role:** Drives configuration-stream control plane, dispatches data toward CFRAME endpoints, exposes status/interrupt model.
- **Risks:** `update_wfifo` sequencing is critical; misaligned writes or wrong index math can corrupt packetization; many status bits imply high regression surface.
- **Study notes:** Validate handshake between APB stream writes, `wfifo` completion, and downstream CFI packet generation.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-crl.h`
- **Purpose:** Clock/reset controller models for Versal and Versal2 with shared base class abstraction.
- **Important symbols/config:** Type triad (`*_CRL_BASE`, `*_CRL`, `*_CRL2`), very large register maps (PLL, clock mux/divider, peripheral resets), maxima (`CRL_R_MAX`, `VERSAL2_CRL_R_MAX`), class callback `decode_periph_rst(...)`, version selector `xlnx_versal_crl_class_name(ver)`.
- **Dependencies:** SysBus/register framework, ARM CPU QOM, `xlnx-versal-version.h`.
- **Integration role:** System-wide clock/reset authority; couples register writes to reset propagation across many devices (`rpu`, `adma`, `usb`, `can`, etc.).
- **Risks:** Reset decode mistakes can silently break boot flows; maintaining two SoC generations in one header raises drift risk.
- **Study notes:** Trace `decode_periph_rst` implementations and ensure version-specific reset bits map to correct `DeviceState` arrays.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-pmc-iou-slcr.h`
- **Purpose:** Model declaration for Versal PMC IOU SLCR control/status block.
- **Important symbols/config:** `TYPE_XILINX_VERSAL_PMC_IOU_SLCR`, register-space bound `XILINX_VERSAL_PMC_IOU_SLCR_R_MAX`, IRQ outputs (`irq_parity_imr`, `irq_imr`), named mux GPIO outputs (`sd-emmc-sel[]`, `qspi-ospi-mux-sel`, `ospi-mux-sel`).
- **Dependencies:** SysBus and register framework.
- **Integration role:** Controls peripheral mode/muxing and surfaces parity/device interrupts to platform wiring.
- **Risks:** GPIO semantic inversion mistakes (0/1 mode meanings) can misroute storage/flash paths.
- **Study notes:** Cross-check named GPIO contracts with board wiring and downstream device expectations.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-trng.h`
- **Purpose:** Non-cryptographic TRNG model state for Versal.
- **Important symbols/config:** `TYPE_XLNX_VERSAL_TRNG`, `XlnxVersalTRng` fields for PRNG object/state (`GRand *prng`, seeds/counters), fault injection (`forced_faults`, `forced_prng_seed/count`, `tst_seed`), register arrays.
- **Dependencies:** SysBus, IRQ, register framework, GLib random (`GRand`).
- **Integration role:** Supplies pseudo-random output and status/interrupt behavior for software expecting TRNG registers.
- **Risks:** Explicitly non-crypto strength; unsafe if used by tests assuming true entropy or security properties.
- **Study notes:** Inspect implementation paths for reseed policy (`rand_reseed`) and deterministic-test controls.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-versal-xramc.h`
- **Purpose:** Xilinx Versal XRAM controller model declaration with ECC/error reporting registers.
- **Important symbols/config:** `TYPE_XLNX_XRAM_CTRL`, rich ECC/fault registers (`XRAM_ECC_CNTL`, CE/UE fault addresses/data/syndromes, FI controls), `XRAM_CTRL_R_MAX`, config (`size`, `encoded_size`), `MemoryRegion ram`.
- **Dependencies:** SysBus/register framework.
- **Integration role:** Exposes scratch RAM behavior plus ECC management/error interrupt to firmware.
- **Risks:** ECC syndrome/fault-injection behavior is easy to model incorrectly; size encoding must match hardware expectations.
- **Study notes:** Validate `cfg.encoded_size` derivation and error interrupt mask/set/clear behavior.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-zynqmp-apu-ctrl.h`
- **Purpose:** APU control block model for ZynqMP, including boot vectors, power, and snoop/ACE control.
- **Important symbols/config:** `TYPE_XLNX_ZYNQMP_APU_CTRL`, RVBAR registers per core, power req/stat fields, per-core arrays (`cpus[4]`, `wfi_out[4]`, `cpu_power_status[4]`), `cpu_pwrdwn_req`, `cpu_in_wfi`.
- **Dependencies:** SysBus/register framework, ARM CPU QOM.
- **Integration role:** Bridges MMIO control to CPU cluster state and PMU/interrupt-facing signals.
- **Risks:** CPU index/order mismatches and RVBAR bitfield handling can break secondary-core bring-up.
- **Study notes:** Correlate register writes to CPU reset/power transitions and WFI signaling behavior.

## `sources/virtualization-containers/qemu/include/hw/misc/xlnx-zynqmp-crf.h`
- **Purpose:** ZynqMP CRF (FPD clock/reset) model declaration.
- **Important symbols/config:** PLL and clock-control maps (`APLL/DPLL/VPLL`, divisors/srcsel), reset domains (`RST_FPD_TOP`, `RST_FPD_APU`, `RST_DDR_SS`), `CRF_R_MAX`, device state with IRQ and MMIO region.
- **Dependencies:** SysBus/register framework.
- **Integration role:** Governs FPD clock tree and reset signaling for APU/GPU/PCIe/DDR-related subsystems.
- **Risks:** Incorrect reset bit semantics or clock divisor defaults can cause boot-time hangs or timing-sensitive guest failures.
- **Study notes:** Compare reset bit effects against connected device models and verify interrupt (`ADDR_DECODE_ERR`) handling path.

