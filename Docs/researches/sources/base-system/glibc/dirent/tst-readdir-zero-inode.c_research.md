# Research: sources/base-system/glibc/dirent/tst-readdir-zero-inode.c

Source group: `group-002271-61708e561b7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/dirent/Makefile`
- **Purpose:** Build/test manifest for the `dirent` subdir of glibc (headers, exported routines, tests, generated test artifacts).
- **Important symbols/config:** `headers`, `routines`, `tests`, conditional `generated/tests-special` under `run-built-tests=yes` and `PERL!=no`; callback-sensitive flags via `$(uses-callbacks)` on scandir sources.
- **Dependencies/integration:** Pulls common build logic from `../Makeconfig` and `../Rules`; wires test args/env (notably `LD_PRELOAD` with `libc_malloc_debug.so` for leak tracing).
- **Risks/study notes:** Test behavior varies by harness/env vars; leak test output depends on Perl/mtrace path and malloc debug preload availability.

### `sources/base-system/glibc/dirent/Versions`
- **Purpose:** Symbol version script for `dirent` APIs in `libc`.
- **Important symbols/config:** Maps APIs to `GLIBC_2.0`..`GLIBC_2.15` (e.g., `opendir`, `readdir`, `scandir64`, `fdopendir`, `scandirat64`).
- **Dependencies/integration:** Controls ABI exposure and backward compatibility at link/runtime.
- **Risks/study notes:** Any symbol move/removal breaks ABI; keep implementation aliases consistent with these versioned exports.

### `sources/base-system/glibc/dirent/alphasort.c`
- **Purpose:** `alphasort` comparator for `struct dirent`.
- **Important symbols/config:** Built only when `!_DIRENT_MATCHES_DIRENT64`; uses `strcoll` on `d_name` (locale-aware collation).
- **Dependencies/integration:** Used by `scandir` sort callback path.
- **Risks/study notes:** Locale-dependent ordering (not bytewise); behavior can vary by locale settings.

### `sources/base-system/glibc/dirent/alphasort64.c`
- **Purpose:** 64-bit dirent variant comparator (`alphasort64`).
- **Important symbols/config:** Temporary macro-hiding of `alphasort` decl; `weak_alias(alphasort64, alphasort)` when structures match.
- **Dependencies/integration:** Bridges 64/normal ABI through `_DIRENT_MATCHES_DIRENT64`.
- **Risks/study notes:** Alias correctness is critical to avoid duplicate/mismatched symbol behavior across LFS modes.

### `sources/base-system/glibc/dirent/bug-readdir1.c`
- **Purpose:** Regression test: `readdir` after closing underlying dir fd should fail with `EBADF`.
- **Important symbols/config:** Uses `dirfd`, `close`, then `readdir`; passes if result is `NULL` and `errno==EBADF`.
- **Dependencies/integration:** Exercises contract between stream state and underlying descriptor validity.
- **Risks/study notes:** Test tolerates inability to close dirfd (non-fatal), so coverage depends on platform behavior.

### `sources/base-system/glibc/dirent/closedir.c`
- **Purpose:** Generic stub for `closedir`.
- **Important symbols/config:** `__closedir` sets `ENOSYS`, returns `-1`; `weak_alias` to public symbol; `stub_warning`.
- **Dependencies/integration:** Fallback object, expected to be overridden by sysdeps implementation.
- **Risks/study notes:** If stub is selected in final build, most dirent functionality effectively unusable.

### `sources/base-system/glibc/dirent/dirent.h`
- **Purpose:** Public `dirent` API/feature-gating header.
- **Important symbols/config:** Type defs (`DIR`, `ino_t` variants), macros (`_D_EXACT_NAMLEN`, `_D_ALLOC_NAMLEN`, `DT_*`, `IFTODT`), prototypes for readdir/scandir/getdirentries families, LFS redirects (`__REDIRECT`, `__USE_FILE_OFFSET64`), deprecation on `readdir_r`.
- **Dependencies/integration:** Includes `bits/dirent.h`, `bits/dirent_ext.h`, feature-test macros from `<features.h>`.
- **Risks/study notes:** Heavy macro redirection makes behavior compile-flag-sensitive; `readdir_r` remains declared but deprecated.

