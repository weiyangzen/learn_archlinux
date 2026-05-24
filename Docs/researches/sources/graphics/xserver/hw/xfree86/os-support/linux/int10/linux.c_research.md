# Research: sources/graphics/xserver/hw/xfree86/os-support/linux/int10/linux.c

Source group: `group-022400-841ddb2e50d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/os-support/linux/int10/linux.c`

**Purpose**
- Linux OS backend for Xorg’s `int10` subsystem (real-mode BIOS interrupt execution support).
- Sets up low-memory/BIOS mappings so the int10 emulator can run option ROM / VGA BIOS code and access interrupt vectors.

**Important symbols and configuration**
- `linuxMem` (`int10MemRec`): function table for byte/word/dword memory reads/writes (`read_b/w/l`, `write_b/w/l`).
- `linuxInt10Priv`: per-instance Linux mapping state:
  - `lowMem`, `highMem`: SysV SHM IDs.
  - `base`, `base_high`: attached SHM pointers.
  - `alloc`: page-allocation bitmap for low-memory workspace.
- Globals:
  - `counter`: SHM key seed.
  - `int10Generation`: resets state on server generation change.
- Key macros/regions:
  - `DEV_MEM` (`/dev/mem`, or `/dev/fb` on sparc),
  - `V_RAM`, `V_BIOS`, `SYS_BIOS`, `HIGH_MEM_SIZE`, `LOW_PAGE_SIZE`, `VRAM_SIZE`, `BIOS_SIZE`.

**Core flow**
- `xf86ExtendedInitInt10(...)`:
  - Parses int10 options and skip logic.
  - Maps system BIOS and VRAM via `mmap`.
  - Creates/attaches SHM for low memory (and high memory for non-primary entities).
  - Calls `MapCurrentInt10` to attach active process mappings at fixed addresses.
  - Loads interrupt vector table (page 0) and BIOS segments via `readLegacy`.
  - Initializes BIOS execution path differently for primary vs non-primary devices.
- `MapCurrentInt10(...)`:
  - Detaches prior active int10 mapping (`Int10Current`) and remaps current one.
  - Uses `mprotect(..., PROT_EXEC)` for executable low/high memory.
  - Non-SHM high BIOS path remaps from `DEV_MEM`.
- `xf86FreeInt10(...)`: full detach/unmap/IPC cleanup.
- `xf86Int10AllocPages` / `xf86Int10FreePages`: simple first-fit allocator over low-memory pages.
- `xf86int10Addr(...)`: translates emulator addresses to host pointers depending on memory range.

**Dependencies**
- Xorg internals: `xf86*`, `xf86int10*`, entity/PCI/screen plumbing.
- PCI access layer: `pci_device_map_legacy`, `pci_device_read_rom`, `pci_device_enable`.
- Linux kernel interfaces: `mmap`, `mprotect`, SysV IPC (`shmget/shmat/shmctl`), `/dev/mem`.

**Integration role**
- Acts as the Linux-specific memory + BIOS transport layer under generic int10 execution logic.
- Bridges Xorg device/entity management and low-level firmware access needed during device init.

**Risks / notable issues**
- Extremely privileged behavior: maps fixed low addresses, writes page 0, executes mapped firmware memory.
- Strong environment assumptions: requires `/dev/mem` access and SysV IPC availability.
- Cleanup/error paths are complex; partial-failure handling is fragile.
- In `readLegacy`, `pci_device_unmap_legacy(dev, man, len)` uses `man` (likely typo for `map`), which is a compile/runtime correctness risk unless corrected elsewhere.
- Page allocator has no explicit bounds/assert guards beyond first-fit loop assumptions.

**Study notes**
- Read alongside generic int10 core (`xf86int10` common files) to understand call contracts (`xf86Int10ExecSetup`, traps, vector reset).
- Compare primary vs non-primary BIOS init paths to track multi-GPU behavior and ROM sourcing differences.

