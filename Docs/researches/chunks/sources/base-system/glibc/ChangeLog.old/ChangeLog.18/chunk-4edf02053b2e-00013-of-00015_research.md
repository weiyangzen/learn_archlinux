# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00013-of-00015`
- Byte range: `3145728-3407872`
- Method: analyzed only the decoded text from this exact byte slice.

## Boundary And Continuity

- Start boundary is truncated: first visible text is `agement for _LIBC case.` (tail of prior entry).
- End boundary is truncated: last visible section is inside a long 2012-03-09 Richard Henderson entry (`math_private.h` move/include migration) and ends mid-list.
- Visible time span in this chunk: `2012-06-21` down to `2012-03-09`.

## What This Chunk Mostly Contains

- Major x86/x86_64/i386 unification work into shared `sysdeps/x86/*` and Linux `sysdeps/unix/sysv/linux/x86/*` header trees.
- x32 ABI bring-up work (new `x32` Makefiles/syscalls/abilists/wrapper files).
- Build-system ABI selection refactor around `default-abi` and `abi-*` variables.
- Removal/simplification of old kernel-version conditional logic in Linux syscall wrappers (`kernel-features.h` cleanup).
- Broad internal symbol visibility cleanup: replacing older `INTUSE`/`INTDEF` conventions with `libc_hidden_*` patterns.
- Substantial math correctness/exception behavior fixes plus synchronized `libm` test and ULP updates.
- New API introduction: `getauxval` (`GLIBC_2.16`) and related auxv/hwcap plumbing.

## Visible APIs / Config / Data

### Public API and externally visible surface

- Added `getauxval` API and internal pair:
  - `misc/getauxval.c`: new implementation.
  - `misc/sys/auxv.h`: new public header.
  - `misc/Versions (GLIBC_2.16)`: adds `__getauxval`, `getauxval`.
  - Multiple arch `libc.abilist` refreshes to expose the symbol.

- New/updated exported constants/macros in Linux headers:
  - `sys/reboot.h`: `RB_SW_SUSPEND`, `RB_KEXEC`.
  - `bits/mman.h` (multiple arch variants): `MADV_DONTDUMP`, `MADV_DODUMP`.
  - `bits/in.h`: `IP_MULTICAST_ALL`, `IP_UNICAST_IF`.

- PowerPC platform interface exposure:
  - `sysdeps/powerpc/sys/platform/ppc.h`: new file.
  - `__ppc_get_timebase` test/documentation support added (`test-gettimebase`, manual `platform.texi`).

### ABI/header layout and type-surface changes

- Large relocation/merge of headers from arch-specific paths into shared `x86` paths (many `Renamed to ...` + source removals).
- Repeated migration from `__WORDSIZE` checks to explicit `__x86_64__` or syscall-sized types for x32 correctness.
- New type/macro plumbing to reduce type-width ambiguity:
  - `__FSWORD_T_TYPE`, `__fsword_t`.
  - `__WORDSIZE_TIME64_COMPAT32` (replacing older compat macro naming).
  - Widespread use of `__syscall_slong_t` / `__syscall_ulong_t` in Linux structs.

### Build/config/data artifacts

- Core ABI build configuration refactor:
  - `Makeconfig`: `default-abi`, `abi-includes`, abi-based soname/syscall-header generation changes.
  - Linux arch Makefiles moved from `syscall-list-*` naming to `abi-*` naming patterns.

- x32 data and metadata additions:
  - `sysdeps/unix/sysv/linux/x86_64/x32/syscalls.list`.
  - many `x32/nptl/*.abilist` files.
  - `scripts/data/c++-types-x32-linux-gnu.data`.
  - `sysdeps/x86_64/x32/shlib-versions` updates.

- Tooling/config updates:
  - `configure*` regenerated repeatedly.
  - `--enable-systemtap` support and `stap-probe.h` added.

## Control Flow / Behavioral Changes

- Dynamic loader dependency graph handling:
  - `elf/dl-deps.c`, `elf/dl-fini.c`, `elf/dl-open.c`: cycle tracking element type changed to `uint16_t` to avoid overflow in seen-state bookkeeping.

- Syscall wrapper error-path flow on x86/x32:
  - Multiple `SYSCALL_ERROR_HANDLER` / `SYSCALL_SET_ERRNO` rewrites and assembly reshuffles to ensure correct stack/register state on return paths, especially static + x32 cases.

- VDSO/syscall generation behavior:
  - `sysdeps/unix/make-syscalls.sh` gains `syscall:vdso_name@VDSOVER` support.
  - `dl-vdso.h` version/hash macro work and simplifications (`CHECK_HASH` removal).

- Linux compatibility-branch pruning:
  - Many wrappers stop including `kernel-features.h` and remove old conditional branches; modern syscall paths become unconditional for affected arches/calls.

- Internal call graph/symbol routing cleanup:
  - `connect`, `gettimeofday`, many `libio` paths converted from internal alias macros toward hidden prototypes/defs (`libc_hidden_def`, `libc_hidden_weak`, `libc_hidden_proto`).

- Memory allocator behavior adjustments:
  - `malloc/malloc.c`: alignment-sensitive logic changes (`MALLOC_ALIGNMENT`, bin indexing corrections, top-chunk handling checks).

- NSS memory-lifetime behavior:
  - `nss/nsswitch.c`: added explicit freeing helpers for default config/entries to avoid leaks on normal and error paths.

- Math behavior changes (broad):
  - `pow/fmod/fma/logb/acosf` and many complex/ldbl variants receive corner-case and exception-order fixes.
  - `math/libm-test.inc` and multiple `libm-test-ulps` files updated in lockstep to reflect underflow/exception expectations.

## Dependencies And Coupling

- ABI coupling is high across these changes:
  - header location moves + Makefile `Implies` ordering + `default-abi` selection must stay consistent.
  - symbol exposure changes require synchronized `Versions`, `syscalls.list`, and per-arch `*.abilist` updates.

- x32 enablement is cross-cutting:
  - architecture headers, syscall glue, assembly wrappers, and test/config artifacts all move together.

- Math fixes are tightly coupled to test baselines:
  - implementation edits without corresponding `libm-test.inc`/ULP updates would cause regressions or false alarms.

- Hidden-symbol conversion touches many subsystems:
  - partial adoption risks unresolved/internal symbol reference mismatches at link/runtime.

## Risks / Regression Hotspots

- ABI regression risk from mass x86 header relocation and type-width conditional rewrites.
- Runtime syscall behavior risk from removal of older kernel fallback branches.
- Link/visibility risk from wide `INTUSE`/`INTDEF` to `libc_hidden_*` migration.
- FP conformance risk due to dense math exception/underflow behavioral changes across many functions.
- Allocator stability risk from alignment/bin-index adjustments.
- x32-specific risk: new wrappers/syscall tables/abilists can diverge from x86_64 if not maintained together.

## Unresolved Cross-Chunk References

- Start-of-chunk fragment (`agement for _LIBC case.`) requires previous chunk for full statement/file context.
- End-of-chunk 2012-03-09 entry is incomplete; continuation is in next chunk.
- Several long `Likewise.` chains (header renames, libio hidden-symbol changes, abilist refreshes) depend on neighboring lines/chunks for complete mapping.
- Some generated outputs (`configure`, abilists) imply upstream template/script edits that may begin outside this slice.
