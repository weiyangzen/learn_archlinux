# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.7

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.7`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.7/chunk-962628517c4f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.7/chunk-962628517c4f-00002-of-00003_research.md` |
| 3 | 524288-530777 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.7/chunk-962628517c4f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-962628517c4f-00001-of-00003`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.7`
- Chunk id: `chunk-962628517c4f-00001-of-00003`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Approximate coverage in this chunk: from changelog entries starting at `1997-11-13` down to a partial entry at `1997-06-13`.
- Important boundary condition: the chunk ends mid-entry (`* sysdeps/unix/common/`), so some file-move details are incomplete and continue in the next chunk.

## High-Level Content in This Chunk
- This is historical glibc ChangeLog material (mid/late 1997 period in this byte range).
- The chunk is dominated by:
  - `sysdeps/*` portability and ABI/arch work.
  - dynamic linker/ELF loader updates.
  - NIS/NSS and SunRPC behavior fixes.
  - time/timezone parsing/formatting changes.
  - libm/math conformance and tests.
  - header/layout and build-system reorganizations (including “The Great Bit File Move”).

## Visible APIs, Interfaces, and Data Contracts

### Public/extern-facing APIs and flags mentioned
- POSIX/glob:
  - `GLOB_ONLYDIR` added in `posix/glob.h` and documented in manual (`manual/pattern.texi`).
- Interface index APIs on Linux:
  - `if_nametoindex`, `if_indextoname`, `if_nameindex` behavior/error handling updates (`sysdeps/unix/sysv/linux/if_index.c`).
- Time APIs/internal contracts with public implications:
  - `__offtime` signature/return contract changed to success/failure int semantics.
  - `strftime`/`strptime` behavior updates (including `%F`/`%f` documentation and parsing fixes).
- Math interfaces and constants:
  - documentation/tests for `fma`, plus mention of `fdim`, `fmin`, `fmax` docs.
  - `DECIMAL_DIG` documentation/definitions.
  - `NAN` typed as float; `NANF`/`NANL` removal in some paths.
- Loader/versioning related symbols:
  - `_dl_lookup_versioned_symbol`, `_dl_check_map_versions`, `ELF_MACHINE_RUNTIME_TRAMPOLINE`, `RTLD_START` touched.
- Message catalog / i18n:
  - `catopen` behavior/memory allocation/locking fixes.

### Build/config switches and toolchain knobs explicitly visible
- `--with-binutils` (including change from path-valued variant to gcc `-B` style intent per notes).
- `--with-gnu-as`, `--with-gnu-ld`, `--with-gnu-binutils`.
- `--without-fp` note updates (kernel FPU emulator context).
- `--disable-versioning` option added (suppress version-script handling).
- `--disable-static` option added (skip building `.a` files).
- `--version-script` references in build/versioning context.

### Data/layout contract shifts
- “Great Bit File Move” begins in this chunk:
  - headers moved toward `include/` and generated/installed header path handling updated.
  - build creates `bits` directory in build tree.
  - broad list of header relocations starts but is truncated in this chunk.
- Dynamic-link/load metadata handling changes:
  - symbol table/string table/version checks touched; hidden/version fields adjusted.

## Control Flow and Behavioral Changes (from ChangeLog statements)
- Dynamic loader startup/linking flow:
  - early-start and relocation path updates across `elf/rtld.c`, `elf/dl-load.c`, `elf/dl-version.c`, and arch `dl-machine.h` files.
  - runtime trampoline/profile paths adjusted (`_dl_runtime_profile` mention under trampoline updates).
- Name service lookup flow (NIS/NSS):
  - several `_nss_*` and `nisplus-*` paths changed for table naming, call behavior, and performance-oriented rewrites.
- Time conversion and TZ selection flow:
  - `__offtime` success semantics and `__tz_convert`/`tzset` interactions changed, with memory-leak and permanence fixes in TZ name handling.
