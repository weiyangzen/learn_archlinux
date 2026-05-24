# Research: sources/base-system/sudo/lib/util/regress/mktemp/mktemp_test.c

Source group: `group-008290-b831a32f03c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/mktemp/mktemp_test.c`

**Purpose**
- Regression test for `mkdtemp()` and `mkstemps()` behavior in sudo’s util test suite.
- Verifies two main properties:
  - No buffer underrun/overrun around template boundaries.
  - Generated names can fully replace all `X` placeholders (no leftover `X`).

**Important symbols / configuration**
- Constants:
  - `MAX_TEMPLATE_LEN=10`, `MIN_Xs=6`: enforces expected minimum `X` count rule.
  - `MAX_TRIES=100`: retries until random name generation yields no `X`.
  - `SUFFIX=".suff"` / `SLEN`: suffix test coverage for `mkstemps()`.
- Portability guards:
  - `MAP_ANON` fallback to `MAP_ANONYMOUS`.
  - `MAP_FAILED` fallback definition.
- Core functions:
  - `check(...)`: validates success/failure semantics, errno (`EINVAL` when too few `X`), path prefix/suffix integrity, `stat`/`fstat` identity match, and template substitution.
  - `try_mkdtemp(...)`: repeated mkdtemp test execution and cleanup (`rmdir`).
  - `try_mkstemps(...)`: repeated mkstemps test execution and cleanup (`close`, `unlink`).
  - `main(...)`: allocates 3-page mapping, guards first/last page with `PROT_NONE`, then runs boundary-positioned template tests.

**Dependencies**
- System calls / libc: `mmap`, `mprotect`, `sysconf`, `getcwd`, `stat`, `fstat`, `mkdtemp`, `mkstemps`, `rmdir`, `unlink`, `close`, `getopt`.
- Headers: `<sys/mman.h>`, `<sys/stat.h>`, `<limits.h>`, `<unistd.h>`, etc.
- Sudo infra: `sudo_compat.h`, `sudo_util.h`, `sudo_fatal.h`, `initprogname`, `getprogname`, `sudo_fatal*`.
- Build/config dependency: `<config.h>` feature macros.

**Integration role**
- Lives under `lib/util/regress/mktemp`, so it is a low-level safety/compat regression test for temp-file/temp-dir APIs used by sudo utility code.
- Uses fatal-on-failure style; intended for automated regression runs where any anomaly aborts test immediately.

**Risks / edge observations**
- Pointer arithmetic on `void *` (`p + pg`) is a GNU extension, not strict ISO C portability.
- Cleanup calls (`close(fd)`, `unlink(p)`, `rmdir(p)`) are not error-checked, so secondary cleanup failures are silent.
- Test depends on filesystem behavior and available cwd path length relative to page layout math.

**Study notes**
- The page-guard strategy is the key technique: writable middle page + `PROT_NONE` guard pages catches boundary violations reliably.
- Boundary placements vary across:
  - start/end of page,
  - empty vs cwd prefix,
  - empty vs non-empty suffix,
  - template lengths `1..10`.
- `check()` returning `0` when an `X` remains is intentional to trigger retries, distinguishing randomness from correctness failure.

