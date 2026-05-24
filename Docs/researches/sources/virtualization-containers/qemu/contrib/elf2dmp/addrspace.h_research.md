# Research: sources/virtualization-containers/qemu/contrib/elf2dmp/addrspace.h

Source group: `group-036140-0857706de63a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/addrspace.c`

- **Purpose:** Implements physical/virtual address translation and memory read/write over an ELF core dump-backed memory map.
- **Important symbols/config:** `pa_space_create/destroy`, `va_space_create/set_dtb`, `va_space_resolve`, `va_space_rw`; paging helpers (`get_pml4e`, `get_pdpi`, `get_pgd`, `get_pte`); page constants from `addrspace.h`; `INVALID_PA`.
- **Dependencies:** Uses ELF program headers via `QEMU_Elf` (`elf_getphdrnum`, `elf64_getphdr`), GLib allocators (`g_new`, `g_free`), and QEMU macros (`MIN`).
- **Integration role:** Core memory abstraction used by `main.c` to locate kernel structures, decode KDBG, patch CPU contexts, and emit dump data.
- **Risks:** `pa_space_find_block` is linear per lookup; `pa_space_read64` assumes mapped alignment/safe host access; no overflow guards on some `paddr+size` arithmetic; silent failure paths return `NULL/false` with limited diagnostics.
- **Study notes:** Supports 4-level x86_64 translation including 1GB/2MB large pages; `pa_block_align` trims non-page-aligned edges so produced runs are page-clean.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/addrspace.h`

- **Purpose:** Declares address-space data structures and APIs for ELF2DMP.
- **Important symbols/config:** `ELF2DMP_PAGE_BITS/SIZE/MASK/PFN_MASK`, `INVALID_PA`; structs `pa_block`, `pa_space`, `va_space`.
- **Dependencies:** Includes `qemu_elf.h` for ELF/QEMU state types.
- **Integration role:** Shared contract between `main.c` and `addrspace.c`.
- **Risks:** API exposes raw pointers (`void *`) and mutable mapped memory; caller must enforce bounds/lifetime discipline.
- **Study notes:** DTB stored in `va_space` and masked in setter for canonical page-table base usage.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/download.c`

- **Purpose:** Downloads a file (PDB) via libcurl to local disk.
- **Important symbols/config:** `download_url`; curl options include `CURLOPT_FOLLOWLOCATION`, `CURLOPT_NOPROGRESS=0`.
- **Dependencies:** `libcurl`, stdio/unlink.
- **Integration role:** `main.c` uses it to fetch `ntkrnlmp.pdb` from Microsoft symbol server.
- **Risks:** No timeout/retry/TLS hardening; progress enabled without callback is unusual but valid; errors remove partial output file.
- **Study notes:** Returns `true` only if transfer and `fclose` succeed.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/download.h`

- **Purpose:** Public declaration for downloader utility.
- **Important symbols/config:** `bool download_url(const char *name, const char *url);`
- **Dependencies:** Relies on `stdbool` availability through project headers.
- **Integration role:** Decouples network fetch logic from dump conversion pipeline.
- **Risks:** Minimal header-only risk.
- **Study notes:** Simple single-function interface keeps call site straightforward.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/err.h`

- **Purpose:** Centralizes stderr logging macro.
- **Important symbols/config:** `#define eprintf(...) fprintf(stderr, __VA_ARGS__)`.
- **Dependencies:** stdio via transitive includes.
- **Integration role:** Used across modules for consistent error-channel output.
- **Risks:** Macro has no automatic newline/context prefix.
- **Study notes:** Lightweight replacement for richer logging in this small utility.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/kdbg.h`

- **Purpose:** Defines Windows kernel debugger-related data structures used for dump header/context extraction.
- **Important symbols/config:** `DBGKD_GET_VERSION64`, `DBGKD_DEBUG_DATA_HEADER64`, large `KDDEBUGGER_DATA64` layout, conditional `LIST_ENTRY64`.
- **Dependencies:** Fixed-width integer types; platform guard for `_WIN32`.
- **Integration role:** `main.c` reads/parses KDBG and version block fields from guest memory using these layouts.
- **Risks:** Struct layout correctness is critical; compiler packing/alignment mismatches would corrupt field offsets.
- **Study notes:** Contains cross-version field expansions (NT5.x through Windows 7-era additions), enabling symbol-based offset use in `fill_context`.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/main.c`

