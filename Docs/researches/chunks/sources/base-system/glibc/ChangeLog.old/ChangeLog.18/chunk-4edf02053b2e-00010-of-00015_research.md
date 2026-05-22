# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00010-of-00015`
- Byte range: `2359296-2621440`
- Scope note: This is a historical ChangeLog slice (not full source code). Findings reflect recorded file/symbol/config deltas visible inside this byte range only.

## Boundary And Continuity Notes

- Start boundary is truncated. The first visible line is a tail fragment: `ysdep_routines): Update.` followed by a new dated entry (`2013-12-14`).
- End boundary is truncated. The last visible line ends mid-token: `* Makefile ($(common-objpfx)linko` under `2013-05-31`, so that commit continues in the next chunk.
- Visible date span in this chunk is primarily `2013-12-14` back through `2013-06-05`, with an incomplete `2013-05-31` entry at the end.

## High-Signal Themes In This Chunk

1. Major PowerPC multiarch and IFUNC expansion (especially 2013-12-13 and nearby dates): large addition of `powerpc64` multiarch math/string/memory implementations and resolver wiring (`ifunc-impl-list.c`, `Makefile`, per-CPU variant files).
2. PowerPC64 ELFv2 ABI/loader work (Ulrich Weigand + Alan Modra series on 2013-12-04): dynamic linker trampoline, relocation constants, local entry semantics, and auditing structures updated.
3. Ongoing libm correctness and test expansion: many math wrappers/algorithms, `libm-test.inc`, `auto-libm-test-*`, and architecture ULP baselines updated.
4. Bench infrastructure growth: many new `benchtests` inputs/bench programs and framework fixes (including volatile handling and output argument handling).
5. Namespace and header hygiene wave: widespread macro/type cleanups, use of `__glibc_reserved` style fields, and removal of obsolete internals.
6. Locale/NSS/loader robustness fixes, including one explicit security fix reference (`CVE-2013-4237`).

## Visible APIs / Config / Data

### API-Adjacent Changes

- PowerPC floating-point and environment interfaces adjusted:
  - `sysdeps/powerpc/*/fenv*` files updated repeatedly (`__fegetround`, `feenableexcept`, `fesetenv`, `feupdateenv`, removal of `__fe_nomask_env` declarations, nofpu/fpu split behavior changes).
- NSS entrypoint/versioning changes:
  - `nss/Versions` and `nss/nss_files/files-hosts.c` updated for `gethostbyname*` family behavior/versioning (notably around BZ #16077).
- Manual/API documentation alignment updates:
  - `manual/time.texi`, `manual/llio.texi`, `manual/math.texi`, `manual/memory.texi`, and `manual/threads.texi` edited to align documented behavior with implementation.

### Config/Build/Versioning

- Version map changes:
  - `Versions.def` updated (`libm` adds/mentions `GLIBC_2.3` and `GLIBC_2.19`; `libpthread` receives `GLIBC_2.18` updates).
- Toolchain/build policy adjustments:
  - `configure.in`/`configure.ac` changes include GNU Make compatibility, GCC minimum version updates (4.4+), gawk requirements, and `--enable-pt_chown` / lock-elision-related option handling.
- Architecture minimum kernel handling touched:
  - `sysdeps/unix/sysv/linux/configure.ac` and regenerated `configure` updated for `arch_minimum_kernel` logic (BZ #15997).

### Data Files

- Locale/language metadata updates are frequent:
  - `locale/iso-639.def` repeatedly updated (new/corrected language codes, later UTF-8 conversion).
  - Translation catalogs (`po/*.po`, `po/libc.pot`, `po/header.pot`) updated/reverted in multiple entries.
- Test data growth:
  - new benchmark inputs (for `sqrt`, `exp2`, `log2`, `sincos`, `strtod`, etc.) and regenerated test outputs (`auto-libm-test-out`, `libm-test-ulps`).

## Control Flow / Behavioral Changes

- IFUNC dispatch path growth on PowerPC:
  - New multiarch resolver families for `hypot*`, `modf*`, `logb*`, `isinf*`, `finite*`, `llrint/lrint`, `copysign*`, `trunc*`, `round*`, `floor*`, `ceil*`, `llround/lround`, `isnan*`, plus string/memory operations (`strcpy`, `stpcpy`, `strlen`, `memchr`, etc.).
  - Control flow impact: runtime selection paths broaden across PowerPC CPU variants via IFUNC resolver tables and per-CPU implementations.
- Dynamic loader behavior updates:
  - PPC64 ELFv2 work touches `dl-machine.h`, `dl-trampoline.S`, `sysdep.h`, and relocation constants in `elf/elf.h`, changing runtime relocation and entry handling paths.
- libc behavioral bug fixes with tests:
  - `time/strptime_l.c` week/day interpretation fixes with new tests (e.g., BZ #15100, BZ #4772).
  - `shm_open` handling and tests adjusted across multiple entries (BZ #14752, #15763, #16274).
  - scanner/format parser edge cases in `vfscanf`/`vfwscanf` fixed with added test vectors (BZ #15917, #16055).
- malloc path adjustments:
  - Several changes in `malloc/malloc.c`/`malloc/hooks.c` alter alignment checking, perturbation handling, tail-call opportunities, stats update behavior, and obsolete macro removal.

## Dependencies And Coupling

- Strong coupling between `sysdeps/powerpc/**` multiarch sources, resolver lists (`ifunc-impl-list.c`), and `Makefile` wiring.
- Math behavior changes depend on synchronized updates across:
  - implementation files (`sysdeps/ieee754/**`, `math/**`),
  - generated tests (`auto-libm-test-*`),
  - per-arch ULP baseline files (`sysdeps/*/fpu/libm-test-ulps`).
- Loader and ABI changes couple low-level assembly (`dl-trampoline.S`, `setjmp/longjmp` asm) with ELF constants and ABI metadata headers.
- Locale/NSS changes tie parser/runtime code (`locale/programs/*`, `nscd/*`, `nss/*`) to generated/maintained data tables.

## Risks / Regression Hotspots

1. PowerPC IFUNC expansion risk:
- Large simultaneous introduction of many resolver targets increases risk of wrong CPU dispatch, ABI mismatches, or missing fallback wiring.

2. PPC64 ELFv2 loader risk:
- Changes to relocation semantics and runtime resolver trampolines are high-impact and architecture-critical; subtle ABI breakage is possible.

3. Math conformance drift risk:
- Frequent numeric edge-case changes plus regenerated baselines can mask or introduce architecture-specific rounding/exception regressions.

4. Malloc behavior risk:
- Changes in alignment validation, perturbation logic, and internal macros can alter debug/runtime behavior in edge cases.

5. Locale/NSS robustness risk:
- Archive/parser/cache updates (including security-relevant handling) can regress lookup behavior or input handling if partially applied.

## Security-Relevant Notes

- Explicit security-tagged fix appears in this chunk:
  - `CVE-2013-4237` (entry around 2013-08-16), tied to directory stream error handling changes (`sysdeps/posix/dirstream.h`, `opendir.c`, `rewinddir.c`, BZ #14699).

## Unresolved Cross-Chunk References

1. Leading carry-over from previous chunk:
- The opening fragment (`ysdep_routines): Update.`) lacks its commit header and full file list.

2. Trailing carry-over into next chunk:
- The `2013-05-31` entry is cut off at `Makefile ($(common-objpfx)linko`, so its affected targets and intent are incomplete here.

3. Very long “Likewise” chains:
- Several long bulk-edit commits in this chunk rely on preceding bullets for semantic meaning; if only mid-chain lines are visible, full interpretation requires adjacent chunk context.
