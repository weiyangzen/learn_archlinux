# Research: sources/base-system/tar/lib/attr-xattr.in.h

Source group: `group-009191-4bee7a2c8904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/tar/lib/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/.gitignore)
- **Purpose:** Ignore generated or imported lib sources/headers in this subtree so local bootstrap/build artifacts do not dirty VCS.
- **Important symbols/configuration:** Lists concrete filenames (`rmt-command.h`, `pax*.c`, `system.h`, etc.), indicating these may be copied/generated during tar/gnulib sync flows.
- **Dependencies:** Tied to build/update tooling that materializes these files.
- **Integration role:** Keeps repository clean during autotools/gnulib regeneration.
- **Risks:** If a file transitions from generated to canonical source, this ignore list could hide accidental omissions.
- **Study notes:** Cross-check with `Makefile.am` `BUILT_SOURCES` and distribution rules when debugging missing-file issues.

## [sources/base-system/tar/lib/Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/Makefile.am)
- **Purpose:** Defines GNU tar’s internal static library build (`libtar.a`) for `lib/`.
- **Important symbols/configuration:**
  - `noinst_LIBRARIES = libtar.a`
  - Generates `rmt-command.h` with `DEFAULT_RMT_COMMAND` based on `DEFAULT_RMT_DIR`, `transform`, `EXEEXT`.
  - `libtar_a_SOURCES` includes `mkdtempat.c`, `wordsplit.c`, `xattr-at.c`, `rtapelib.c`, pax files.
  - Conditional `if !TAR_COND_XATTR_H` builds fallback `attr/xattr.h` from `attr-xattr.in.h`.
- **Dependencies:** Autotools variables (`config.status`, `GNULIB_WARN_CFLAGS`, `WERROR_CFLAGS`), top-level gnulib include paths.
- **Integration role:** Central build wiring for portability helpers and tar-specific library code.
- **Risks:** Conditional header generation can mask platform-detection mistakes; generated header paths (`attr/xattr.h`) must match include logic in code.
- **Study notes:** Verify config-time symbols (`TAR_COND_XATTR_H`, `DEFAULT_RMT_DIR`) when portability behavior differs across hosts.

## [sources/base-system/tar/lib/attr-xattr.in.h](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/attr-xattr.in.h)
- **Purpose:** Fallback replacement for `<attr/xattr.h>` on platforms lacking native xattr headers/APIs.
- **Important symbols/configuration:**
  - Defines `ENOATTR` as `ENODATA` if absent.
  - Provides `static` stubs for `setxattr/lsetxattr/fsetxattr`, `get*`, `list*` families.
  - All stubs return `-1` and set `errno = ENOTSUP`.
- **Dependencies:** `errno.h`; requires size types (`size_t`, `ssize_t`) from includer context.
- **Integration role:** Enables compile-time compatibility while preserving runtime “not supported” semantics.
- **Risks:** `static` function definitions in header rely on inclusion discipline; behavior is silent at compile time but fails at runtime (expected but easy to misread as functional support).
- **Study notes:** Distinguish “API available” from “feature available”; this header provides only ABI/build continuity.

## [sources/base-system/tar/lib/mkdtempat.c](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/mkdtempat.c)
- **Purpose:** Implements `mkdtempat`, an `openat`-style temporary directory creator relative to a directory fd.
- **Important symbols/configuration:**
  - `try_dir()` callback invokes `mkdirat(dirfd, tmpl, 0700)`.
  - `mkdtempat()` delegates uniqueness generation to `try_tempname_len(..., 6)`.
- **Dependencies:** `tempname.h` (name generation), `mkdirat`/`sys/stat.h`.
- **Integration role:** Supplies fd-relative temp-dir creation for safer relative operations in tar workflows.
- **Risks:** Caller must provide mutable template ending in `XXXXXX`; misuse yields failure paths that look like generic tempname errors.
- **Study notes:** Security posture matches classic `mkdtemp` (mode 700 + atomic create loop), but scoped to `dirfd`.

## [sources/base-system/tar/lib/mkdtempat.h](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/mkdtempat.h)
- **Purpose:** Public prototype for `mkdtempat`.
- **Important symbols/configuration:** `char *mkdtempat (int, char *);`
- **Dependencies:** None in-header; relies on caller including needed system types if required.
- **Integration role:** Lightweight API surface used by tar lib callers.
- **Risks:** Minimal type information/documentation in header; semantics must be inferred from implementation/comments.
- **Study notes:** Keep usage aligned with `mkdtemp` contract (mutable template, returns same pointer on success).

## [sources/base-system/tar/lib/wordsplit.c](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/wordsplit.c)
- **Purpose:** Full shell-like word splitting engine adapted for GNU tar, including quoting, variable/command expansion, globbing, incremental mode.
- **Important symbols/configuration:**
  - Core lifecycle: `wordsplit_init` → `wordsplit_process_list` → `wordsplit_finish`.
  - Internal AST/list: `struct wordsplit_node` with flags `_WSNF_*` (`_WORD`, `_QUOTE`, `_NOEXPAND`, `_JOIN`, `_DELIM`, etc.).
  - Expansion pipeline via `exptab[]`: trimming, cmd expansion, coalesce, tilde, var expansion, quote removal, path expansion.
  - Key expansion handlers: `expvar`, `expcmd`; tokenizer: `scan_word`; memory growth: `alloc_space`.
  - Error plumbing: `ws_errno` + `WRDSE_*`, `_wsplt_nomem`, `wordsplit_perror`.
- **Dependencies:** libc (`glob`, `getpwnam`, `getpwuid`, `unistd`), gnulib helpers (`ialloc`, `c-ctype`, `stdckdint`, `attribute`, NLS/gettext).
- **Integration role:** Shared parser utility for tar features that need controlled shell-like tokenization/expansion without invoking a shell directly.
- **Risks:**
  - High complexity and many flag interactions (`WRDSF_*`, `WRDSO_*`) make behavior easy to misconfigure.
  - Recursive sub-splitting (`_wsplt_subsplit`) can amplify edge-case bugs.
  - Uses static buffer in `wsnode_flagstr` (not thread-safe for concurrent debug formatting).
  - Resource ownership paths are subtle (especially env/usererr/REUSE/incremental modes).
- **Study notes:** Best read by tracing one path through `scan_word` and `exptab`; then map each feature flag to its exact phase trigger.

## [sources/base-system/tar/lib/wordsplit.h](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/wordsplit.h)
- **Purpose:** Public API and configuration contract for the wordsplit engine.
- **Important symbols/configuration:**
  - `struct wordsplit` defines all input/output fields and callbacks (`ws_getvar`, `ws_command`, error/debug hooks).
  - Extensive flags: `WRDSF_*` (behavior toggles) and `WRDSO_*` (options like `MAXWORDS`, glob policy, escape handling).
  - Error code namespace `WRDSE_*`; exported APIs `wordsplit`, `wordsplit_free`, `wordsplit_strerror`, plus extras under `_WORDSPLIT_EXTRAS`.
- **Dependencies:** `idx.h`, `<stddef.h>`, optional extra APIs needing `bool` in extras declarations.
- **Integration role:** Primary interface consumers configure before invoking parser.
- **Risks:** Mis-set flags can silently alter semantics; some fields are internal and should not be user-touched despite being public struct members.
- **Study notes:** Treat comments as normative spec; align callbacks’ allocation/error conventions exactly (malloc-allocated return buffers).

## [sources/base-system/tar/lib/xattr-at.c](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/xattr-at.c)
- **Purpose:** Implements fd-relative xattr helpers (`*xattrat`) by macro-generating wrappers around standard xattr calls.
- **Important symbols/configuration:**
  - Compiled only under `#ifdef HAVE_XATTRS`.
  - Repeated macro blocks set `AT_FUNC_NAME`, `AT_FUNC_F1`, result/signature fragments, then include `at-func.c`.
  - Generates `setxattrat`, `lsetxattrat`, `getxattrat`, `lgetxattrat`, `listxattrat`, `llistxattrat`.
