# Chunk Research Report

## Scope
- Worker slot: `8`
- Chunk id: `chunk-238e26ceed92-00006-of-00007`
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.19`
- Byte range: `1310720-1572864`
- Analysis constraint: only this byte slice was reviewed.

## Boundary And Continuity Notes
- The slice starts mid-entry (`...heck`), continuing a previous item about `PIC` / `NO_HIDDEN_EXTERN_FUNC_IN_PIE` from chunk `00005`.
- The first complete visible dated entry is `2017-10-04`.
- The last visible dated entry is `2017-08-04`, but it is truncated mid-rename sequence (`svml_d_exp8_core.S: Renamed to ...`).
- This is a ChangeLog slice (metadata), so behavior/control-flow notes are inferred from listed file and symbol edits.

## Quantitative Snapshot (chunk-local)
- Approximate lines: `6597`
- Dated entries: `377`
- File-change bullets: `2729` (`1962` unique paths)
- `New file.` markers: `126`
- `Remove file.` markers: `15`
- `Delete file.` markers: `4`
- `Removed.` markers: `30`
- Bug tags (`[BZ #...]`): `77` unique IDs in this slice
- Most frequent bug reference: `BZ #18822` (dominant bulk hidden-symbol sweep)
- Top touched directories by bullet count:
  - `sysdeps` (`1528`)
  - `math` (`357`)
  - `include` (`98`)
  - `elf` (`62`)
  - `libio` (`56`)
  - `posix` (`53`)

## High-Level Themes In This Chunk
- Large hidden-visibility normalization (`libc_hidden_proto`, `libc_hidden_def`, `attribute_hidden`) across libc internals and headers.
- Extensive libm aliasing and wrapper refactoring (`libm_alias_double`, `libm_alias_float`, `libm_alias_ldouble`) with compat-symbol cleanup.
- Multiarch/IFUNC expansion and refactors on x86/x86_64/powerpc, including large i686 string/memory routine split and x86_64 SVML/libmvec ISA-specific renames.
- Runtime loader (`ld.so`) internals cleanup: exception framework, visibility attributes, and removal of `internal_function` annotations.
- Security/correctness hardening in malloc, glob, iconv/gconv, resolver/getaddrinfo, and exit-handler races.
- Broad ABI/version synchronization (`Versions`, many `*.abilist` files) for GLIBC 2.27-era symbol changes.

## Visible APIs / Config / Data

### Public or ABI-visible symbol changes
- `math/Versions`: new `GLIBC_2.27` symbol versioning entries for float math wrappers (e.g., `logf`, `log2f`, `powf`, `expf`, `exp2f` sequences in this range).
- `posix/Versions`: `glob`/`glob64` symbol version adjustments (`GLIBC_2.27`) with compatibility split files.
- `nss/Versions`: `GLIBC_2.27` symbol version updates for new NSS lookup compatibility plumbing.
- Many architecture `libm.abilist` / `libc.abilist` refreshes indicating ABI map synchronization.

### Header/API surface additions and edits
- New internal/public include headers introduced in this slice:
  - `include/ifreq.h`
  - `include/idna.h`
  - `include/plural-exp.h`
  - `include/argp-fmtstream.h`
  - `include/dso_handle.h`
  - `sysdeps/unix/sysv/linux/internal_statvfs.h`
  - `sysdeps/generic/startup.h`
- Linux feature macros added/updated:
  - `bits/fcntl-linux.h`: `F_GET_RW_HINT`, `F_SET_RW_HINT`, `F_GET_FILE_RW_HINT`, `F_SET_FILE_RW_HINT`, `RWH_WRITE_LIFE_*`, `F_ADD_SEALS`, `F_GET_SEALS`, `F_SEAL_*`
  - `bits/socket.h`: `SOL_TLS`
  - `netinet/tcp.h`: `TCP_ULP`, `TCP_MD5SIG_EXT`, `TCP_MD5SIG_FLAG_PREFIX` and `struct tcp_md5sig` layout updates
- Signal API feature-test behavior updates across many arch `bits/sigaction.h` files:
  - switches conditions from `__USE_UNIX98` to `__USE_XOPEN_EXTENDED`
  - misc-only aliases tightened for `SA_*` names on some architectures.

### New tests / data files and support infra
- New test/support files include (non-exhaustive):
  - `support/xdlfcn.[ch]`
  - `stdlib/test-atexit-race*`, `stdlib/test-dlclose-exit-race*`
  - `posix/tst-fexecve.c`
  - `iconv/tst-gconv-init-failure*`
  - `math/test-finite-macros.c`
  - `sysdeps/unix/sysv/linux/syscall-names.list`
- Locale/data updates visible:
  - new locale `localedata/locales/miq_NI`
  - `iconvdata/ibm858.c` and related IBM858 integration.

## Control-Flow And Behavioral Changes (Inferred)
- Exit handlers race fix (`BZ #14333`):
  - `__exit_funcs_lock` introduced/used consistently.
  - `__exit_funcs_done` state added; registrations fail after exit processing completes.
  - behavior affects `atexit`, `on_exit`, `cxa_atexit`, and related tests.
- `fexecve` flow change (`BZ #22134`):
  - tries `execveat` first when available.
  - falls back to `/proc` path if kernel support is absent.
- `ld.so` exception model introduction:
  - `struct dl_exception` + `_dl_catch_exception` / `_dl_signal_exception` path replaces parts of prior error flow.
  - this re-routes loader error propagation/control in multiple `elf/` call sites.
- Hurd `NO_RTLD_HIDDEN` mode:
  - rtld hidden macros become empty, changing symbol visibility/link behavior for rtld builds on that path.
- Glob rewrite/CVE hardening (`BZ #1062`, `CVE-2017-15671`):
  - size overflow checks, memory leak fixes, symlink behavior fixes, and split-out `globfree*` / pattern helpers.
- Malloc hardening (`BZ #21754` and related):
  - `malloc_printerr` changed to always terminate without backtrace/info leak.
  - related arena/corruption and check-action logic simplified/removed.

## Dependency Surface
- Strong architecture coupling in `sysdeps/*`:
  - x86, x86_64, i386/i686, powerpc, sparc, ia64, mips, arm, aarch64, s390, tile.
- ABI metadata coupling:
  - `Versions` and numerous `*.abilist` updates must stay synchronized.
- Tool/build dependencies:
  - regenerated `configure` artifacts appear in this slice.
  - `syscall-names.list` + awk generators become source-of-truth for syscall macro generation.
- External environment coupling:
  - NSS crypt changes reference NSPR include paths.
  - kernel feature assumptions (`execveat`, fcntl hints/seals, etc.) affect runtime branches and tests.

## Risks And Regression Hotspots
- ABI drift risk (high):
  - heavy `Versions`/`abilist` churn across many architectures can cause symbol/version mismatches.
- Visibility/linkage risk (high):
  - mass conversion to hidden attributes plus removal of `internal_function` and rtld visibility changes can break subtle inter-object linkage paths.
- Multiarch/IFUNC dispatch risk (high):
  - i686/x86_64 routine splits and new IFUNC matrices increase CPU-feature dispatch and fallback complexity.
- Math compat risk (medium-high):
  - wrapper relocation and alias rewrites (`__foo`/weak aliases/compat symbols) can alter edge-case symbol resolution.
- Security fix side effects (medium):
  - glob/malloc/iconv hardening changes may alter previously tolerated behavior and expose latent downstream assumptions.

## Notable Bug References In This Slice
- Frequent: `#18822` (bulk hidden symbol/internal visibility sweep).
- Other notable IDs visible: `#22229`, `#22244`, `#22243`, `#22235`, `#22225`, `#22101`, `#22183`, `#22161`, `#22156`, `#22180`, `#22134`, `#22096`, `#22095`, `#22093`, `#22086`, `#22082`, `#22070`, `#22051`, `#22035`, `#22028`, `#22026`, `#22025`, `#21986`, `#21982`, `#21971`, `#21967`, `#21962`, `#21956`, `#21941`, `#21932`, `#21930`, `#21928`, `#21922`, `#21915`, `#21913`, `#21912`, `#21908`, `#21899`, `#21780`, `#21754`, `#21750`, `#21684`, `#21672`, `#21530`, `#21457`, `#21242`, `#21084`, `#21041`, `#20756`, `#20532`, `#20498`, `#20142`, `#19982`, `#19971`, `#18858`, `#17956`, `#14925`, `#14333`, `#1062`, `#866`, `#759`.

## Unresolved Cross-Chunk References
- Start-of-slice dependency:
  - opening truncated fragment belongs to prior chunk (`00005`) and lacks its initiating bullet/header context.
- End-of-slice dependency:
  - final `2017-08-04` x86_64 SVML/libmvec rename sequence is cut mid-entry and continues in chunk `00007`.
- Long chained `Likewise.` runs:
  - several sections (especially `BZ #18822`, IFUNC/multiarch sweeps, and removal-of-`internal_function` series) rely on nearby lines that may span boundaries for full semantic mapping.

## Worker Contract Compliance
- No web browsing was used.
- Only the specified byte range was analyzed.
- Only this chunk report file was modified.
- No merged per-file report was produced.