- RPC call flow:
  - UDP timeout/resend and parameter initialization/encoding behavior updates in `clntudp_call` and related files.
- Glob/wordexp traversal flow:
  - recursive flag propagation and directory-only filtering behavior introduced/adjusted with `GLOB_ONLYDIR`.

## Dependency and Subsystem Signals
- OS/platform-heavy dependencies:
  - Linux sysv, Hurd/Mach, BSD, Solaris/SysV4 variants appear repeatedly via `sysdeps`.
- Toolchain/autotools dependencies:
  - `configure.in`, `Makeconfig`, `Makerules`, compiler/linker/binutils-specific switches.
- Protocol/runtime libraries:
  - SunRPC (`sunrpc/*`), NIS/NIS+ (`nis/*`), NSS framework (`nss/*`), resolver/network and socket headers.
- Arch-specific dependencies:
  - i386, m68k, powerpc, sparc, alpha-specific math/loader pieces.

## Risks and Potential Regression Areas
- ABI/versioning risk:
  - loader/version symbol handling changes (`_dl_check_map_versions`, lookup/versioned symbol logic, map/version script behavior) can break compatibility if inconsistent across arch/sysdeps variants.
- Config-surface risk:
  - new configure switches (`--disable-versioning`, `--disable-static`) alter build artifacts and linking assumptions; downstream packaging/tooling may break.
- Semantics risk in time/math:
  - internal return-contract changes (`__offtime`) and macro/constant changes (`NAN*`, `DECIMAL_DIG`) can cause subtle behavior drift in dependent code.
- Memory/resource handling risk:
  - multiple fixes cite leaks, buffer sizing, initialization, and locking; areas were previously fragile (`if_nameindex`, `catopen`, timezone internals, RPC args).
- Cross-arch divergence risk:
  - many parallel edits across arch-specific headers/assembly and generic logic; incomplete alignment can introduce architecture-only failures.

## Unresolved or Cross-Chunk References
- The final entry is truncated at chunk boundary:
  - last visible lines end with `* sysdeps/unix/common/` under the `1997-06-13` “Great Bit File Move” section.
  - continuation in next chunk is required to recover full list of moved files and any follow-up rules.
- “Likewise” chains:
  - many entries use “Likewise” shorthand that depends on preceding lines; if antecedents fall near boundaries, some intent may only be fully reconstructible with adjacent chunk context.
- Versioning/build notes:
  - references to version-script handling and map changes likely span later entries; this chunk alone may not contain complete rationale.

## Concrete Notable Files/Symbols Seen in This Chunk
- Frequently touched files (sample):
  - `configure.in`, `libc.map`, `Makerules`, `Makeconfig`, `elf/rtld.c`, `elf/dl-load.c`, `time/tzset.c`, `time/strftime.c`, `posix/wordexp.c`, `posix/glob.c`, `sysdeps/unix/sysv/linux/if_index.c`, `nis/nis_call.c`, `libio/fileops.c`.
- Notable symbols/functions (sample):
  - `GLOB_ONLYDIR`, `if_nametoindex`, `if_indextoname`, `if_nameindex`, `__offtime`, `__tzset_internal`, `strptime_internal`, `clntudp_call`, `catopen`, `_dl_lookup_versioned_symbol`, `_dl_check_map_versions`, `ELF_MACHINE_RUNTIME_TRAMPOLINE`, `_nss_create_tablename`.

## Notes for Merger Stage (Do Not Merge Here)
- This report is chunk-local only.
- Do not produce per-file merged conclusions until chunk `00002` and `00003` reports are present and boundary continuations (especially 1997-06-13 section) are reconciled.

### Chunk 2: `chunk-962628517c4f-00002-of-00003`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.7`
- Chunk id: `chunk-962628517c4f-00002-of-00003`
- Byte range analyzed: `262144-524288` (inclusive start, exclusive end)
- Approximate decoded size in chunk: `262144` bytes, `7265` visible lines
- Date headers visible in this chunk: `548`
- Boundary condition:
  - Chunk starts mid-entry (`direntry.h: Likewise.` at first visible line).
  - Chunk ends mid-entry (`\t($(inst_in`), so the final Makefile-related item is incomplete.