- **Purpose:** End-to-end ELF core → Windows crash dump converter executable (`elf2dmp`).
- **Important symbols/config:** `SYM_URL_BASE`, `PDB_NAME`, `PE_NAME`, `MAX_NUMBER_OF_RUNS`; `kdbg_decode`, `fix_dtb`, `fill_header`, `fill_context`, `write_dump`, `pe_check_pdb_name`.
- **Dependencies:** `addrspace`, `qemu_elf`, `pdb`, `download`, `pe`, `kdbg`, QEMU win dump defs, GLib.
- **Integration role:** Orchestrates all steps: parse ELF/CPU state, validate/fix DTB, find kernel base via IDT scan, verify PE+RSDS, download/load PDB, resolve symbols, read/decode KDBG, build dump header, patch CPU contexts, write output.
- **Risks:** Heavy reliance on Windows kernel internals/symbol availability; kernel search loop could be expensive; modifies mapped memory when decoding KDBG and writing contexts; assumes x86_64 and specific symbol naming (`ntkrnlmp.pdb`).
- **Study notes:** Gracefully tolerates missing per-CPU context entries; run-merging logic handles WinDump run-count limit.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/meson.build`

- **Purpose:** Build definition for `elf2dmp`.
- **Important symbols/config:** Builds executable only when `curl.found()`; sources include `main.c`, `addrspace.c`, `download.c`, `pdb.c`, `qemu_elf.c`; deps `[glib, curl]`.
- **Dependencies:** Meson, GLib, libcurl, generated headers via `genh`.
- **Integration role:** Gates tool availability on network library presence.
- **Risks:** If curl missing, utility is silently not built.
- **Study notes:** `install: true` indicates intended user-facing binary.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/pdb.c`

- **Purpose:** Minimal PDB/MSF v7 parser for resolving public symbols to RVAs/addresses.
- **Important symbols/config:** `pdb_init_from_file`, `pdb_exit`, `pdb_resolve`, `pdb_find_public_v3_symbol`; stream readers (`pdb_ds_read_file`), symbol/segment init paths.
- **Dependencies:** GLib mapped files/alloc, QEMU endian helper (`lduw_le_p`), CodeView/PDB structs from `pdb.h`.
- **Integration role:** Supplies `main.c` with addresses for `KdDebuggerDataBlock`, `KdVersionBlock`, and decode keys.
- **Risks:** Trusts on-disk PDB structure heavily; limited bounds/consistency checks in symbol walk and segment lookup; malformed PDB could cause incorrect parsing.
- **Study notes:** Derived partly from Wine logic; resolves only `S_PUB_V3` public symbols, which is sufficient for current symbol lookups.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/pdb.h`

- **Purpose:** Declares PDB/MSF, CodeView, and reader data structures/functions.
- **Important symbols/config:** `PDB_DS_HEADER/TOC/ROOT`, `PDB_SYMBOLS`, `PDB_STREAM_INDEXES`, `union codeview_symbol`, `S_PUB_V3`, `struct pdb_reader`.
- **Dependencies:** GLib (`GMappedFile`), fixed-width integers.
- **Integration role:** Shared schema for `pdb.c` parser and `main.c` symbol resolution use.
- **Risks:** Many variable-length/packed binary layouts; misuse can break offset math.
- **Study notes:** Includes compatibility typedefs (`GUID`) for non-Windows builds.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/pe.h`

- **Purpose:** Defines PE/COFF headers and RSDS debug signature structures needed to inspect in-memory kernel image metadata.
- **Important symbols/config:** `IMAGE_DOS_HEADER`, `IMAGE_NT_HEADERS64`, `IMAGE_DEBUG_DIRECTORY`, `OMFSignatureRSDS`, directory constants (`IMAGE_FILE_DEBUG_DIRECTORY`, `IMAGE_DEBUG_TYPE_CODEVIEW`).
- **Dependencies:** Fixed-width types; `_WIN32` guards for host portability.
- **Integration role:** Used by `main.c` to validate kernel image candidate and derive PDB GUID+age for symbol URL construction.
- **Risks:** Any struct mismatch impacts RVA parsing and PDB match checks.
- **Study notes:** Focused subset of PE types, not a full parser API.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/qemu_elf.c`

- **Purpose:** Maps and validates QEMU ELF core dumps, then extracts embedded CPU states from PT_NOTE.
- **Important symbols/config:** `QEMU_Elf_init/exit`, `check_ehdr`, `init_states`, `is_system`, `advance_note_offset`, Linux vs GLib mapping paths.
- **Dependencies:** ELF types, QEMU overflow helpers (`uadd64_overflow`, `umul64_overflow`), GLib containers, OS mmap APIs.
- **Integration role:** Supplies `main.c` and `addrspace.c` with mapped image, size, and CPU register snapshots.
- **Risks:** Requires first program header to be `PT_NOTE`; partial/corrupt notes can truncate state discovery; writable private mmap means later code can alter mapped view.
- **Study notes:** `has_kernel_gs_base` is inferred from note payload size and drives DTB recovery fallback logic in `main.c`.

## `sources/virtualization-containers/qemu/contrib/elf2dmp/qemu_elf.h`

- **Purpose:** Public interface/types for QEMU ELF dump handling and CPU state representation.
- **Important symbols/config:** `QEMUCPUState`, `QEMUCPUSegment`, `QEMU_Elf`, `is_system`, ELF phdr accessors.
- **Dependencies:** `elf.h`, GLib mapping type on non-Linux.
- **Integration role:** Shared data model consumed throughout converter modules.
- **Risks:** CPU state struct must match note format exactly; versioning differences can reduce feature completeness (`kernel_gs_base` detection).
- **Study notes:** `state` is stored as array of pointers into mapped note payload, not deep-copied objects.

