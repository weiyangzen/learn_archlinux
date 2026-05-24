# Research: sources/base-system/libarchive/contrib/shar/tree_config.h

Source group: `group-003613-8b2e269e28b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/contrib/shar/Makefile`
- **Purpose**: Build/install definition for the `shar` utility in libarchive contrib.
- **Important symbols/config**: `PROG=shar`, `SRCS=shar.c tree.c`, `DPADD=${LIBARCHIVE}`, `LDADD=-larchive`, `WARNS?=6`, plus `LINKS`/`MLINKS` for binary/manpage link wiring.
- **Dependencies**: BSD make infrastructure via `.include <bsd.prog.mk>` and system/libarchive linkage.
- **Integration role**: Binds the local tree walker (`tree.c`) and CLI archiver (`shar.c`) into one executable and hooks it into BSD-style install/man symlink flow.
- **Risks**: Build portability is tied to BSD make conventions and expected vars/macros; non-BSD build systems need translation.
- **Study notes**: Confirms this tool is intentionally small and directly linked to libarchive APIs, not standalone archive logic.

### FILE: `sources/base-system/libarchive/contrib/shar/shar.1`
- **Purpose**: User-facing contract for `shar` behavior, options, and safety caveats.
- **Important symbols/config**: Options `-b`, `-o archive-file`, `-r`; history notes reimplementation on `libarchive(3)`; explicit BUGS/Security warnings.
- **Dependencies**: Runtime extraction assumptions include `sh` and, for `-b`, `uudecode(1)`.
- **Integration role**: Defines intended semantics that `shar.c` should implement (recursive handling, symlink behavior, binary mode, output redirection).
- **Risks**: Documents known format limits (magic chars/newline edge cases), no hard-link handling, and trojan insertion risk in shell archives.
- **Study notes**: Manpage is key for validating whether code paths (`-b`, `-r`, symlink behavior) match expected UX and legacy shar constraints.

### FILE: `sources/base-system/libarchive/contrib/shar/shar.c`
- **Purpose**: Main program logic for creating shar archives using libarchive and optional recursive traversal.
- **Important symbols/config**: Global CLI flags `b_opt`, `r_opt`, `o_arg`; core functions `shar_create`, `shar_write_entry_data`, `shar_write_entry`, `shar_write_path`, `shar_write_tree`, `shar_write`, `main`.
- **Dependencies**: libarchive write APIs (`archive_write_new`, `archive_write_set_format_shar[_dump]`, header/data writing), POSIX FS calls (`stat/lstat/open/read/readlink/close`), local traversal API (`tree_*`).
- **Integration role**: Bridges CLI options to archive format selection and file enumeration. Delegates recursive walking to `tree.c` and serializes entries to libarchive.
- **Risks**: 
  - Global fixed buffer and simple read/write loop may not surface partial-write nuances beyond libarchive return code.
  - Error handling is warn-and-continue; final delayed error can hide which item first failed unless logs retained.
  - `-r` semantics depend strongly on `tree.c` correctness for symlink-follow edge cases.
- **Study notes**: Observe two symlink policies: command-line symlink roots are followed in `shar_write_tree` first-entry logic; interior symlinks preserved unless explicitly resolved.

### FILE: `sources/base-system/libarchive/contrib/shar/tree.c`
- **Purpose**: Custom low-memory directory traversal engine (fts-like) with logical/physical traversal support and deep path handling via `chdir`.
- **Important symbols/config**: `struct tree_entry`, `struct tree`, visit states (`TREE_REGULAR`, `TREE_POSTDESCENT`, `TREE_POSTASCENT`, `TREE_ERROR_DIR`), state flags (`needsPreVisit`, `needsPostVisit`, `hasStat`, `hasLstat`, etc.), core APIs (`tree_open`, `tree_next`, `tree_descend`, `tree_current_*`, `tree_close`).
- **Dependencies**: POSIX directory/stat/chdir APIs (`opendir/readdir/chdir/fchdir/stat/lstat`), feature macros from `tree_config.h`.
- **Integration role**: Supplies shar with path iteration, cached stat/lstat metadata, and selective descent control; allows shar to decide when to recurse.
- **Risks**:
  - Explicit TODO notes missing loop checking for symlink cycles.
  - Heavy reliance on `chdir` means process CWD is mutable during traversal; callers must not assume stable CWD mid-walk.
  - Limited allocation failure checks (`malloc/realloc/strdup` not validated) can lead to crashes under memory pressure.
- **Study notes**: Design intentionally trades global CWD mutation for reduced memory and deeper path support; `tree_close` restores initial dir via saved fd.

### FILE: `sources/base-system/libarchive/contrib/shar/tree.h`
- **Purpose**: Public interface for the custom traversal subsystem used by shar and potentially other tools.
- **Important symbols/config**: Opaque `struct tree`; lifecycle (`tree_open/tree_close`), iterator (`tree_next`), descent control (`tree_descend`), metadata accessors (`tree_current_*`), visit/result constants.
- **Dependencies**: `sys/stat.h` and `stdio.h` types.
- **Integration role**: Encapsulates traversal internals while exposing just enough state/metadata for archive writers to implement policy.
- **Risks**: API requires correct caller protocol (call `tree_descend` only when appropriate, handle multi-visit semantics); misuse can silently skip recursion.
- **Study notes**: Header comments clearly explain the three-visit directory model and why `access_path` differs from full path due to internal `chdir`.

### FILE: `sources/base-system/libarchive/contrib/shar/tree_config.h`
- **Purpose**: Compile-time portability/config bridge for `tree.c` and archive header inclusion.
- **Important symbols/config**: Selection order `PLATFORM_CONFIG_H` -> `HAVE_CONFIG_H` -> built-in `__FreeBSD__` defaults -> `#error`; `HAVE_LIBARCHIVE` switches between system and local archive headers.
- **Dependencies**: Platform config headers/macros and optional generated `../config.h`.
- **Integration role**: Centralizes feature detection macros (headers, `d_namlen`, libarchive availability) so traversal code can remain portable and macro-gated.
- **Risks**: Misconfigured build environments will hard-fail at preprocessor stage; relative `../config.h` path assumes expected source layout.
- **Study notes**: This file is the portability choke point; diagnosing cross-platform build failures should start here.