## High-Level Content in This Chunk
- This chunk captures dense glibc ChangeLog activity (reverse-chronological entries spanning approximately `1997-06-20` down to `1997-01-29` within this slice).
- Dominant workstreams in this chunk:
  - Header migration and include-layout normalization (continuation of the bit/header move work).
  - Large-scale build-system and configure refactoring (`Makefile`, `Makerules`, `Makeconfig`, `configure.in`).
  - New APIs/macros and prototype normalization across libc headers.
  - Networking and IPv6 enablement in Linux sysdeps and inet headers.
  - ELF/versioning map-file rollout and dynamic-linker interface adjustments.
  - Locale/xlocale and `_l` suffixed function family expansion.

## Visible APIs / Config / Data Contracts

### API and macro surface additions/changes (representative)
- `argp` API contract expanded:
  - `argp/argp.h (ARGP_KEY_ARGS, ARGP_KEY_FINI): New macros.`
  - `argp/argp.h (ARGP_KEY_HELP_ARGS_DOC): New macro.`
  - `argp/argp.h (OPTION_NO_USAGE): New macro.`
- Directory/string API additions:
  - `dirent/dirent.h`: adds `versionsort` prototype.
  - `string/string.h`: adds `strverscmp` prototype.
  - `sysdeps/stub/direntry.h (struct dirent)`: fields/terminator fixes including `d_fileno` and missing `;` correction.
- Socket ancillary-data API expansion:
  - `sysdeps/unix/sysv/linux/socketbits.h`: adds `struct cmsghdr` and CMSG helper macros (`CMSG_SPACE`, `CMSG_LEN`, `CMSG_ALIGN`), with additional GCC-compat notes later in chunk.
  - `sysdeps/unix/sysv/linux/cmsg_nxthdr.c`: new support implementation.
- IPv6 and protocol surface growth:
  - `sysdeps/unix/sysv/linux/netinet/in.h`: additional IPv6 constants/structures (including `struct ipv6_pktinfo` and later broader IPv6 definitions).
  - `inet/netinet/ip.h`: `MAX_IPOPTLEN` definition added.
- ISO C9X/libm evolution:
  - `math/math.h`: multiple macro/function expansions, including “Define ISO C 9X constants, macros and functions”.
  - `features.h (__USE_ISOC9X)`: new feature macro.
  - `math/mathcalls.h`: prototype updates/reordering and new prototypes such as `sincos`.
- Versioning/dlopen interfaces:
  - `elf/dlfcn.h [__USE_GNU]`: `dlvsym` prototype added.
  - `elf/elf.h`: versioning-related types/macros added.
  - `elf/link.h`: prototype changes and type renaming around version lookup structures.
- Locale-aware API family growth:
  - new `_l` conversion/collation functions in `stdlib`, `string`, `wcsmbs`, `wctype`.
  - `locale/xlocale.h`: new file defining `__locale_t` type; `ctype/ctype.h` gains `*_l` declarations.
- Other notable API items:
  - `signal/signal.h`: `sigisempty`, `sigandset`, related helpers.
  - `time/sys/time.h`: `ITIMER_*` values also exposed as macros.
  - `stdlib/stdlib.h`: adds `atoll` and other long-long/C9X related prototypes.

### Build/config and packaging contract changes (representative)
- Map/version-script model introduced and propagated:
  - New map files: `libc.map`, `elf/libdl.map`, `math/libm.map`, `resolv/libresolv.map`, NSS/NIS maps, etc.
  - Build rules updated so per-library `lib%-map` definitions drive shared-library link behavior.
