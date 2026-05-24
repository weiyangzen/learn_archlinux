# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.5

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.5`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.5/chunk-de555a5d0b4c-00001-of-00002_research.md` |
| 2 | 262144-418445 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.5/chunk-de555a5d0b4c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-de555a5d0b4c-00001-of-00002`

# Chunk Research Report

- Worker slot: 8
- Chunk id: `chunk-de555a5d0b4c-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.5`
- Byte range: `0-262144`
- Scope note: analysis is limited to this byte range only.

## 1) What this chunk contains

This chunk is a historical GNU libc changelog segment covering entries from **Thu Sep 28 1995** through **Tue Jun 18 1996** (in reverse chronological order as recorded), with heavy activity in:

- `sysdeps/*` (platform/syscall glue and per-arch implementation)
- `elf/*` (dynamic loader/runtime linker)
- `hurd/*` (GNU Hurd integration)
- `stdio-common/*`, `stdlib/*`, `string/*`, `locale/*`, `time/*`
- build/packaging files: `Makefile`, `Makeconfig`, `Makerules`, `rpm/*`, `Dist`

Observed churn markers inside the chunk:

- `New file.` lines: 215
- `File removed.` lines: 343
- `Moved` lines: 75
- rewrite/fix-oriented lines are frequent (`Rewritten`/`Fix ...`).

The content is declarative changelog text (not source code bodies), but it exposes API surfaces, build knobs, and runtime behavior changes.

## 2) Visible APIs, ABIs, and interface surface

## 2.1 Dynamic loader / ELF interfaces

Frequent interface and behavior changes are logged for:

- `elf/link.h` structure/prototype evolution:
  - `struct link_map` updates (e.g., `l_loader`, `l_global`, `l_entry`, type refinements).
  - declarations for `_dl_*` routines expanded/adjusted (e.g., `_dl_open`, `_dl_close`, `_dl_relocate_object`, `_dl_lookup_symbol`, `_dl_sysdep_message`, `_dl_pagesize`).
- Loader/runtime functions changed in calling conventions and control logic:
  - `_dl_map_object`, `_dl_map_object_from_fd`, `_dl_open`, `_dl_init_next`, `_dl_relocate_object`, `_dl_lookup_symbol`, `dl_main`, `dlopen`, `dlclose`, `dlsym`.
- Wordsize-independent ELF macro migration:
  - migration from direct `Elf32_*` usage to `ElfW(...)`/`ELFW(...)` style.
- `elf/elf.h` additions for architecture/format constants and types:
  - symbol/section/processor constants and type definitions.

Implication: this period contains meaningful ABI/runtime-linker contract movement; downstream assumptions tied to internal loader structures can break.

## 2.2 System-call and libc wrapper interfaces

The chunk records broad wrapper/interface refactoring, including:

- Introduction of `__`-prefixed internal wrappers in several syscall-related paths (`__open`, `__close`, `__mmap`, `__mprotect`, etc.).
- Transition of stat-family entry points toward versioned/internal forms (`xstat`, `fxstat`, `lxstat`, `xmknod` related transitions).
- Linux syscall list updates (`syscalls.list`, e.g., `swapon` parameters, additional syscall checks in configure logic).

Implication: internal symbol naming and syscall trampoline paths are actively changing; compatibility for low-level consumers is sensitive.

## 2.3 POSIX/GNU exposed APIs and headers

Notable public/semipublic interface-related changes include:

- `posix/glob.c` + `glob.h`: support for `GLOB_ALTDIRFUNC`, `GLOB_BRACE`, `GLOB_TILDE`, `GLOB_NOMAGIC`, and `glob_t` member additions.
- stdio scanning/formatting behavior fixes in `vfscanf.c`, `vfprintf.c`, `printf_fp.c` (input parsing and output correctness changes).
- time APIs/behavior updates:
  - `mktime` rewrite, leap-second correctness focus.
  - `__mktime_internal` signature change (offset arg noted).
- `fpu_control` header/source reorganization across architectures.
- added/adjusted headers in build lists (`sys/swap.h`, `sys/mount.h`, `sys/mman.h` interactions, etc.).

Implication: user-visible behavior for `glob`, `scanf`, `printf`, and time conversion can differ across revisions in this period.

## 3) Configuration, build, packaging, and data surfaces

## 3.1 Build-system knobs and flow

Many entries adjust core build machinery:

- `Makeconfig`, `Makerules`, top-level/subdir `Makefile` targets/variables.
- linker flags and runtime paths:
  - `rpath`, `rpath-link`, `config-LDFLAGS`, `sysdep-LDFLAGS`, `link-libc`, `+link` handling.
- `distinfo` target restructuring and distribution variable updates.
- `elfobjdir`, shared-library build/install target movement.

Risk: subtle build-order and link-line regressions are plausible due to repeated target/variable rewiring.

## 3.2 Packaging/release process

- New/updated `rpm/*` infrastructure (`rpm/Makefile`, template/rpmrc handling, install lists).
- Version and shlib metadata updates (`version.h`, `shlib-versions`).

Risk: packaging output naming/layout changed repeatedly; reproducibility of historical packaging scripts is fragile.

## 3.3 Localization/timezone/data files

- timezone source updates (`time/northamerica`, `tzset`/`tzfile` behavior around empty/colon-prefixed TZ).
- internationalization addition wave (e.g., `intl` directory introduction from gettext merge).
- locale build/module changes (hash module naming, distribution lists).

Risk: runtime locale/tz behavior depends on data and parser assumptions that were changing during this interval.

## 4) Control-flow and runtime behavior changes (as described)

Although this is changelog prose, multiple entries clearly indicate control-flow modifications:

- Dynamic loader state sequencing:
  - object mapping/dependency traversal order and marking logic in `_dl_map_object_deps`.
  - initialization sequencing in `_dl_init_next` and debug-state initialization paths.
  - behavior of `dl_main` with `--list`, static-link detection text paths, and map-chain handling.
- Error/unwind/resource flow fixes:
  - closing FDs on error paths in loader mapping functions.
  - null-return/error propagation behavior in object creation/loading.
- Hurd signal/thread control-flow:
  - `_hurd_internal_post_signal` delivery/suspend/resume path fixes.
  - deadlock workaround notes in `fork`/signal interactions.
  - RPC restart/reply ordering adjustments.
- Memory/control paths:
  - malloc/realloc initialization and safety checks.
  - mmap/mprotect usage and flags consistency changes.

## 5) Dependencies and platform coupling visible in the chunk

Strongly visible dependency axes:

- Kernel/header coupling:
  - checks and assumptions around Linux header versions and syscall metadata.
- Platform-specific sysdeps:
  - Linux, GNU Hurd/Mach, BSD/SYSV variants, and per-arch (`i386`, `m68k`, `alpha`, `mips`, `sparc`) specialization.
- Toolchain/build utilities:
  - linker behavior flags, assembler/C source transitions, and generated syscall glue scripts.
- External project integration:
  - gettext merge indications (`intl`), split of `libelf` into separately distributed package.

## 6) Risk notes for maintainers/research consumers

## 6.1 High-risk technical zones in this chunk

- Runtime linker internals (`elf/*`) changed heavily and repeatedly.
- Signal handling and thread/RPC coordination (`hurd/*`) includes deadlock/race-related fixes.
- stdio parser correctness (`vfscanf`) saw multiple bugfix rounds, suggesting prior parsing corner-case instability.
- stat/syscall wrapper migrations imply compatibility hazards for low-level call sites.

## 6.2 Changelog-specific interpretation risks

- Entries are concise and assume surrounding file context; they do not show final code states.
- Some entries describe moves/removals without full rationale in-place.
- Multiple entries update the same symbols; intent can only be fully reconstructed with source snapshots.

## 7) Unresolved or cross-chunk references

Forward unresolved items due to chunk boundary:

1. The final entry is truncated at line tail in this byte range:
   - `* Makefile (subdirs): Add in`
   - Completion is expected in `chunk-de555a5d0b4c-00002-of-00002`.
2. Any causal chain that continues past the cutoff (especially near late Sep 1995 entries) requires chunk 2 confirmation.

No backward unresolved boundary at start of this chunk was observed; it begins cleanly at a full dated entry (`Tue Jun 18 1996 ...`).

## 8) Quick index of major themes in this chunk

- ELF/rtld architecture and interface refactoring.
- Sysdeps syscall wrapper modernization and large assembly-to-C/file-layout cleanup.
- Hurd signal/fork/RPC correctness fixes.
- Build/link/install rule restructuring (`Makeconfig`/`Makerules`/`Makefile`).
- stdio parsing/formatting bugfix iterations.
- timezone/locale/gettext data and module integration changes.

### Chunk 2: `chunk-de555a5d0b4c-00002-of-00002`

# Chunk Research Report

- Worker slot: 12
- Chunk id: `chunk-de555a5d0b4c-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.5`
- Byte range: `262144-418445`
- Scope note: analysis is limited to this byte range only.

## 1) What this chunk contains

This chunk covers historical GNU libc changelog entries primarily from **Dec 1994 through Sep 1995** (reverse chronological changelog order). It begins mid-entry (the first visible token is `tl.`), then runs through many full dated entries and ends with:

- `See ChangeLog.4 for earlier changes.`

Observed churn markers in this chunk text:

- `New file.`: 142
- `File removed.`: 134
- `Renamed to`: 152
- `Rewritten`: 13
- `Likewise.`: 639
- `* ...` entry lines: 1932

The content is changelog prose, but it exposes substantial API/ABI, build, and runtime-control changes.

## 2) Visible APIs, ABIs, and data/config surfaces

## 2.1 ELF / dynamic linking interfaces

A major theme is early ELF runtime-linker introduction and iterative fixes:

- Runtime linker brought in with new files and interfaces under `elf/*`:
  - `elf/dl-load.c`, `elf/dl-reloc.c`, `elf/dl-lookup.c`, `elf/rtld.c`, `elf/dlopen.c`, `elf/dlsym.c`, `elf/link.h`, etc.
- Control variables and entry conventions evolved:
  - `_dl_skip_args` introduced in place of older `rtld_command` behavior.
  - `_dl_sysdep_start` behavior changed (returning user entry, default user entry setup, auxv handling details).
- Low-level machine hooks added/changed:
  - `sysdeps/i386/dl-machine.h`, `sysdeps/i386/dl-runtime.c`, and related relocation/bootstrap logic.
- ELF metadata/header evolution:
  - `elf/elf.h` introduces/fixes constants/macros (`ELFMAG`, `SELFMAG`, `DT_NUM`, `STN_UNDEF`/`SHN_UNDEF` corrections).
  - `elf/libelf.h` and `elf/elf_hash.c` added.

Implication: this range captures foundational ABI/runtime-linker behavior shifts; internal loader contracts are volatile throughout.

## 2.2 Public libc API surface (declared or behaviorally changed)

Notable visible API additions/adjustments include:

- Reentrant and thread-friendlier interfaces:
  - `ttyname_r`, `strerror_r`, `random_r`, `drand48_*_r` family, `efgcvt_r`, `hsearch_r`.
  - `gmtime_r`, `localtime_r` declared/aliased; internal helpers `__gmtime_r`, `__localtime_r` introduced.
- Search/containers and utility APIs:
  - `hsearch`, `tsearch` integration; `misc/search.h` added.
  - `dirfd` introduced and wired into `DIR` internals.
  - `euidaccess` introduced.
- SysV IPC surface added in tree:
  - `sysvipc/*` headers and stubs (`msg*`, `sem*`, `shm*`, `ftok`, `key_t`, `union semun`).
- Networking/resolver surface changes:
  - resolver/netdb files moved/updated from BIND snapshots.
  - socket/address structure consolidation via `sockaddrcom.h` and `__SOCKADDR_COMMON` macro usage.
- Misc declarations/features:
  - `profil`, `revoke`, `ttyslot`, `daemon`, `strtoq`, `strtouq`, `a64l`, `l64a`, `remove` visible in this period.

## 2.3 Symbol/ABI namespace strategy

A large refactor in this chunk introduces broad weak-alias policy and `__`-internal naming normalization:

- `libc-symbols.h` introduced and then expanded.
- Massive renaming of implementation files from `__foo` forms to canonical names with weak aliases.
- Legacy symbol alias helper files removed in bulk after migration.
- Stub warning mechanism standardized (`stub_warning`, retirement of old `gnu-stabs.h` patterns).

Implication: ABI continuity is maintained via aliases, but source-level symbol ownership and file layout changed drastically.

## 2.4 Locale, i18n, and time/tz data surfaces

- Locale system overhaul appears in this chunk:
  - new locale data-file model (`localeinfo`, `langinfo`, `loadlocale`, `lc-*` modules, `categories.def`, `C-*` locale data files).
  - `setlocale`, `localeconv`, `nl_langinfo` behavior tied to new `_NL_CURRENT` access paths.
- Timezone dataset refreshes and parser/runtime corrections:
  - multiple ADO data imports (`94h`, `95b`, `95e`, `95h`, etc.).
  - `tzfile` and `mktime` correctness work including leap-second and transition-flag handling.

## 2.5 Build/config and packaging knobs

This chunk includes heavy build-system rework and config-surface changes:

- `configure.in` gains/changes checks/options for:
  - ELF, weak symbols, assembler directives (`.set`, global/type directives), profiling/syscalls, fp options.
- `Makeconfig`/`Makerules` refactors:
  - multi-flavor object/library builds (`.o/.so/.po/.go` style families), install target restructuring, `LDFLAGS-*` refinements.
- csu/startup object strategy rewritten:
  - `csu/Makefile`, `initfini.c`, preinit/postinit/start object flow updates.
- packaging/distribution mechanics changed repeatedly:
  - generated file handling, `distclean` behavior, distribution lists, CVS-guarded automation.

## 3) Control flow and runtime behavior changes

Even as changelog prose, many entries describe concrete control-flow changes:

- Loader startup and execution handoff:
  - startup arg skipping behavior (`_dl_skip_args`) and executable `link_map` ordering adjustments.
  - i386 startup/init-first rewrites for ELF/PIC startup sequence correctness.
- Relocation and symbol resolution logic:
  - `_dl_lookup_symbol` behavior changes (weak handling, NOSELF-style logic in this era).
  - relocation callbacks/signatures and self-relocation corner cases updated.
- Signal/RPC/thread handling on Hurd:
  - repeated redesign of interruptible RPC behavior, cancellation, signal posting, and critical-section locking.
  - shift to spin-lock-oriented sigstate handling and more explicit state transitions for suspend/resume/traced paths.
- stdio parsing/formatting flow:
  - `vfprintf` and `vfscanf` underwent repeated correctness passes (%' grouping, precision/width behavior, positional args, `%m`, `%s` bounds).
- Memory allocator flow:
  - malloc/realloc internal split (`_malloc_internal`, `_realloc_internal`), hook points, recursion/heapinfo relocation logic, extra block handling.

## 4) Dependencies and coupling visible in this chunk

Key dependency axes:

- Kernel/OS coupling:
  - heavy per-OS/per-arch sysdeps activity (Linux, Hurd/Mach, BSD/SYSV variants; i386/mips/sparc/alpha).
- External upstream code/data imports:
  - resolver from BIND snapshots; timezone data from ADO; BSD utility code (e.g., profiling and util components).
- Toolchain feature dependency:
  - assembler directive support, weak symbol support, ELF linker behavior, PIC/GOT conventions.

## 5) Risks and maintenance concerns

## 5.1 High-risk technical zones in this chunk

- ELF runtime linker bootstrap/relocation code was introduced and immediately iterated.
- Hurd signal/cancellation/RPC sequencing changed frequently, indicating race/deadlock-prone territory.
- Namespace/alias migration (`__foo` to weak-aliased canonical names) is broad and easy to regress if partially applied.
- Locale and stdio numeric/grouping/parsing rewrites imply historical edge-case instability.

## 5.2 Build/release risk

- Build graph and install rules were reworked repeatedly in this window.
- Generated-file and cleanup policy changed often; reproducing period-specific builds requires matching rule-era assumptions.

## 6) Unresolved cross-chunk references

1. Start-of-chunk truncation:
- This chunk begins mid-line (`tl.`) and continues an in-progress entry.
- Full context for the first visible entry is in `chunk-de555a5d0b4c-00001-of-00002`.

2. Intra-file backward pointer:
- The end states `See ChangeLog.4 for earlier changes.`
- That is outside this file/chunk scope and remains an external historical dependency.

3. High-volume “Likewise” chains:
- Many entries compress details by reference ("Likewise.") across large file lists.
- Precise per-file semantics require source snapshots, not changelog text alone.

## 7) Condensed theme index

- ELF/dynamic-linker bring-up and stabilization.
- Massive symbol/filename normalization with weak aliases.
- Hurd signal/RPC/thread cancellation control-flow redesign.
- Locale system redesign and ongoing stdio/time correctness fixes.
- SysV IPC and Linux sysdeps expansion.
- Build-system and startup-object architecture refactors.
