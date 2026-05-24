# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.8

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.8`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.8/chunk-34707156b22d-00001-of-00002_research.md` |
| 2 | 262144-434938 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.8/chunk-34707156b22d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-34707156b22d-00001-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-34707156b22d-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.8`
- Byte range analyzed: `0-262144`
- Approx. decoded lines in range: `7623`
- Date span visible in this chunk: `1997-05-07` through `1998-08-11`
- Data type: historical GNU libc ChangeLog prose (not executable source)

## 1) What This Chunk Contains

This chunk is a chronological set of ChangeLog entries spanning many glibc subsystems. It records:
- API/symbol additions and renames
- header prototype changes
- symbol-versioning transitions
- architecture/sysdeps-specific fixes
- build-system changes (`Makefile`, `Makerules`, `configure.in`, `config.make.in`)
- runtime behavior fixes in loader, NSS, POSIX functions, libio, iconv, timezone, RPC, etc.

Because it is ChangeLog text, it describes code/config changes but does not include full implementations.

## 2) Visible APIs, Config, and Data

## 2.1 API and symbol-surface evolution (visible in entries)

Notable API-facing changes explicitly described in this chunk include:
- Large File Support expansion (64-bit variants), e.g.:
  - `glob64`, `globfree64`
  - `scandir64`, `alphasort64`, `versionsort64`
  - `statvfs64`, `fstatvfs64`
  - `__lseek64`, `__ftruncate` wiring and aliases
- Header prototype additions/namespace cleanup, e.g.:
  - `posix/unistd.h`: declarations including `__lseek64`, `__ftruncate` updates
  - `socket/sys/socket.h`: prototype for `__socket`
  - `libio/stdio.h`: declarations such as `__fdopen`, `__asprintf`
  - `wcsmbs/wchar.h`, `string/string.h`, `wctype/wctype.h`: internal symbol declarations and aliasing notes
- Alias model changes:
  - many functions moved to internal `__name` implementations with weak aliases for public names
  - recurring pattern in syscalls, stdio/libio, wchar/string, RPC/network paths

## 2.2 Symbol versioning / export control

This chunk heavily documents symbol export governance:
- Creation and rollout of many `*/Versions` files across subsystems.
- Transition away from monolithic `libc.map` (entry explicitly notes `libc.map: Removed` at one point in the migration sequence).
- Frequent `GLIBC_2.1` additions for newly exposed symbols.
- Follow-on map maintenance (adding/removing/renaming exports, including internal `__` symbols).

This is a major control surface for ABI compatibility and backward compatibility.

## 2.3 Build/config system surface

Frequent config/build touchpoints (high-frequency mentions):
- `Makerules`, `Makefile`, `Makeconfig`, `Rules`
- `configure.in`, `config.make.in`
- Per-subdir makefiles (`elf/Makefile`, `posix/Makefile`, `sunrpc/Makefile`, etc.)

Visible configuration themes:
- conditional versioning behavior (`versioning` checks)
- dependency graph refinements (what targets depend on map/version artifacts)
- generated artifacts and distribution manifest updates (`distribute`, `Versions.def`, scripts)

## 2.4 Data updates and platform constants

Entries indicate updates to externally sourced or constant-heavy data:
- timezone database refreshes (`timezone/backward`, `timezone/etcetera`, `timezone/europe` updated from `tzdata1998g`)
- iconv/charmap/conversion table and module changes (`iconvdata/*`, `iconv/*`)
- socket/domain/protocol constant additions/fixes (`AF_*`, `PF_*`, `SOL_*`) in Linux sysdeps headers

## 3) Control Flow and Behavioral Changes (as described)

Even though code bodies are not present, the log text clearly indicates behavior/control-flow adjustments in key routines:

- `posix/wordexp.c`:
  - parser flow updates in `parse_param` and `parse_dollars`
  - disambiguation between arithmetic expansion and command substitution
  - memory lifetime fix where block-allocated memory was referenced outside scope
  - field-splitting behavior corrections
  - `WRDE_NOSPACE` handling updates
- NSS/NSCD paths:
  - retry/read-position behavior when buffers are too small (`entidx` adjustment)
  - stricter errno behavior on read errors (`ENOENT` normalization in one path)
  - `nscd` SIGPIPE handling
- ELF runtime linker/loader (`elf/*`):
  - loader/debug I/O path changes (e.g., internal write function usage)
  - environment-variable processing and map/link behavior updates
- Signal/stack handling:
  - `sigaltstack`-related header/runtime changes, state flags usage (`SS_DISABLE`, `SA_ONSTACK` etc.)
- File/path/tempname flows:
  - temp-name/path search bugfixing and namespace/internal symbol shifts (`__path_search`, `__gen_tempname` references)

## 4) Dependency Signals

## 4.1 Internal subsystem coupling

This chunk shows strong cross-subsystem coupling, with especially high activity in:
- `sysdeps` (largest footprint)
- `iconvdata` / `iconv`
- `elf`
- `posix`
- `libio` / `stdio-common`
- `sunrpc`, `nis`, `nss`, `nscd`
- `manual` (documentation tracking behavior/API changes)

Implication: many entries are not isolated patches; they coordinate headers, implementation files, symbol maps, and tests simultaneously.

## 4.2 External/environmental dependencies

Visible dependencies include:
- Linux kernel/userspace ABI constants in sysdeps headers
- timezone upstream data releases
- architecture-specific assembly/syscall layers (alpha, sparc64, mips, powerpc, m68k, i386, Hurd/Mach)

## 5) Risks and Maintenance Hotspots Identified from This Chunk

Observed risk categories (inferred from repeated fix themes):
- ABI/export risks:
  - frequent symbol-map and `Versions` edits increase chance of export regressions or accidental ABI breaks.
- Alias/namespace risks:
  - widespread strong/weak alias changes can mis-wire symbol resolution if map/header/code drift.
- 64-bit/LFS migration risks:
  - dual 32/64 entrypoints and macros (`__USE_FILE_OFFSET64`) can desynchronize behavior.
- Parser/memory-safety risks:
  - repeated fixes in `wordexp`, regex/glob, and conversion paths indicate historically fragile logic.
- Arch divergence risks:
  - many architecture-specific sysdeps adjustments suggest potential behavior skew across targets.
- Error-path correctness risks:
  - explicit fixes around `errno`, short buffers, and signal behavior suggest prior edge-case instability.

## 6) Unresolved / Cross-Chunk References

This chunk ends mid-entry, so details are incomplete and must be resolved in chunk 2:
- Final visible line is truncated: `\t(parse_glo`
- The surrounding entry is in `posix/wordexp.c`; exact function name and full fix description continue beyond byte `262144`.

Additional cross-chunk follow-up likely needed for complete understanding of:
- continuation of late March 1998 entries
- any additional context for parser/wordexp fixes immediately following the truncation point

## 7) Practical Takeaway for Repository Research

For downstream synthesis, treat this chunk as high-signal evidence of a major period of:
- ABI versioning infrastructure transition (`libc.map` -> `Versions*` ecosystem)
- internal namespace/weak-alias normalization
- LFS/64-bit API surfacing
- broad bug-fix churn across loader, parsing, NSS/NSCD, and architecture-specific syscall layers

But retain uncertainty where entries are summary-only and especially where the tail is truncated.

### Chunk 2: `chunk-34707156b22d-00002-of-00002`

# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.8`
- Chunk: `chunk-34707156b22d-00002-of-00002`
- Byte range analyzed: `262144-434938`
- Nature of content: historical ChangeLog entries (mostly Jan-Mar 1998), not full code bodies.
- Boundary note: chunk starts mid-entry (first line is truncated) and ends before end-of-file, so some items are partial by definition.

## 1) High-level scope in this chunk

This chunk is heavily focused on:

- ELF dynamic loader/runtime linker (`elf/*`) internals: debug plumbing, symbol lookup behavior, library search path initialization, environment parsing, profiling hooks, security checks for preloaded DSOs.
- Linux sysdeps and ABI/versioning compatibility (`sysdeps/unix/sysv/linux/*`), especially i386/alpha/m68k/sparc/powerpc.
- Symbol version maps (`libc.map`, `libm.map`, `libnsl.map`, `libnss_*.map`) and symbol exposure/reordering.
- NSS/NSCD behavior and error/errno handling.
- POSIX/libio/math fixes with behavior changes and test additions.
- Build/configure/make-rule evolution (generation/clean rules, static/shared split, with-cvs behavior, ld.so link/install path handling).

## 2) Visible APIs, configuration knobs, and data structures

## 2.1 User-visible or externally consumed APIs/symbols (added/changed/exported)

- New exported/declared internals in maps and headers (selected, repeatedly referenced):
  - `__libc_start_main`
  - `_dl_debug_message`
  - `_dl_debug_impcalls`, `_dl_debug_fd`, `_dl_sysdep_output`
  - `_dl_global_scope`, `_dl_global_scope_end`
  - `_dl_lookup_symbol_skip`, `_dl_lookup_versioned_symbol`, `_dl_lookup_versioned_symbol_skip`
  - `_dl_map_object`, `_dl_map_object_deps`, `_dl_relocate_object`, `_dl_signal_error`, `_dl_init_next`, `_r_debug`
  - `__profile_frequency`, `__monstartup`, `_mcleanup`, `__getpagesize`
  - compatibility aliases/symbols: `__sbrk`, `__setpgid`, `__getpgid`, `_h_errno`, `_sys_nerr`, `sys_nerr`, `_sys_errlist`, `sys_errlist`
- `ffs` family refactor:
  - architecture implementations renamed around internal `__ffs`, with public `ffs` as weak alias.
  - `string/string.h` declares `__ffs`; map exports updated.
- `iconv` program introduced:
  - `iconv/iconv_prog.c` added; install rules adjusted.
- libc version reporting API:
  - `__gnu_get_libc_release`, `__gnu_get_libc_version` added, weak aliases without `__`; `include/gnu/libc-version.h` introduced.
- `argp` interface extended:
  - `struct argp` gains `domain` field; translation calls switched to `dgettext` with per-argp domain.
- `socket` header signature change:
  - `setsockopt` `optval` made `const` in `socket/sys/socket.h`.
- `stdio/libio` API split:
  - `_IO_getline` renamed/extended into `_IO_getline_info`; wrapper retained.
- Standard integer headers introduced in sysdeps hierarchy:
  - `sysdeps/generic/stdint.h`, `sysdeps/wordsize-32/stdint.h`, `sysdeps/wordsize-64/stdint.h`; `inttypes.h` adapted.

## 2.2 Runtime/environment/config knobs

- Loader/debug environment and parameters:
  - `LD_DEBUG` processing enhanced with additional categories (`libs`, `bindings`, `symbols`, implicit-calls related behavior).
  - `LD_DEBUG_OUTPUT` recognized; debug output redirected to opened file descriptor.
  - `LD_LIBRARY_PATH`, `LD_PRELOAD`, `LD_VERBOSE` handling moved toward single-pass env parsing.
  - `--library-path` support added for `ld.so` invocation and used by test/build scripts in place of `LD_LIBRARY_PATH` in some places.
  - `LD_PRELOAD` separator expanded to include `:`.
- Build/config knobs:
  - `with-cvs` / `--without-cvs` handling propagated across Makefiles.
  - msgfmt/gettext capability checks in `configure.in` tightened.
  - generation/clean behavior improved under `avoid-generated` and for versioned outputs.

## 2.3 Data structure and macro-level changes

- `struct link_map` additions:
  - `l_versyms` and `l_reloc_result` introduced/initialized/used for symbol versioning and profiling relocation caching.
- `struct r_search_path_elem` gets extra fields for load-path debug instrumentation.
- Linux signal translation bridge:
  - new `kernel_sigaction.h` definitions and conversion logic for `__syscall_rt_sigaction` paths.
- Macro-level syscall/assembly cleanup:
  - broader adoption of `ENTRY`/`END`; syscall error handlers adjusted to avoid global `errno` writes in reentrant paths.

## 3) Control-flow and behavior changes (semantic)

The following are behavior-relevant flows explicitly visible from this chunk:

- Symbol lookup flow rewrite (`elf/dl-lookup.c`):
  - `do_lookup` signature changed from list/count style to scope-driven style.
  - Version table lookup (`l_versyms`) integrated.
  - Debug-path side effects added for symbol resolution and binding logs.
- Loader startup/env flow optimization (`elf/rtld.c`, `dl-load.c`, `dl-support.c`):
  - Environment scanning consolidated to avoid repeated `getenv` calls.
  - Path initialization deferred in some implicit-invocation cases until dynamic section is known.
  - `_dl_init_paths` call chain refactored to accept explicit path argument.
- Preload/SUID safety gate (`elf/dl-load.c open_path`):
  - preloaded objects in SUID contexts get extra permission-bit checks before acceptance.
- Profiling relocation fast-path (`elf/dl-runtime.c profile_fixup`):
  - uses cached `l_reloc_result` entries to avoid recomputation.
- NSCD/NSS flow hardening:
  - avoid setting/changing `errno` on certain nscd connection failures and NSS module-miss paths.
  - if NSS buffers are too small, return explicit error to caller (instead of opaque continuation).
  - last-module behavior in NSS lookup/getent flow adjusted to terminate cleanly.
- Signal syscall compatibility flow:
  - runtime detection/state around missing RT signals (`__libc_missing_rt_sigs`) standardized across affected modules.
  - conversion between userland `sigaction` and kernel layout inserted for RT syscall path.
- `vfscanf`/`vsscanf` EOF and errno handling:
  - prevent reads after EOF and prevent stale `errno` states causing false EINTR handling paths.
- `execl*` argument handling:
  - tolerate missing `argv[0]`/argv elements per POSIX permissive interpretation.

## 4) Dependency and integration observations

- Strong coupling across loader units:
  - Changes in `elf/link.h` prototypes/fields require synchronized updates in `rtld.c`, `dl-load.c`, `dl-open.c`, `dl-deps.c`, `dl-runtime.c`, `dl-version.c`, `dl-support.c`, and map files.
- Symbol map churn is central:
  - frequent `libc.map`/`libm.map`/NSS map edits imply ABI contract updates and compatibility shims for 2.0 -> 2.1 transitions.
- Architecture-specific syscall stubs are tightly bound to generator scripts:
  - `make-syscalls.sh`, `syscalls.list`, and per-arch assembly files changed in tandem; versioning and weak alias behavior depend on consistent generation.
- Timezone subsystem split (`time` -> `timezone`) touches top-level `Makefile`, subdir lists, include paths, and test/build flags.
- NSCD/NSS modules interdepend on shared flags and map versions (`__nss_not_use_nscd_*`, nsswitch behaviors, nscd client stubs).

## 5) Risks and potential regressions inferred from the log

- ABI/versioning risk:
  - repeated symbol moves between `GLIBC_2.0` and `GLIBC_2.1`, plus new weak aliases, can regress binary compatibility if map ordering or conditional assembly/versioning differs by build mode.
- Loader behavior risk:
  - env parsing refactors + deferred init + new debug/output channels can alter early startup state and ordering-sensitive behavior.
- Security-sensitive path risk:
  - SUID preload filtering logic changed; errors in permission/path checks could cause either bypass or false rejection.
- Multi-arch divergence risk:
  - many architecture-local assembly/syscall changes (i386/alpha/m68k/sparc/powerpc) increase chance of inconsistent errno conventions, symbol visibility, or syscall fallback behavior.
- NSCD/NSS silent-failure semantics:
  - intentional errno-preservation and fallback behavior can mask failures if callers relied on old errno side effects.
- Test harness fragility:
  - several tests were added, rewritten, or temporarily disabled/commented; regression signal quality may vary across configurations.

## 6) Notable test/documentation signals in this chunk

- New/expanded tests:
  - `posix/wordexp-test.c`, `localedata/tst-rpmatch.*`, `localedata/tst-locale.sh`, `misc/tst-efgcvt.c`, math/libm tests, netdb tests.
- Documentation updates indicate intended semantics:
  - `manual/filesys.texi` (`readdir_r` EOF behavior), `manual/errno.texi`, `manual/stdio.texi` (`snprintf` return semantics), user/account docs, arith docs.

## 7) Unresolved cross-chunk references and boundary gaps

Because this is a byte-sliced ChangeLog chunk, several references cannot be fully resolved here:

- Start-of-chunk truncation:
  - First visible line starts mid-item (`"b): Attempt to glob ..."`), so exact function/file context for that initial wordexp-related change is incomplete and must be recovered from previous chunk.
- Some entries explicitly refer to “last change”, “below”, “rewrite”, “undo”, “follow ... change”, or bug IDs without embedded patch detail:
  - Precise pre/post semantics require adjoining entries (likely in previous chunk) and actual source snapshots.
- Symbol map statements (`libc.map`, `libm.map`, `libnsl.map`, `libnss_*`) describe exported-set movement but not full final map state:
  - full ABI view requires combining all chunks plus resulting files at this revision.
- Rebuild/regenerated artifacts are mentioned (`errlist.c rebuilt`, make-generated files) without generated output diffs.
- End-of-chunk may stop before subsequent corrections that often follow quickly in this period; verification requires next byte range (not in scope by contract).

## 8) Practical extraction for downstream merged report

If this chunk is later merged with other chunk reports, prioritize these themes as anchors:

- rtld modernization in early 1998: env parsing consolidation, debug channels, scope-based symbol lookup, path init timing, preload safety checks.
- GLIBC 2.0/2.1 compatibility surface: map churn, weak aliases, syscall wrapper versioning, architecture-specific fallbacks.
- NSS/NSCD behavioral semantics around errno preservation and fallback logic.
- Build-system maturation: generated artifacts, static/shared targets, and subdir refactors (notably timezone extraction).