- Build control variables/rules evolve:
  - `Makefile`: pass `PARALLELMFLAGS` to sub-makes (late in chunk).
  - `Makefile`: variable typo fix `install-others` vs `install_others` appears at chunk tail (incomplete line follows).
  - `Makerules`: repeated logic fixes for map loading, shared-lib build links/symlinks, dependency generation, object suffix rules, and distinfo behavior.
- Configure logic changes:
  - `configure.in`: compiler probes (`AC_PROG_CC_LOCAL` / `AC_PROG_CC`), canonical build ordering, platform recognition (including ARM and Linux a.out handling), ASFLAGS handling, versioning feature checks (`.symver`).
- Cross-compilation and toolchain handling:
  - multiple rules in `sunrpc/Makefile`, `time/Makefile`, and sysdeps Makefiles adapt generation/install behavior when cross compiling.

### Data-structure/type contract changes (representative)
- `sysdeps/unix/sysv/linux/statbuf.h (struct stat)`: type/field-definition adjustments; later entry in chunk makes `st_dev` unsigned.
- `inet/arpa/tftp.h (struct tftphdr)`: `tu_block` type changed.
- `sysdeps/unix/sysv/linux/net/route.h (struct in6_rtmsg)`: member sizing corrections.
- `locale/localeinfo.h (enum value_type)`: adds `stringlist`.

## Control-Flow / Behavioral Changes Visible in Entries
- Dynamic linking/version flow:
  - significant edits around `elf/link.h`, `elf/rtld.c`, version data types and loader-associated macros indicate behavior changes in runtime symbol/version handling.
- Socket message traversal behavior:
  - addition of `cmsg_nxthdr` and CMSG alignment/length macros changes how ancillary buffers are walked/validated.
- Name resolution and network behavior:
  - repeated IPv6-related additions (`in.h`, route structures, if-index helpers, `getnameinfo`/`gai_strerror` routines) indicate expanded protocol/control paths.
- Locale-sensitive parsing/conversion behavior:
  - broad introduction of `_l` variants adds explicit-locale execution paths in numeric/string conversion and collation.
- Time/build runtime behavior:
  - `time/Makefile` dependency rewrites for test data and parallel build support reduce race-prone build/test flows.

## Dependencies and Subsystem Coupling Signals
- Most touched top-level areas in this chunk are `sysdeps`, then `nis`, `stdlib`, `math`, `sunrpc`, `elf`, `locale`, `posix`, `inet`, `time`.
- Coupling characteristics visible from entries:
  - API header edits are usually paired with Makefile/install-rule updates.
  - Sysdeps arch/platform changes (`i386`, `m68k`, `sparc`, `powerpc`, `alpha`, `arm`) frequently mirror generic header/API changes.
  - Networking changes involve coordinated edits across `inet/*`, Linux sysdeps headers, and resolver/NSS-related interfaces.

## Risk Notes (Chunk-Local)
- ABI/API drift risk:
  - widespread prototype, macro, and struct definition updates across many headers can introduce compatibility regressions if consumers or arch-specific sysdeps lag.
- Build reproducibility risk:
  - numerous `Makerules`/`Makeconfig`/`configure.in` changes in the same period increase risk of platform-specific breakage and ordering/race bugs.
- Versioning/link risk:
  - simultaneous introduction of many `*.map` files and loader/version-interface changes can break shared-object symbol resolution if inconsistently wired.
- Cross-arch divergence risk:
  - high volume of architecture-specific assembly/sysdeps additions (`arm`, `powerpc`, `sparc`, `m68k`, `alpha`) means behavior may differ silently by target.
- ChangeLog quality risk indicators in this slice:
  - visible typographical anomalies (for example `sydsdeps/...`) suggest occasional entry noise and need for corroboration in neighboring context/source.

## Unresolved / Cross-Chunk References
- Start-of-chunk unresolved context:
  - first visible line is continuation text (`direntry.h: Likewise.`), so antecedent file/action is in previous chunk (`00001`).