### `sources/base-system/glibc/dirent/dirfd.c`
- **Purpose:** Generic stub for `dirfd`.
- **Important symbols/config:** `__dirfd` returns `-1`/`ENOSYS`; `weak_alias`, `stub_warning`, `libc_hidden_def`.
- **Dependencies/integration:** Hidden/public symbol linkage for internal/external calls.
- **Risks/study notes:** Stub selection breaks tests/features depending on descriptor extraction.

### `sources/base-system/glibc/dirent/fdopendir.c`
- **Purpose:** Generic stub for `fdopendir`.
- **Important symbols/config:** `__fdopendir` returns `NULL`/`ENOSYS`; `weak_alias`, `stub_warning`.
- **Dependencies/integration:** Public API expected by tests and higher-level wrappers.
- **Risks/study notes:** Stub selection invalidates fd-based directory stream workflows.

### `sources/base-system/glibc/dirent/getdents.c`
- **Purpose:** Generic stub for `getdirentries`.
- **Important symbols/config:** `__getdirentries` returns `-1`/`ENOSYS`; aliased to `getdirentries`.
- **Dependencies/integration:** Low-level misc API path for directory reads.
- **Risks/study notes:** Stub presence means misc legacy interfaces unavailable unless sysdeps override.

### `sources/base-system/glibc/dirent/getdents64.c`
- **Purpose:** Generic stub for `getdirentries64`.
- **Important symbols/config:** Direct public implementation returns `-1`/`ENOSYS`; `stub_warning`.
- **Dependencies/integration:** 64-bit counterpart of `getdirentries`.
- **Risks/study notes:** LFS callers fail if this remains active.

### `sources/base-system/glibc/dirent/list.c`
- **Purpose:** Simple sample/test utility listing directory entries.
- **Important symbols/config:** `test()` uses `opendir/readdir/closedir`, checks `errno` after loop.
- **Dependencies/integration:** Exercises basic API behavior and `d_fileno` field.
- **Risks/study notes:** With stubbed core functions, it should fail predictably; useful as smoke test only.

### `sources/base-system/glibc/dirent/opendir-tst1.c`
- **Purpose:** Test that `opendir` on FIFO fails with `ENOTDIR` and does not block.
- **Important symbols/config:** Creates FIFO via `mktemp` + `mknod`, invokes `opendir`, validates errno.
- **Dependencies/integration:** Uses support test-driver cleanup hook.
- **Risks/study notes:** Uses `mktemp` (legacy/insecure pattern), acceptable in test context but fragile.

### `sources/base-system/glibc/dirent/opendir.c`
- **Purpose:** Generic stub for `opendir` + helper `__opendirat`.
- **Important symbols/config:** `__opendirat` returns `NULL`/`ENOSYS`; `__opendir` delegates with `AT_FDCWD`; alias/stub warning.
- **Dependencies/integration:** Base entry for scan functions calling open-by-path.
- **Risks/study notes:** Stub selection causes wide functional failure; `__opendirat` signature compatibility with other units must stay aligned.

### `sources/base-system/glibc/dirent/readdir.c`
- **Purpose:** Generic stub for `readdir`.
- **Important symbols/config:** `__readdir` returns `NULL`/`ENOSYS`; weak alias to public symbol.
- **Dependencies/integration:** Central iterator primitive for many APIs/tests.
- **Risks/study notes:** Stub behavior can blur EOF vs error if callers ignore `errno` discipline.

