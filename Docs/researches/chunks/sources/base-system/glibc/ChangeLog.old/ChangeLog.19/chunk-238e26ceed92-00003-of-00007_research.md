# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.19`
- Chunk id: `chunk-238e26ceed92-00003-of-00007`
- Byte range: `524288-786432`
- Analysis constraint: only this byte range was inspected.

## Boundary And Continuity Notes
- The chunk begins mid-entry with continuation bullets (`: Likewise.`), then immediately shows math-function redirection/cleanup bullets.
- The chunk ends mid-entry at:
  - `* dirent/scandir-tail.c: Use scandir-tail-common.c.`
  - followed by truncated token `(__`
- Visible dated entries in this chunk run from `2018-09-27` down to `2018-04-20`.
- Quantitative snapshot from this slice:
  - Date headers: `401`
  - File-touch bullets: `3150`
  - Distinct BZ ids referenced: `99`

## High-Level Themes In This Chunk
- Math wrapper/redirect consolidation (`round`, `trunc`, `ceil`, `floor` families), including `MATH_REDIRECT` use and removal of architecture-specific `__round*`/`__trunc*` helper macros.
- Linux header decomposition/unification work:
  - `bits/mman-map-flags-generic.h`, `bits/mman.h` reorganization.
  - major `sys/procfs.h` split into `bits/procfs*.h` headers across many architectures.
- Time conversion correctness hardening:
  - `mktime`/`timegm` sync from gnulib and overflow-focused refactor (`BZ #23603`, `#16346`).
- Large architecture/layout maintenance:
  - PowerPC64 directory split/rehome (`powerpc64le` to `powerpc64/le`, introduction of `powerpc64/be` layout).
  - tile architecture support removal from glibc tree and build-many configs.
- ABI and tooling churn:
  - massive `*.abilist` updates (broad architecture matrix), including absolute-symbol handling changes.
  - build/test scripting updates (`conform` perl to python, version-generation rule movement).
- API evolution and cleanup:
  - `ustat` headers/source removal/deprecation path.
  - `ptrace` seccomp metadata additions.
  - 64-bit dirent/scandir aliasing cleanups using `_DIRENT_MATCHES_DIRENT64`.

## Visible APIs / Config / Data

### Public/externally visible API surface
- `sys/ptrace.h` additions:
  - `PTRACE_SECCOMP_GET_METADATA` constant added for multiple arch headers.
  - `struct __ptrace_seccomp_metadata` added in `bits/ptrace-shared.h`.
- `elf/elf.h`:
  - `NT_PPC_PKEY` macro added.
- `ustat` deprecation/removal path:
  - `bits/ustat.h`, `misc/ustat.h`, `misc/sys/ustat.h` removed.
  - `__ustat` renamed to compatibility-only `__old_ustat` path.
- Locale data updates (user-visible formatting/data behavior):
  - e.g., `it_IT`, `it_CH`, `hr_HR` locale field corrections.

### Build/configuration/data layout changes
- Linker capability configuration:
  - `have-textrel_ifunc` added in build config, gated tests (`tst-ifunc-textrel`) and relocation behavior update.
- Build-system rule migration:
  - Versions generation logic moved between `Makerules` and `Makeconfig`; `Versions.mk` rule introduced.
- Obsolete NIS/NSL policy:
  - `--enable-obsolete-nsl` documented as unavailable after 2.28 and makefile guard rails added.
- Script/tool migrations:
  - `conform/list-header-symbols.pl` removed; python replacements introduced.

### Internal API/data structure changes
- `mktime` internals:
  - `mktime_offset_t` type shifted to `long int` in headers/internals.
  - overflow-checking primitives and gnulib-derived helper structure introduced.
- iconv internals:
  - gconv path globals removed from headers and localized (`gconv_conf.c` static handling).
- procfs type/data normalization:
  - typed identifiers (`__pr_uid_t`, `__pr_gid_t`) and split headers (`procfs-prregset`, `procfs-id`, `procfs-extra`, `procfs.h`).

