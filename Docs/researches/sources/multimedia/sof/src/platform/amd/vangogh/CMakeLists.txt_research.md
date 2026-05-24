# Research: sources/multimedia/sof/src/platform/amd/vangogh/CMakeLists.txt

Source group: `group-025958-0a997c9b360a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/vangogh/CMakeLists.txt`
- **Purpose**: Registers the AMD Vangogh platform sources into the SOF build.
- **Important symbols/config**:
  - `add_subdirectory(lib)`: pulls in platform-local library components.
  - `add_local_sources(sof platform.c)`: adds `platform.c` to the `sof` target.
- **Dependencies**: Relies on SOF’s CMake helper macros (`add_local_sources`) and the `lib/` subdir CMake structure.
- **Integration role**: Minimal build glue for this platform; without it, `platform.c` initialization/boot hooks would not be linked.
- **Risks**: Very low complexity; main risk is silent build omission if macro behavior or directory layout changes.
- **Study notes**: Useful entry point for tracing where Vangogh platform code enters the global firmware target.

---

### `sources/multimedia/sof/src/platform/amd/vangogh/platform.c`
- **Purpose**: Implements Vangogh platform bring-up, scheduler/timer/domain setup, IPC readiness signaling, and boot-complete interrupt signaling to host.
- **Important symbols/config**:
  - `ready` (`.fw_ready` section): firmware-ready IPC payload with version/ABI metadata.
  - `xsram_window`: exported IPC window map (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`), `NUM_ACP_WINDOWS = 6`.
  - `timer` (`TIMER0`, `IRQ_NUM_TIMER0`): shared platform/system timer anchor.
  - `platform_init(struct sof *sof)`:
    - init order: interrupts → clocks → EDF scheduler → LL scheduler domains → timer start → scheduler agent (`sa_init(..., 200000)`) → CPU max freq → ACP DMA init → DMA LL domain → IPC init → DAI init → optional trace DMA init.
  - `platform_boot_complete(uint32_t boot_message)`:
    - writes `ready` + window metadata to mailbox, toggles ACP scratch/interrupt registers, then lowers CPU to default clock.
- **Dependencies**:
  - SOF core subsystems: scheduler, mailbox, IPC, DAI, DMA, clocks, heap tracing.
  - AMD ACP register definitions/types from `platform/chip_offset_byte.h` and ACP DMA driver.
- **Integration role**: Central platform lifecycle implementation expected by SOF core (`platform_init`, `platform_boot_complete`, interrupt wait/context hooks).
- **Risks**:
  - Hardcoded values: `sa_init(..., 200000)`, trace destination `0x03800000`, trace size `65536`.
  - Assumes `sof->dma_info`, `sof->dmat`, and mailbox layout are valid when used.
  - `platform_boot_complete` ignores `boot_message` parameter (possible future extension gap).
  - Direct MMIO writes/order are sensitive; sequencing bugs could break host handshakes.
- **Study notes**:
  - Verify ACP register semantics for `ACP_SW_INTR_TRIG` and scratch signaling.
  - Cross-check mailbox offsets/sizes against platform memory headers and linker script mappings.
  - Compare trace path with other AMD platforms for consistency and configurability.

---

### `sources/multimedia/sof/src/platform/amd/vangogh/vangogh.x.in`
- **Purpose**: Preprocessed Xtensa linker script defining Vangogh firmware memory map, segment placement, program headers, heaps/stacks, vectors, and metadata sections.
- **Important symbols/config**:
  - `MEMORY` regions for reset/interrupt vectors, IRAM text, SDRAM, dedicated heaps, stack, UUID/log/metadata note segments.
  - `ENTRY(_ResetVector)` and Xtensa cache attribute symbols (`_memmap_cacheattr_*`).
  - Section placement for vectors, `.text/.rodata/.data/.bss`, `.fw_ready`, `.sof_stack`, heap NOLOAD sections, and `.fw_metadata`.
  - `EXTERN(ext_man_fw_ver)` and `_EXT_MAN_ALIGN_ = 16` tie into external manifest metadata alignment.
- **Dependencies**:
  - Preprocessor constants from `<sof/lib/memory.h>` and `<xtensa/config/core-isa.h>`.
  - Build-generated/ABI constants: heap sizes, base addresses, mailbox/manifest-related ELF regions.
- **Integration role**: Governs final firmware image layout required by boot/runtime/IPC contracts; critical for startup vectors and memory safety.
- **Risks**:
  - A few mappings look suspicious:
    - `.NMIExceptionVector.*` routed to `vector_int5_*_phdr` instead of `vector_int7_*_phdr`.
    - `sof_iram_text_start` length expression appears unusual (`IRAM_BASE + (...)`) and merits validation.
  - Tight coupling to many macros means small config drift can cause overlap or link-time/runtime faults.
  - Manual arithmetic in `sof_sdram1`/stack-heaps can underflow/overlap if any size macro changes.
- **Study notes**:
  - Run/inspect linker map to confirm no region overlap and expected section residency.
  - Audit PHDR-to-section pairing for all vector levels.
  - Trace `.fw_ready` and `.fw_metadata` consumers to verify host parser expectations.