### `sources/base-system/glibc/dirent/readdir64.c`
- **Purpose:** Generic stub for `readdir64`.
- **Important symbols/config:** `__readdir64` returns `NULL`/`ENOSYS`; aliased and stub-warned.
- **Dependencies/integration:** Used by 64-bit/LFS scan paths.
- **Risks/study notes:** Same EOF/error ambiguity risk in callers that do not reset/check `errno`.

### `sources/base-system/glibc/dirent/readdir64_r.c`
- **Purpose:** Generic stub for deprecated `readdir64_r`.
- **Important symbols/config:** Sets `*result=NULL`, sets `errno=ENOSYS`, returns `-1`.
- **Dependencies/integration:** Compatibility path for old callers.
- **Risks/study notes:** Return convention differs from `readdir_r` stub below (which returns `ENOSYS`), so caller assumptions matter.

### `sources/base-system/glibc/dirent/readdir_r.c`
- **Purpose:** Generic stub for deprecated `readdir_r`.
- **Important symbols/config:** `*result=NULL`, sets `errno`, returns `ENOSYS`; weak alias.
- **Dependencies/integration:** Legacy API compatibility symbol.
- **Risks/study notes:** Return-vs-errno conventions are subtle; this stub matches “error code return” style more directly.

### `sources/base-system/glibc/dirent/rewinddir.c`
- **Purpose:** Generic stub for `rewinddir`.
- **Important symbols/config:** Sets `errno=ENOSYS`, no return channel; hidden def + weak alias.
- **Dependencies/integration:** Used by seek/tell/rewind tests and stream control flow.
- **Risks/study notes:** Void API cannot signal failure directly; callers must not rely on errno portability.

### `sources/base-system/glibc/dirent/scandir-cancel.c`
- **Purpose:** Cancellation cleanup helper for scandir implementations.
- **Important symbols/config:** `__scandir_cancel_handler` frees allocated entry vector and closes DIR stream.
- **Dependencies/integration:** Paired with `__libc_cleanup_push/pop` in tail common logic.
- **Risks/study notes:** Correctness hinges on `cnt` and `v` state integrity; double-free risk if misused by callers.

### `sources/base-system/glibc/dirent/scandir-tail-common.c`
- **Purpose:** Shared core algorithm for `scandir`/`scandirat` variants.
- **Important symbols/config:** Macro-parameterized (`SCANDIR_TAIL`, `READDIR`, `DIRENT_TYPE`); dynamic vector growth; per-entry copy sizing via `_D_ALLOC_NAMLEN`; optional `select` and `cmp`; cancellation-safe cleanup.
- **Dependencies/integration:** Requires readdir/open/closedir implementations and cleanup framework; used by 32-bit and 64-bit wrappers.
- **Risks/study notes:** Relies on disciplined `errno` reset semantics around callbacks/memory calls; subtle but intentional.

### `sources/base-system/glibc/dirent/scandir-tail.c`
- **Purpose:** Instantiates shared tail logic for `struct dirent` path.
- **Important symbols/config:** Defines macros to bind common code to `__scandir_tail` + `__readdir`.
- **Dependencies/integration:** Built only when dirent and dirent64 differ.
- **Risks/study notes:** Compile-time gating avoids duplicate symbol/code when layouts match.

### `sources/base-system/glibc/dirent/scandir.c`
- **Purpose:** Public `scandir` wrapper.
- **Important symbols/config:** Calls `__scandir_tail(__opendir(dir), ...)`; gated by `!_DIRENT_MATCHES_DIRENT64`.
- **Dependencies/integration:** Thin orchestration layer over open+tail core.
- **Risks/study notes:** Error propagation entirely depends on underlying open/readdir/tail behavior.

### `sources/base-system/glibc/dirent/scandir64-tail.c`
- **Purpose:** Instantiates shared tail logic for `struct dirent64`.
- **Important symbols/config:** Binds to `__scandir64_tail`, `__readdir64`, `struct dirent64`.
- **Dependencies/integration:** 64-bit scan backend used by `scandir64`/`scandirat64`.
- **Risks/study notes:** Uses text inclusion of common C; macro mismatches would silently alter semantics.