- End-of-chunk unresolved context:
  - final lines terminate mid-Makefile item (`\t($(inst_in`), which continues in next chunk (`00003`).
- “Likewise” chain dependency:
  - this chunk contains many shorthand “Likewise.” bullets; interpretation depends on immediately preceding bullets that may lie across chunk boundaries.
- Notable incomplete/possibly typo entries:
  - `sydsdeps/unix/sysv/linux/netinet/in.h` appears in one bullet and should be treated as probable typo requiring adjacent-context confirmation.

## Representative Evidence Anchors (within this chunk)
- First complete date header in chunk: `1997-06-20 17:59 ...`
- API-related anchor lines include entries such as:
  - `math/math.h: Change prototypes for rinttol/roundtol.`
  - `argp/argp.h (ARGP_KEY_ARGS, ARGP_KEY_FINI): New macros.`
  - `sysdeps/unix/sysv/linux/socketbits.h: Add new macros CMSG_SPACE, CMSG_LEN, CMSG_ALIGN ...`
  - `dirent/dirent.h: Add prototype for versionsort.`
  - `sysdeps/unix/sysv/linux/netinet/in.h: Add struct ipv6_pktinfo.`
  - `elf/elf.h: Add types and macros for versioning.`
- Build-system anchor lines include entries such as:
  - `Makefile: Pass PARALLELMFLAGS to sub-makes.`
  - `Makefile.in: Mention PARALLELMFLAGS and pass to main Makefile.`
  - `Makefile: Set install-others, not install_others.`

## Notes for Merger Stage (Do Not Merge Here)
- This report is strictly chunk-local for `00002`.
- Per-file merged conclusions should be produced only by the wrapper/merge phase after all chunk reports are reconciled.

### Chunk 3: `chunk-962628517c4f-00003-of-00003`

# Chunk Research Report

- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.7`
- Byte range: `524288-530777`
- Worker slot: `12`
- Chunk id: `chunk-962628517c4f-00003-of-00003`

## Scope and Method
- Parsed only the specified byte slice and extracted visible ChangeLog entries/items present inside this window.
- Because this is a historical ChangeLog segment, findings describe recorded changes (not current code state).

## Visible Structure
- Decoded bytes in slice: `6489`
- Visible lines: `187`
- Date headers detected: `16`
- Date header samples:
  - `1997-01-30 18:29  Richard Henderson  <richard@atheist.tamu.edu>`
  - `1997-01-30 03:24  Ulrich Drepper  <drepper@cygnus.com>`
  - `1997-01-30 00:27  Fila Kolodny  <fila@ibi.com>`
  - `1997-01-29 16:16  Fila Kolodny  <fila@ibi.com>`
  - `1997-01-28 23:42  Andreas Schwab  <schwab@issan.informatik.uni-dortmund.de>`
  - `1997-01-29 04:30  Ulrich Drepper  <drepper@cygnus.com>`
  - `1997-01-28 10:51  Richard Henderson  <rth@tamu.edu>`
  - `1997-01-28 12:16  Andreas Jaeger  <aj@arthur.pfalz.de>`
  - `1997-01-28 20:13  Fila Kolodny  <fila@ibi.com>`
  - `1997-01-28 04:23  Ulrich Drepper  <drepper@cygnus.com>`
  - `1997-01-28 02:38  Ulrich Drepper  <drepper@cygnus.com>`
  - `1997-01-27 17:34  Thorsten Kukuk <kukuk@weber.uni-paderborn.de>`
- Itemized `* file(...)` change bullets detected: `84`
- Unique file paths referenced in bullets: `81`
- File path samples:
  - `malloc/malloc.c`
  - `sysdeps/alpha/dl-machine.h`
  - `sysdeps/i386/elf/start.S`
  - `Makefile`
  - `misc/bsd-compat.c`
  - `misc/efgcvt.c`
  - `misc/efgcvt_r.c`
  - `misc/error.c`
  - `misc/error.h`
  - `misc/fstab.c`
  - `misc/init-misc.c`
  - `misc/lsearch.c`
  - `misc/mntent.c`
  - `misc/qefgcvt.c`
  - `misc/qefgcvt_r.c`
  - `nss/databases.def`
  - `nss/db-Makefile`
  - `nss/ethers-lookup.c`
  - `nss/hosts-lookup.c`
  - `nss/netgrp-lookup.c`
  - `nss/nsswitch.h`
  - `nss/proto-lookup.c`
  - `nss/rpc-lookup.c`
  - `nss/service-lookup.c`
  - `nss/nss_db/db-netgrp.c`

## Visible APIs / Interfaces
- Extracted symbol/interface tokens from parenthesized clauses: `23`
  - `MAGICBYTE`
  - `_start`
  - `in this case also test for __USE_POSIX`
  - `install-others`
  - `$(common-objpfx`
  - `..`
  - `NSS_SHLIB_REVISION`
  - `__nss_shlib_revision`
  - `nss_initilized`
  - `nss_lookup_function`
  - `CFLAGS-dl-load.c`
  - `malloc`
  - `VERSION`
  - `__malloc_initialized`
  - `CFLAGS-dl-reloc.c`
  - `fixup`
  - `ELF_MACHINE_RUNTIME_TRAMPOLINE`
  - `weak_variable`
  - `__malloc_initialize_hook`
  - `__free_hook`
  - `__malloc_hook`
  - `__realloc_hook`
  - `__memalign_hook`
- API-relevant change bullets (sample):
  - `* malloc/malloc.c (MAGICBYTE): Use cast to size_t instead of unsigned to prevent warnings on 64 bit systems. Reported by Paul Wouters <paul@xtdnet.nl>.`
  - `* sysdeps/i386/elf/start.S (_start): Align stack pointer to double word boundary before pushing args for main.  This way we don't get penalties for misaligned memory accesses.  Reported by Edward Seidl <seidl@janed.com>.`
  - `* nss/nsswitch.h: Likewise.`
  - `* nss/nss_db/db-netgrp.c: Likewise.`
  - `* nss/nss_files/files-grp.c: Likewise.`
  - `* nss/nss_files/files-hosts.c: Likewise.`
  - `* nss/nss_files/files-network.c: Likewise.`
  - `* nss/nss_files/files-proto.c: Likewise.`
  - `* nss/nss_files/files-pwd.c: Likewise.`
  - `* nss/nss_files/files-rpc.c: Likewise.`
  - `* nss/nss_files/files-service.c: Likewise.`
  - `* nss/nss_files/files-spwd.c: Likewise.`
  - `* shadow/shadow.h: Don't use __USE_REENTRENT.  All code must be prepared to be running in a multi-threaded environment.  Change to __USE_MISC unless the function is defined in POSIX.1 (in this case also test for __USE_POSIX).`
  - `* string/string.h: Likewise.`
  - `* sunrpc/Makefile (install-others): Add rpcsvc/bootparam_prot.h only if not cross compiling.`
  - `* nss/nss.h (NSS_SHLIB_REVISION): Turn it into a const variable.`
  - `* nss/nssswitch.c (__nss_shlib_revision): New variable.  Initialize to the revision found for LIBNSS_FILES_SO. (nss_initilized): Removed.  It was tested but never set. (nss_lookup_function): Don't treat NSS_SHLIB_REVISION as a literal.`
  - `* config.make.in (malloc): Remove.`
  - `* nis/rpcsvc/yp_prot.h: Correct definitions and types in file so that it works with yp.h.`
  - `* malloc/malloc.h (__malloc_initialized) [_LIBC]: Define as __libc_malloc_initialized so that this variable is not shared with other users of GNU malloc. Suggested by Martin von Löwis <martin@mira.isdn.cs.tu-berlin.de>.`

## Config / Build / Platform Data Signals
- Build/config/platform-related bullets (sample):
  - `* sysdeps/alpha/dl-machine.h: Revert check for broken gas.  By default we assume it works.`
  - `* sysdeps/i386/elf/start.S (_start): Align stack pointer to double word boundary before pushing args for main.  This way we don't get penalties for misaligned memory accesses.  Reported by Edward Seidl <seidl@janed.com>.`
  - `* Makefile: Correct *my* changes of Richards patch of 1997-01-28 10:51. Patch by HJ Lu.`
  - `* nss/db-Makefile: Likewise.`
  - `* sysdeps/i386/init-first.c: Likewise.`
  - `* sysdeps/unix/i386/sysdep.S: Likewise.`
  - `* sysdeps/generic/crypt.h: Likewise.`
  - `* sysdeps/unix/sysv/linux/errnos.h: Likewise.`
  - `* sunrpc/Makefile (install-others): Add rpcsvc/bootparam_prot.h only if not cross compiling.`
  - `* sysdeps/posix/sigpause.c: Include <stddef.h> to get definition of NULL.`
  - `* sysdeps/posix/sigwait.c: Likewise.`
  - `* Makeconfig ($(common-objpfx)config.make): Depend on $(..)config.make.in.`
  - `* sunrpc/Makefile: Don't generate headers derived from .x files when crosscompiling.`
  - `* Makefile: Generate gnu/lib-names.h in before-compile.`
  - `* shlib-versions: Tag all alpha-linux shlibs with a .1 "minor" not just libc.  Except instead of ld.so.1.1 use ld-linux.so.2.`
  - `* sysdeps/unix/sysv/linux/alpha/ieee_set_fp_control.S: Typo in ldgp.`
  - `* elf/Makefile (CFLAGS-dl-load.c): Use += to not override the definition.`
  - `* config.make.in (malloc): Remove.`
  - `* version.h (VERSION): Bump to 2.0.1.`
  - `* sysdeps/unix/sysv/linux/i386/clone.S: Correct handling of new stack.`
- Data-structure/table/charmap-like bullets (sample):
  - `* nss/nss.h (NSS_SHLIB_REVISION): Turn it into a const variable.`
  - `* posix/getopt.c: Handle another problem introduced by the nonoption_flags array.  We must be able to work with reordered argv arrays.  Reported by Andreas Schwab.`

## Control-Flow and Behavioral Notes
- Behavioral/control-flow-affecting bullets (sample):
  - `* sysdeps/alpha/dl-machine.h: Revert check for broken gas.  By default we assume it works.`
  - `* sysdeps/i386/elf/start.S (_start): Align stack pointer to double word boundary before pushing args for main.  This way we don't get penalties for misaligned memory accesses.  Reported by Edward Seidl <seidl@janed.com>.`
  - `* misc/error.c: Likewise.`
  - `* misc/error.h: Likewise.`
  - `* sunrpc/Makefile (install-others): Add rpcsvc/bootparam_prot.h only if not cross compiling.`
  - `* sunrpc/Makefile: Don't generate headers derived from .x files when crosscompiling.`
  - `* Makefile: Generate gnu/lib-names.h in before-compile.`
  - `* sysdeps/unix/sysv/linux/getdents.c: Don't write beyond buffer limits, correctly take structure padding into account, use correct offset when resetting the stream, change heuristic to assume an average name length of 14 characters.`

## Dependencies and Coupling
- Dependency/platform linkage signals (sample):
  - `* malloc/malloc.c (MAGICBYTE): Use cast to size_t instead of unsigned to prevent warnings on 64 bit systems. Reported by Paul Wouters <paul@xtdnet.nl>.`
  - `* misc/bsd-compat.c: Update copyright.`
  - `* nss/databases.def: Likewise.`
  - `* nss/db-Makefile: Likewise.`
  - `* nss/ethers-lookup.c: Likewise.`
  - `* nss/hosts-lookup.c: Likewise.`
  - `* nss/netgrp-lookup.c: Likewise.`
  - `* nss/nsswitch.h: Likewise.`
  - `* nss/proto-lookup.c: Likewise.`
  - `* nss/rpc-lookup.c: Likewise.`
  - `* nss/service-lookup.c: Likewise.`
  - `* nss/nss_db/db-netgrp.c: Likewise.`
  - `* nss/nss_files/files-grp.c: Likewise.`
  - `* nss/nss_files/files-hosts.c: Likewise.`
  - `* nss/nss_files/files-network.c: Likewise.`
  - `* nss/nss_files/files-proto.c: Likewise.`
  - `* nss/nss_files/files-pwd.c: Likewise.`
  - `* nss/nss_files/files-rpc.c: Likewise.`
  - `* nss/nss_files/files-service.c: Likewise.`
  - `* nss/nss_files/files-spwd.c: Likewise.`
- Coupling observation: changes span multiple subsystems/files listed above, suggesting cross-directory coordination through libc internal interfaces and build rules.

## Risk Notes (from visible bullets only)
- Risk-indicating bullets (sample):
  - `* sysdeps/alpha/dl-machine.h: Revert check for broken gas.  By default we assume it works.`
  - `* misc/bsd-compat.c: Update copyright.`
- General ChangeLog risk interpretation for this slice: historical fixes may involve ABI compatibility, platform-specific behavior, and regression-sensitive library internals; verify against neighboring chunks and actual source revisions before actioning.

## Unresolved / Cross-Chunk References
- Chunk begins mid-stream (no date header at first line), so the first visible entry may be incomplete and depend on prior chunk context.
- Chunk ends without an explicit boundary marker for the final entry; tail content may continue in adjacent context.
- Any file/function names listed without full rationale in this slice should be resolved against prior/following chunk entries for complete intent.

## Raw Entry Samples
- `* malloc/malloc.c (MAGICBYTE): Use cast to size_t instead of unsigned to prevent warnings on 64 bit systems. Reported by Paul Wouters <paul@xtdnet.nl>.`
- `* sysdeps/alpha/dl-machine.h: Revert check for broken gas.  By default we assume it works.`
- `* sysdeps/i386/elf/start.S (_start): Align stack pointer to double word boundary before pushing args for main.  This way we don't get penalties for misaligned memory accesses.  Reported by Edward Seidl <seidl@janed.com>.`
- `* Makefile: Correct *my* changes of Richards patch of 1997-01-28 10:51. Patch by HJ Lu.`
- `* misc/bsd-compat.c: Update copyright.`
- `* misc/efgcvt.c: Likewise.`
- `* misc/efgcvt_r.c: Likewise.`
- `* misc/error.c: Likewise.`
- `* misc/error.h: Likewise.`
- `* misc/fstab.c: Likewise.`
- `* misc/init-misc.c: Likewise.`
- `* misc/lsearch.c: Likewise.`
- `* misc/mntent.c: Likewise.`
- `* misc/qefgcvt.c: Likewise.`
- `* misc/qefgcvt_r.c: Likewise.`
- `* nss/databases.def: Likewise.`
- `* nss/db-Makefile: Likewise.`
- `* nss/ethers-lookup.c: Likewise.`
- `* nss/hosts-lookup.c: Likewise.`
- `* nss/netgrp-lookup.c: Likewise.`
- `* nss/nsswitch.h: Likewise.`
- `* nss/proto-lookup.c: Likewise.`
- `* nss/rpc-lookup.c: Likewise.`
- `* nss/service-lookup.c: Likewise.`
- `* nss/nss_db/db-netgrp.c: Likewise.`
- `* nss/nss_files/files-grp.c: Likewise.`
- `* nss/nss_files/files-hosts.c: Likewise.`
- `* nss/nss_files/files-network.c: Likewise.`
- `* nss/nss_files/files-proto.c: Likewise.`
- `* nss/nss_files/files-pwd.c: Likewise.`
