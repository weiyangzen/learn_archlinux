# Research: sources/virtualization-containers/qemu/pc-bios/vof/bootmem.c

Source group: `group-036553-e88e84723231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/vof/Makefile`
- **Purpose:** Builds minimal PowerPC VOF firmware image (`vof.bin`) from C/ASM sources.
- **Important symbols/config:** `EXTRA_CFLAGS += -mcpu=power4`; link with `-nostdlib`, `-EB`, custom linker script `vof.lds`; raw binary extraction keeps `.text/.data/.toc/.got2`.
- **Dependencies:** Toolchain vars from `config.mak` (`CC`, `LD`, `OBJCOPY`, `SRC_DIR`, `TARGET_DIR`).
- **Integration role:** Produces firmware blob used by QEMU pseries boot path.
- **Risks:** Hard architecture/endian assumptions; section-filtered `objcopy` can silently drop needed sections if layout changes.
- **Study notes:** Quiet-print helpers (`quiet-command`) mirror QEMU build style and keep logs clean unless `V=1`.

### `sources/virtualization-containers/qemu/pc-bios/vof/bootmem.c`
- **Purpose:** Boots guest kernel passed via firmware property.
- **Important symbols/config:** `boot_from_memory()`, property `"qemu,boot-kernel"` under `"/chosen"` expected as two `uint64_t` words.
- **Dependencies:** `ci_finddevice`, `ci_getprop`, `do_boot`.
- **Integration role:** First boot target tried from `entry_c()` (memory boot via `-kernel` flow).
- **Risks:** Strict property-size check (`sizeof(kern)`) means format mismatch causes silent fallback.
- **Study notes:** `kern[0]` is boot entry address; initrd address/size come from incoming registers.

### `sources/virtualization-containers/qemu/pc-bios/vof/ci.c`
- **Purpose:** Implements Open Firmware client-interface wrappers plus RTAS-instantiation interception.
- **Important symbols/config:** `struct prom_args`; `call_ci()` vararg marshalling; `prom_handle()` intercepts `"call-method"` + `"instantiate-rtas"` and copies `hv_rtas` blob.
- **Dependencies:** `ci_entry` hypercall shim (ASM), `hv_rtas/hv_rtas_size`, local `strcmp/memcpy`.
- **Integration role:** Main bridge between C firmware logic and host/QEMU OF client services.
- **Risks:** 32-bit argument packing (`ADDR`, `uint32_t`) can truncate if assumptions break; `ci_panic` ignores message string and just exits; fixed argument array size (10) has no bounds guard.
- **Study notes:** On non-intercepted calls, `prom_entry()` delegates directly to `ci_entry()`.

### `sources/virtualization-containers/qemu/pc-bios/vof/entry.S`
- **Purpose:** Low-level PPC entry/hypercall stubs and embedded RTAS handler blob.
- **Important symbols/config:** `_start`, `_prom_entry`, `ci_entry`, `hv_rtas`, `hv_rtas_size`; hypercall IDs `KVMPPC_H_VOF_CLIENT` and `KVMPPC_H_RTAS`; origin forced to `. = 0x100`.
- **Dependencies:** C functions `entry_c`, `prom_entry`; linker symbol `__toc_start`.
- **Integration role:** Bootstraps TOC (`r2`), provides firmware callback entry passed to kernel (`r5`), and issues `sc 1` calls to KVM/QEMU.
- **Risks:** Tight ABI/calling-convention coupling; fixed load address expectation.
- **Study notes:** `hv_rtas_size` is computed as assembly label delta, then validated in C before copy.

### `sources/virtualization-containers/qemu/pc-bios/vof/libc.c`
- **Purpose:** Tiny freestanding libc subset for firmware.
- **Important symbols/config:** `strlen`, `strcmp`, `memcpy`, `memcmp`, `memset`.
- **Dependencies:** None outside `vof.h` types.
- **Integration role:** Supports CI parsing/copy operations without host libc.
- **Risks:** No overlap handling in `memcpy`; no hardening/perf features; if `memmove` is referenced, implementation is absent in this file set.
- **Study notes:** Straight byte-wise loops keep code size small and deterministic for firmware context.

### `sources/virtualization-containers/qemu/pc-bios/vof/main.c`
- **Purpose:** Core runtime flow: consume boot args, attempt memory boot, panic/exit otherwise.
- **Important symbols/config:** `entry_c()`, `do_boot()`, `_prom_entry` callback pointer passed in `r5`.
- **Dependencies:** `boot_from_memory`, `ci_panic`, assembly `_prom_entry`.
- **Integration role:** Main firmware control path after assembly startup.
- **Risks:** Jump target cast to `uint32_t` assumes 32-bit address space; register-variable usage is compiler/ABI-sensitive.
- **Study notes:** `entry_c()` reads incoming `r3/r4` as initrd address/size from boot environment.

### `sources/virtualization-containers/qemu/pc-bios/vof/vof.h`
- **Purpose:** Shared ABI/types/prototypes for freestanding VOF components.
- **Important symbols/config:** Custom integer typedefs, `phandle/ihandle`, CI/boot function declarations, RTAS/CI externs.
- **Dependencies:** Only `<stdarg.h>` from host headers.
- **Integration role:** Contract layer across C modules and ASM entry points.
- **Risks:** Typedefs rely on target model (`unsigned long` used for `uint32_t`/handles); portability outside 32-bit PPC is unsafe.
- **Study notes:** Declares `memmove` but provided `libc.c` chunk does not implement it (check elsewhere before assuming complete libc).

### `sources/virtualization-containers/qemu/pc-bios/vof/vof.lds`
- **Purpose:** Links firmware into 32-bit PowerPC ELF with explicit section layout/TOC placement.
- **Important symbols/config:** `OUTPUT_FORMAT("elf32-powerpc")`, `ENTRY(__start)`, `__toc_start/__toc_end`, `__bss_*`, alignment rules.
- **Dependencies:** Section names emitted by compiler/assembler and TOC usage from entry code.
- **Integration role:** Ensures final image has PPC-expected text/data/bss/got organization before binary extraction.
- **Risks:** Entry symbol is `__start` here while assembly exports `_start` (possible mismatch unless resolved elsewhere); comment notes unresolved bss-placement concern.
- **Study notes:** TOC base fallback `ADDR(.got)+0x8000` is key for PPC small-data/TOC addressing.

