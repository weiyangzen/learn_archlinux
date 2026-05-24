# Research: sources/virtualization-containers/qemu/include/hw/tricore/tricore_testdevice.h

Source group: `group-036425-0c0eb9461db7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/include/hw/tricore/tc27x_soc.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/tricore/tc27x_soc.h)

- **Purpose**: Declares the QOM SoC type and state layout for Infineon TC27x emulation.
- **Important symbols/configuration**:
  - `TYPE_TC27X_SOC`, `OBJECT_DECLARE_TYPE(...)`: registers/casts the SoC type.
  - `TC27XSoCCPUMemState`: per-CPU memory regions (`dspr`, `pspr`, caches/tags).
  - `TC27XSoCFlashMemState`: flash/ROM/LMU/EMEM region groupings (`*_c` and `*_u` variants).
  - `TC27XSoCState`: device instance state (`SysBusDevice` parent, one `TriCoreCPU cpu`, per-core memory structs, flash memory struct, plus `dsprX/psprX`).
  - `MemmapEntry { base, size }` and enum `TC27XD_*`: index contract for SoC memory map tables.
  - `TC27XSoCClass`: class metadata (`name`, `cpu_type`, `memmap`, `num_cpus`).
- **Dependencies**: `hw/core/sysbus.h`, `target/tricore/cpu.h`, `qom/object.h` (and transitive `MemoryRegion`, `hwaddr`, QOM base types).
- **Integration role**: Core interface between TriCore machine/board code and SoC implementation; other files use these declarations to instantiate and map TC27x components.
- **Risks**:
  - Enum order is a hard ABI-like index contract for `memmap`; reorder/mismatch can break mapping silently.
  - `TC27XSoCState` has fixed `cpu0mem/cpu1mem/cpu2mem` while class has runtime `num_cpus`; implementation must keep this consistent.
  - Naming pairs (`*_c` vs `*_u`) depend on consistent semantic handling in source files.
- **Study notes**: Verify how `memmap` is defined/consumed in the corresponding `.c` and whether `num_cpus` is constrained to available embedded state.

## [sources/virtualization-containers/qemu/include/hw/tricore/triboard.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/tricore/triboard.h)

- **Purpose**: Declares the TriBoard machine type and its class/state wrappers around the TC27x SoC.
- **Important symbols/configuration**:
  - `TYPE_TRIBOARD_MACHINE`, `DECLARE_OBJ_CHECKERS(...)`: machine QOM type plumbing.
  - `TriBoardMachineState`: embeds `MachineState` + `TC27XSoCState tc27x_soc`.
  - `TriBoardMachineClass`: machine metadata (`name`, `desc`, `soc_name`).
- **Dependencies**: Board/system/QOM headers plus `hw/tricore/tc27x_soc.h`.
- **Integration role**: Bridge layer that binds QEMU machine model lifecycle to the TriCore TC27x SoC instance.
- **Risks**:
  - No include guard is visible in this header; repeated inclusion safety depends on external include discipline.
  - Full embedding of `TC27XSoCState` tightly couples machine and SoC state layout.
- **Study notes**: Check machine registration/init in implementation to see how `soc_name` selects/configures variants.

## [sources/virtualization-containers/qemu/include/hw/tricore/tricore.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/tricore/tricore.h)

- **Purpose**: Minimal shared TriCore boot-info declaration.
- **Important symbols/configuration**:
  - `struct tricore_boot_info { uint64_t ram_size; const char *kernel_filename; }`.
- **Dependencies**: `system/memory.h` (likely for shared memory/type context).
- **Integration role**: Lightweight contract for passing RAM size and kernel path into TriCore boot/setup logic.
- **Risks**:
  - Very small interface; any future boot parameters require struct extension and coordinated updates.
  - `kernel_filename` lifetime/ownership must be handled correctly by caller/callee.
- **Study notes**: Locate all `tricore_boot_info` users to confirm where boot loading and memory sizing are finalized.

## [sources/virtualization-containers/qemu/include/hw/tricore/tricore_testdevice.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/tricore/tricore_testdevice.h)

- **Purpose**: Declares a simple SysBus-backed TriCore test device type.
- **Important symbols/configuration**:
  - `TYPE_TRICORE_TESTDEVICE`, `TRICORE_TESTDEVICE(obj)` cast/check macro.
  - `TriCoreTestDeviceState`: `SysBusDevice parent_obj` + `MemoryRegion iomem`.
- **Dependencies**: `hw/core/sysbus.h`.
- **Integration role**: Test scaffolding device for MMIO/system-bus validation in TriCore environments.
- **Risks**:
  - Header exposes only region container, not IRQ/callback details; behavior depends entirely on implementation file.
  - Uses legacy `OBJECT_CHECK` macro style; consistency with newer QOM declaration patterns should be monitored.
- **Study notes**: Inspect device realize/MMIO ops in its `.c` file and where tests or machine code instantiate it.