### `sources/base-system/glibc/dirent/scandir64.c`
- **Purpose:** Public `scandir64` wrapper.
- **Important symbols/config:** Hides conflicting prototype name then includes header; calls `__scandir64_tail(__opendir(dir), ...)`; weak aliases to `scandir` when types match.
- **Dependencies/integration:** Primary LFS scan entry point.
- **Risks/study notes:** Alias/redirection interactions must match `dirent.h` feature macros and version script.

### `sources/base-system/glibc/dirent/scandirat.c`
- **Purpose:** Public/internal `scandirat` for relative-to-dirfd scanning.
- **Important symbols/config:** `__scandirat` calls `__scandir_tail(__opendirat(...), ...)`; weak alias to `scandirat`.
- **Dependencies/integration:** Connects dirfd-based open path to common scan core.
- **Risks/study notes:** Visible call signature to `__opendirat` differs from stub definition in this slice, implying sysdeps/header indirection dependence; this is a key cross-file audit point.

### `sources/base-system/glibc/dirent/scandirat64.c`
- **Purpose:** 64-bit variant of `scandirat`.
- **Important symbols/config:** Uses `__scandir64_tail(__opendirat(...), ...)`; aliases to `scandirat` when structures match.
- **Dependencies/integration:** LFS + dirfd relative scan bridge.
- **Risks/study notes:** Same `__opendirat` signature consistency concern as above.

### `sources/base-system/glibc/dirent/seekdir.c`
- **Purpose:** Generic stub for `seekdir`.
- **Important symbols/config:** Validates non-NULL `dirp` (`EINVAL`), otherwise sets `ENOSYS`.
- **Dependencies/integration:** Complements `telldir`/`rewinddir` APIs.
- **Risks/study notes:** Void return means failures are errno-only; many callers do not robustly check.

### `sources/base-system/glibc/dirent/telldir.c`
- **Purpose:** Generic stub for `telldir`.
- **Important symbols/config:** NULL check returns `-1`/`EINVAL`; otherwise `-1`/`ENOSYS`.
- **Dependencies/integration:** Position token source for `seekdir` workflows.
- **Risks/study notes:** Stub path makes position-based directory iteration impossible.

### `sources/base-system/glibc/dirent/tst-closedir-leaks.c`
- **Purpose:** Leak/resource-descriptor regression test for `closedir` across readdir variants and `opendir`/`fdopendir`.
- **Important symbols/config:** Uses `mtrace`, `support_descriptors_*`, `support_readdir`, `x*` wrappers.
- **Dependencies/integration:** Paired with Makefile rule that post-processes mtrace output.
- **Risks/study notes:** Depends on malloc-debug preload and harness plumbing; catches both heap leaks and fd leaks.

### `sources/base-system/glibc/dirent/tst-fdopendir.c`
- **Purpose:** Test `fdopendir` and noatime interaction for files/dirs.
- **Important symbols/config:** Compares `stat64` atime before/after reads; fallback handling when `O_NOATIME` ineffective.
- **Dependencies/integration:** Uses `xread/xwrite`, old `test-skeleton`.
- **Risks/study notes:** Time-based checks (`sleep(2)`) can be flaky on unusual fs/time resolutions.

### `sources/base-system/glibc/dirent/tst-fdopendir2.c`
- **Purpose:** Validate `fdopendir` rejects regular file descriptor with `ENOTDIR`.
- **Important symbols/config:** `mkstemp` file, call `fdopendir`, check `d==NULL` and `errno==ENOTDIR`.
- **Dependencies/integration:** Negative-path API conformance test.
- **Risks/study notes:** Straightforward; limited to one error mode.