- **Dependencies:** `openat.h`, `openat-priv.h`, `at-func.c` template, xattr API availability, cwd/save helpers.
- **Integration role:** Portability layer so tar code can do relative xattr operations without manual path cwd juggling at call sites.
- **Risks:** Macro-template approach is concise but opaque; debugging requires understanding `at-func.c` expansion and preprocessor context.
- **Study notes:** When behavior diverges, inspect preprocessed output for one generated function first.

## [sources/base-system/tar/lib/xattr-at.h](/home/sansha/Github/learn_archlinux/sources/base-system/tar/lib/xattr-at.h)
- **Purpose:** Declares fd-relative xattr API wrappers and header-selection portability logic.
- **Important symbols/configuration:**
  - Includes `<sys/xattr.h>` or `<attr/xattr.h>` based on `HAVE_SYS_XATTR_H` / `HAVE_ATTR_XATTR_H`.
  - Defines `ENOATTR` fallback to `ENODATA`.
  - Prototypes for `setxattrat/lsetxattrat/getxattrat/lgetxattrat/listxattrat/llistxattrat`.
- **Dependencies:** system xattr headers and `sys/types.h`.
- **Integration role:** Stable interface boundary for callers independent of platform header layout.
- **Risks:** If configure checks are wrong, include path mismatch can break compile or select incompatible API variants.
- **Study notes:** Pair this with `Makefile.am` xattr header fallback and `HAVE_XATTRS` compile guards to understand full portability matrix.