## Control Flow And Behavioral Changes
- Dynamic loader relocation path:
  - `_dl_relocate_object` updated to apply all required flags for `DT_TEXTREL` segments (not only read/write), affecting relocation-time memory protection behavior.
- Math call routing/control flow:
  - multiple math entry points are redirected to canonical symbol variants and call paths now prefer public round/trunc functions over private `__round*`/`__trunc*` helpers.
- `mktime/timegm` algorithmic behavior:
  - merged gnulib logic includes more systematic overflow handling, altered intermediate types, and adjusted conversion flow helpers.
- Linux syscall wrapper behavior:
  - `readahead` wrapper assumes syscall availability and uses standardized syscall helper macros (`INLINE_SYSCALL_CALL`, `SYSCALL_LL64`, alignment argument handling).
- dirent/scandir family behavior:
  - build and aliasing rules adjusted around `_DIRENT_MATCHES_DIRENT64`, changing which variant is compiled vs aliased.
- context-switch assembly correctness:
  - x86_64 `setcontext`/`swapcontext` restore pointer register use corrected (`%rdx` usage after syscall), reducing control-flow corruption risk.

## Dependencies And Coupling
- Heavy coupling between header splits and architecture-specific include stacks:
  - `bits/mman*`, `bits/procfs*`, and arch `sys/*.h` headers must stay synchronized.
- ABI-list changes are tightly coupled to script logic:
  - `scripts/abilist.awk` behavior changed (absolute symbols ignored) with corresponding bulk `*.abilist` churn.
- PowerPC directory migration has deep build coupling:
  - `Implies`, `configure*`, `Makefile`, and syscall/sysdeps trees moved in tandem across `powerpc64le`, `powerpc64/le`, and `powerpc64/be`.
- Tests were added alongside behavioral fixes, indicating dependency between code-path changes and regression coverage:
  - e.g., `tst-ifunc-textrel`, `tst-gethostid`, `tst-sigaction`, `tst-big-note`.

## Risks And Regression Hotspots
- Header split regressions:
  - procfs/mman decomposition across many architectures risks include-order/type drift and subtle ABI mismatches.
- Architecture migration risk (PowerPC64):
  - path moves and `Implies` graph rewrites can silently alter selected sysdeps or feature sets per endianness.
- ABI maintenance risk:
  - very large-scale abilist updates are error-prone and can hide accidental symbol visibility/version shifts.
- Math redirect refactors:
  - replacing private helper usage with redirected public variants may expose long-tail differences in edge-case floating behavior.
- Time conversion refactor risk:
  - gnulib merge for `mktime`/`timegm` is correctness-oriented but broad; platform-specific assumptions may regress if integration deltas are incomplete.
- Deprecation/removal risk:
  - `ustat` removal and tile support removal can break downstream consumers relying on legacy headers/config targets.

## Unresolved Cross-Chunk References
- Start boundary unresolved:
  - opening bullets are continuations from previous chunk (`00002`), so the parent entry header and some rationale are out-of-slice.
- End boundary unresolved:
  - final `2018-04-20` `dirent/scandir-tail` entry is truncated and continues into next chunk (`00004`).
- Several entries use long `Likewise.` chains; full semantics for each chain require adjacent bullets (usually present locally, but boundary chains are incomplete).

## Representative Notable Entries In This Slice
- `2018-09-25`: IFUNC text relocation capability gating and test addition (`BZ #20480`).
- `2018-09-25`: large Linux `procfs` header normalization/splitting effort.
- `2018-09-19`: `mktime`/`timegm` gnulib merge and type/overflow changes (`BZ #23603`, `BZ #16346`).
- `2018-09-19`: `strstr`/`strcasestr` availability-distance fix with new test (`BZ #23637`).
- `2018-05-04`: large architecture-wide abilist refresh tied to absolute symbol handling.
- `2018-04-27`: powerpc64 endianness directory split and `Implies` tree migration.
- `2018-04-27`: tile architecture removal from supported configurations.
- `2018-04-24`: ptrace seccomp metadata interface additions.
