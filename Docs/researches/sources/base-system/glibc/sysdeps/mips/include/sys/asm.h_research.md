# Research: sources/base-system/glibc/sysdeps/mips/include/sys/asm.h

Source group: `group-002824-fe5420355335`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mips/include/sys/asm.h`

**Purpose**
- MIPS-specific glibc wrapper/override around `<sys/asm.h>` that adjusts assembler helper macros, mainly to integrate CFI (Call Frame Information) behavior for GP (`$gp`) setup/restore sequences.
- Ensures glibc assembly paths use consistent proc-start/proc-end CFI hooks via `__mips_cfi_startproc` / `__mips_cfi_endproc`.

**Important symbols / configuration**
- Include guard pattern:
  - `#ifndef _SYS_ASM_H` then `#include_next <sys/asm.h>` to layer on top of an existing system header.
- Internal-only gating:
  - Content active only when `!_ISOMAC` (glibc internal build context).
- Macro remaps:
  - `__mips_cfi_startproc -> cfi_startproc`
  - `__mips_cfi_endproc -> cfi_endproc`
- ABI split:
  - `_MIPS_SIM == _ABIO32`: `SETUP_GP64_*` and `RESTORE_GP64_*` macros become no-ops.
  - Non-`_ABIO32`: macros emit GP save/restore plus CFI annotations:
    - `SETUP_GP64_REG_CFI(gpsavereg)` uses `cfi_register(gp, gpsavereg)`
    - `SETUP_GP64_STACK_CFI(gpoffset)` uses `cfi_rel_offset(gp, gpoffset)`
    - `RESTORE_GP64_{REG,STACK}` append `cfi_restore(gp)`

**Dependencies**
- Relies on upstream/base `<sys/asm.h>` definitions (`SETUP_GP64`, `RESTORE_GP64`, `cfi_*`, ABI constants like `_MIPS_SIM`, `_ABIO32`).
- Assumes assembler/CFI macro ecosystem available in MIPS glibc build.

**Integration role**
- Acts as a thin compatibility/instrumentation layer in glibc’s MIPS sysdeps headers.
- Coordinates ABI-sensitive GP handling with unwind/debug metadata correctness, especially for non-o32 ABIs.

**Risks / edge cases**
- If underlying `<sys/asm.h>` macro contracts change, these wrappers can silently drift.
- Incorrect ABI detection (`_MIPS_SIM`) would produce wrong GP/CFI behavior.
- No-op behavior on o32 means unwind expectations differ across ABIs; debugging/backtraces may vary accordingly.

**Study notes**
- Key learning point: this file is mostly policy glue, not standalone logic.
- To fully understand emitted assembly, inspect the base MIPS `<sys/asm.h>` definitions of `SETUP_GP64`/`RESTORE_GP64` and CFI macro expansion paths.

