# Research: sources/multimedia/sof/src/platform/imx8/CMakeLists.txt

Source group: `group-025965-678d11d03b4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/imx8/CMakeLists.txt`

- **Purpose:** Minimal platform build hook for i.MX8; brings in platform-specific library code and registers the platform source unit.
- **Important symbols/configuration:**
  - `add_subdirectory(lib)`: includes `imx8/lib` in the build graph.
  - `add_local_sources(sof platform.c)`: adds `platform.c` to the `sof` target’s local source set.
- **Dependencies:** Relies on SOF’s CMake helper macros (`add_local_sources`) and the existence of `lib/` subtree.
- **Integration role:** Entry point for platform-specific compilation under `src/platform/imx8`; if this file is wrong, the platform code may silently not compile/link.
- **Risks:**
  - Very thin file means correctness depends on external macro behavior and directory layout.
  - Missing/renamed `platform.c` or `lib` directory would break platform integration.
- **Study notes:** Trace where `add_local_sources` is defined to understand how platform sources are merged into global firmware targets.

## `sources/multimedia/sof/src/platform/imx8/imx8.x.in`

- **Purpose:** Xtensa linker script template (preprocessed by CPP) defining i.MX8 firmware memory map, program headers, section placement, and exported linker symbols.
- **Important symbols/configuration:**
  - `MEMORY` regions for vectors, IRAM text, SDRAM code/data, heaps, stack, and metadata note segments.
  - `PHDRS` mapping of sections to `PT_LOAD` and metadata to `PT_NOTE`.
  - `ENTRY(_ResetVector)` sets boot entry.
  - Cache attribute symbols (`_memmap_cacheattr_*`) with i.MX8-specific reset profile (`_memmap_cacheattr_imx8_wt_allvalid`).
  - Special sections:
    - Vector sections (`.ResetVector.*`, `.Level*InterruptVector.*`, exception vectors).
    - Runtime sections (`.iram.text`, `.text`, `.rodata`, `.data`, `.bss`).
    - Heaps and stack as `NOLOAD` with alignment rules.
    - `.fw_ready`, `.fw_metadata`, `.static_uuid_entries`, `.static_log_entries` for runtime/manifest/introspection.
- **Dependencies:**
  - Preprocessor headers: `sof/lib/memory.h`, `xtensa/config/core-isa.h`.
  - Numerous platform macros/constants: `IRAM_BASE`, `HEAP_*`, `SOF_STACK_*`, mailbox/manifest ELF base/size constants, Xtensa vector addresses.
  - Assumes matching section attributes in C sources (`__section(".fw_ready")`, `.fw_metadata`, etc.).
- **Integration role:** Central contract between compiled objects and final firmware image layout; coordinates boot vectors, runtime memory safety boundaries, and firmware metadata visibility to host/tooling.
- **Risks:**
  - Any macro mismatch can cause overlap/overflow across vectors, heaps, stack, or metadata segments.
  - Alignment-sensitive areas (`_EXT_MAN_ALIGN_`, heap alignment, stack page alignment) can break ABI/loader expectations if changed carelessly.
  - `NOLOAD` and `COPY` semantics are easy to misuse and may affect startup behavior or host-side metadata extraction.
- **Study notes:** Validate map file outputs against these regions during builds; prioritize checking section sizes near IRAM end and SDRAM heap boundaries.

## `sources/multimedia/sof/src/platform/imx8/platform.c`

- **Purpose:** i.MX8 platform runtime initialization and boot-ready signaling for SOF firmware.
- **Important symbols/configuration:**
  - `ready` (`struct sof_ipc_fw_ready`, in `.fw_ready`): boot-ready IPC payload with version/ABI/hash info.
  - Build reproducibility guard:
    - `#if BLD_COUNTERS`: embeds build/date/time.
    - Else uses deterministic placeholders (`build=-1`, fixed strings).
  - `xsram_window` (`struct ext_man_windows`, in `.fw_metadata`): declares 6 IPC windows (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`) with mailbox offsets/sizes.
  - `platform_boot_complete()`: writes `ready` to DSP mailbox and triggers MU interrupt (`imx_mu_xcr_rmw(...GIRn...)`).
  - `platform_init()`: clock init, EDF + LL scheduler setup, timer domain init, max CPU frequency set, DMA init, IPC init, DAI init.
- **Dependencies:**
  - SOF subsystems: debug, DMA, DAI, scheduler (EDF/LL), IPC, clock/timer domains.
  - Kernel ABI/ext manifest structures.
  - Platform mailbox and MU register helpers/macros.
  - Linker-script sections `.fw_ready` and `.fw_metadata`.
- **Integration role:** Bridges platform hardware bring-up and SOF core services; exports metadata consumed by host/loader and performs boot-complete host notification.
- **Risks:**
  - Hard-coded `NUM_IMX_WINDOWS = 6` must remain synchronized with initializer entries.
  - Window `flags` are TODO/zeroed, which may limit future protection/attribute signaling.
  - Error handling is coarse (`-ENODEV` for multiple init failures), which can reduce diagnosability.
  - CPU frequency is forced to max; power/perf tradeoff is explicit and currently one-sided.
- **Study notes:** Cross-check mailbox offsets/sizes against platform memory definitions and host driver expectations; inspect call order assumptions (clock/timer before schedulers, DMA before IPC/DAI paths that depend on it).

