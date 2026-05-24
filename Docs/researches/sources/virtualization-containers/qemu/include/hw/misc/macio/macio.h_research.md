# Research: sources/virtualization-containers/qemu/include/hw/misc/macio/macio.h

Source group: `group-036401-02d297eb7223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/include/hw/misc/macio/cuda.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/misc/macio/cuda.h)
- **Purpose:** Declares the PowerMac CUDA microcontroller device model interface/state for QEMU MacIO.
- **Important symbols/configuration:** `CUDA_*` command byte constants; `TYPE_MOS6522_CUDA` and `TYPE_CUDA`; `MOS6522CUDAState` (VIA wrapper); `CUDAState` with MMIO (`mem`), ADB bus, IRQ, protocol buffers, timer-frequency bookkeeping, and SR interrupt delay fields.
- **Dependencies:** `adb.h` (ADB bus), `mos6522.h` (VIA core), `qom/object.h` (QOM typing), plus `SysBusDevice`, `MemoryRegion`, `QEMUTimer`, `qemu_irq` via included headers.
- **Integration role:** Embedded by MacIO parent state (see `macio.h`) as one of the legacy Apple management/IO controllers; bridges ADB traffic and interrupt signaling into the machine IRQ fabric.
- **Risks:** Fixed-size buffers (`data_in[128]`, `data_out[16]`) require strict index bounds discipline; explicit MacOS 9 race workaround (`sr_delay_ns`) indicates timing-sensitive behavior that can regress easily.
- **Study notes:** Trace command decode/packet flow and SR interrupt timing in the implementation (`hw/misc/macio/cuda.c`) before modifying protocol/state logic.

### [sources/virtualization-containers/qemu/include/hw/misc/macio/gpio.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/misc/macio/gpio.h)
- **Purpose:** Declares NewWorld MacIO GPIO emulation state and public GPIO setter API.
- **Important symbols/configuration:** `TYPE_MACIO_GPIO`; `MacIOGPIOState` contains MMIO region, external IRQ lines (`gpio_extirqs[10]`), cached levels (`gpio_levels[8]`), and register storage (`gpio_regs[36]`).
- **Dependencies:** `sysbus.h`/QOM for device model plumbing; `openpic.h` likely for NewWorld interrupt integration context.
- **Integration role:** Used by NewWorld MacIO and PMU paths to model board GPIO lines and route selected GPIO events to interrupt inputs.
- **Risks:** `gpio_regs[36] /* XXX Check count */` flags potential incomplete/fragile register sizing; any mismatch can cause out-of-bounds or missing-register behavior.
- **Study notes:** Confirm register map/line count against actual NewWorld hardware docs and implementation (`hw/misc/macio/gpio.c`).

### [sources/virtualization-containers/qemu/include/hw/misc/macio/macio.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/misc/macio/macio.h)
- **Purpose:** Top-level MacIO subsystem declarations for OldWorld/NewWorld PowerMac machines, including bus, IDE, interrupt constants, and composed child devices.
- **Important symbols/configuration:** OldWorld/NewWorld IRQ macros (`*_CUDA_IRQ`, `*_PMU_IRQ`, `*_IDE*_IRQ`, etc.); QOM types `TYPE_MACIO_BUS`, `TYPE_MACIO_IDE`, `TYPE_MACIO`, `TYPE_OLDWORLD_MACIO`, `TYPE_NEWWORLD_MACIO`; `MACIOIDEState` with IDE bus/DMA/IRQ/timing fields; helper APIs `macio_ide_init_drives()` and `macio_ide_register_dma()`.
- **Dependencies:** Pulls in ESCC, PCI device model, IDE bus, PIC variants (`heathrow_pic`, `openpic`), CUDA/PMU/GPIO, NVRAM, DBDMA.
- **Integration role:** Central composition point binding MacIO child functions into a PCI device; splits machine-specific composition between OldWorld (`HeathrowState`, NVRAM) and NewWorld (`OpenPICState`, GPIO, optional PMU/ADB).
- **Risks:** Shared IRQ ID for NewWorld CUDA/PMU (`0x19`) requires correct `has_pmu`/device wiring decisions; `void *dbdma` in IDE state is weakly typed and easy to misuse.
- **Study notes:** Review realization/reset code in `hw/misc/macio/macio.c` to map these structs/macros to actual MMIO layout and IRQ routing.

### [sources/virtualization-containers/qemu/include/hw/misc/macio/pmu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/misc/macio/pmu.h)
- **Purpose:** Declares PMU protocol constants/state for PowerBook/NewWorld power-management microcontroller emulation.
- **Important symbols/configuration:** Large command/bitfield set (`PMU_*`), PMU model enums, power-event enums, I2C mode/status constants, protocol state enum `PMUCmdState`, and opcode length table `pmu_data_len[256][2]` (tx/rx length contract per opcode).
- **Dependencies:** ADB (`adb.h`), VIA core (`mos6522.h`), GPIO (`gpio.h`), QOM typing.
- **Integration role:** `PMUState` combines low-level command FSM, interrupt/event bits, optional ADB handling, RTC tick timer, and optional GPIO linkage; instantiated as `TYPE_VIA_PMU` in MacIO NewWorld paths.
- **Risks:** Variable-length command handling (`-1` entries) plus fixed 128-byte command/response buffers is a common boundary-risk area; comments with `???` mark uncertain legacy behavior; static table in header creates per-TU copies.
- **Study notes:** Validate command parser length checks against `pmu_data_len`, then inspect timer/interrupt generation and GPIO side effects in `hw/misc/macio/pmu.c` for race/compatibility edge cases.