### `sources/base-system/glibc/dirent/tst-readdir-long.c`
- **Purpose:** Stress/reliability tests for readdir variants with long names, buffering modes, and injected FUSE errors.
- **Important symbols/config:** `inject_error_at_length`, `one_entry_per_getdents64`, `support_readdir` abstraction, FUSE `READDIR` responder, expected `ENAMETOOLONG`/`EMSGSIZE` behavior.
- **Dependencies/integration:** Heavy use of glibc test support (`support/fuse.h`, `support/readdir.h`, `xdirent`).
- **Risks/study notes:** Excellent for boundary/error semantics; correctness depends on support-layer fidelity to kernel/FUSE behavior.

### `sources/base-system/glibc/dirent/tst-readdir-zero-inode.c`
- **Purpose:** Regression for bug 12165: ensure `d_ino==0` entries are not skipped.
- **Important symbols/config:** FUSE-generated sequence includes `before`, `zero`, `after`; runs across all readdir ops.
- **Dependencies/integration:** Uses support FUSE and unified readdir wrappers.
- **Risks/study notes:** Good guard against accidental filtering logic in readdir implementations.

### `sources/base-system/glibc/dirent/tst-rewinddir.c`
- **Purpose:** Functional test for `rewinddir` across many rewind points and buffering modes.
- **Important symbols/config:** Synthetic 200-entry FUSE directory, `verify_directory`, `rewind_after`, checks `errno` remains 0 after rewind.
- **Dependencies/integration:** Exercises interaction among readdir variants + rewind semantics.
- **Risks/study notes:** Broad state-coverage test; useful for catching buffer/offset desynchronization bugs.

### `sources/base-system/glibc/dirent/tst-scandir.c`
- **Purpose:** Basic behavioral tests for `scandir` (selection, sorting, entry set correctness).
- **Important symbols/config:** Temp dir setup, file create/remove helpers, `select_a`, optional macro `D(x)` for 32/64 reuse.
- **Dependencies/integration:** Uses legacy test skeleton; paired with `tst-scandir64.c`.
- **Risks/study notes:** Validates API-level contract but not cancellation/OOM paths (those are in core implementation logic).

### `sources/base-system/glibc/dirent/tst-scandir64.c`
- **Purpose:** Reuse `tst-scandir.c` for 64-bit interfaces.
- **Important symbols/config:** `#define D(x) x##64` then include shared test source.
- **Dependencies/integration:** Ensures parity between `scandir` and `scandir64`.
- **Risks/study notes:** Macro-inclusion pattern is compact but can hide compile issues if shared file changes assumptions.

### `sources/base-system/glibc/dirent/tst-seekdir.c`
- **Purpose:** Legacy integration test for `telldir/seekdir/rewinddir`.
- **Important symbols/config:** Saves offsets, seeks back, verifies `telldir` position equality, checks rewind reset.
- **Dependencies/integration:** Uses real directory entries (current directory), old `test-skeleton`.
- **Risks/study notes:** Environment-sensitive output/order; less deterministic than FUSE-based modern tests.

### `sources/base-system/glibc/dirent/versionsort.c`
- **Purpose:** `versionsort` comparator for `struct dirent`.
- **Important symbols/config:** Built only when `!_DIRENT_MATCHES_DIRENT64`; uses internal `__strverscmp` (version-aware ordering).
- **Dependencies/integration:** Optional comparator for `scandir`.
- **Risks/study notes:** Ordering semantics differ from lexical/locale collation; callers must pick comparator intentionally.

### `sources/base-system/glibc/dirent/versionsort64.c`
- **Purpose:** 64-bit variant `versionsort64`.
- **Important symbols/config:** Hides `versionsort` decl during include; weak alias to `versionsort` when layouts match.
- **Dependencies/integration:** LFS comparator path aligned with symbol redirection in header.
- **Risks/study notes:** Alias and redirect consistency with `dirent.h`/`Versions` is essential for ABI and behavior parity.

