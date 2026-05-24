# Research: sources/virtualization-containers/qemu/include/hw/elf_ops.h.inc

Source group: `group-036370-4e203c874d95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/elf_ops.h.inc`

### Purpose
Template implementation of ELF loading/parsing helpers used by QEMU for both 32-bit and 64-bit ELF variants (`SZ`-parameterized via `glue(...)` macros). It handles:
- Endianness normalization of ELF headers/sections/symbols/relocs
- Symbol table extraction for disassembly lookup
- PT_LOAD segment loading into ROM or guest memory
- Optional relocation pass (currently specialized path for `EM_S390` + `R_390_RELATIVE`)
- Optional PT_NOTE scanning and callback dispatch

### Important Symbols / Configuration
- Byte-swap helpers: `bswap_ehdr/phdr/shdr/sym/rela`
- Section/symbol helpers: `find_section`, `symfind`, `symcmp`, `lookup_symbol`, `load_symbols`
- Relocation: `elf_reloc`
- Note parsing: `get_elf_note_type`
- Main loader: `load_elf`
- Key knobs/inputs:
  - `must_swab`, `data_swab` for endian conversion
  - `translate_fn`/`translate_opaque` for address translation and reloc use
  - `clear_lsb` for Thumb/MIPS16 symbol address normalization
  - `load_rom` + `AddressSpace *as` to choose ROM registration vs direct writes
  - `elf_note_fn` callback for PT_NOTE processing
  - `sym_cb` callback for symbol streaming

### Dependencies
- GLib memory/types: `g_malloc0`, `g_autofree`, `g_realloc`, `g_mapped_file_*`, `g_free`
- QEMU infrastructure:
  - ELF type/macros (`ElfXX_*`, `SHT_*`, `PT_*`, `EM_*`, `R_390_*`, `ELF_ST_TYPE`, etc.)
  - Memory APIs: `address_space_write`, `address_space_set`, `address_space_memory`
  - ROM loader API: `rom_add_elf_program`
  - Global symbol chain `syminfos`
  - Utility macros like `QEMU_ALIGN_UP`
- C stdlib: `read/lseek`, `bsearch`, `qsort`, `fprintf`

### Integration Role
Central low-level loader path that bridges raw ELF bytes to QEMU runtime objects:
- Loads executable segments into guest-visible memory or ROM blobs
- Produces symbol metadata used by disassembly/debug symbol resolution
- Applies limited relocations when address translation is in use
- Exposes note-driven extensibility through callback hooks

### Risks / Edge Cases
- Relocation support is very narrow (notably only handled case shown: S390 relative reloc); unsupported reloc types only log to `stderr`.
- `data_swab` path does typed pointer casts (`uint16_t*`, `uint32_t*`, `uint64_t*`) over mapped bytes; potential alignment/strict-aliasing portability concerns on stricter architectures.
- `sym_cb(str + st_name, ...)` assumes valid string-table indices from ELF input; malformed binaries could cause out-of-bounds reads if not validated elsewhere.
- Uses `assert(translate_opaque != NULL)` in PT_NOTE path; behavior depends on build/assert settings.
- Loader tolerates some nonstandard ELF layouts (memsz/filesz overlap heuristics), which is pragmatic but subtle.

### Study Notes
- This file is an `.inc` template; understanding requires reading where `SZ`, `elf_word`, and `glue` are instantiated (32/64 wrappers).
- `load_elf` is the control center; trace it first, then drill into `load_symbols` and `elf_reloc`.
- The `memsz > filesz` overlap heuristic is a key policy decision for embedded ELF compatibility.
- Symbol handling intentionally keeps only function symbols and infers zero-sized symbol extents from sorted neighbors.

