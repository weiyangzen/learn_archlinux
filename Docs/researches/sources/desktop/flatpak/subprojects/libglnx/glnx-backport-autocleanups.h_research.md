# Research: sources/desktop/flatpak/subprojects/libglnx/glnx-backport-autocleanups.h

Source group: `group-009713-9076328bb756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/subprojects/libglnx/.gitignore`
- **Purpose:** Ignore generated build artifacts and editor/temporary files for libglnx’s in-tree/submodule workflow.
- **Important symbols/configuration:** Ignores `Makefile-libglnx.am.inc`, `libglnx-config.h`, autotools outputs (`.deps`, `.libs`, `*.o`, `*.la`, etc.).
- **Dependencies:** Coupled to autotools/meson-generated file names.
- **Integration role:** Keeps VCS clean when libglnx is built standalone or as a Flatpak subproject.
- **Risks:** Stale ignore patterns can miss new generated files or hide unexpected outputs.
- **Study notes:** `Makefile-libglnx.am.inc` note signals historical automake workaround behavior.

## `sources/desktop/flatpak/subprojects/libglnx/.gitlab-ci.yml`
- **Purpose:** CI pipeline for build/test and license compliance.
- **Important symbols/configuration:** Fedora 30 image; Meson + Ninja build; test run twice; `meson dist` then “use as subproject” integration test; `reuse lint` job.
- **Dependencies:** `gcc`, `meson`, `ninja`, GLib/GIO pkg-config deps, `xz`, REUSE container.
- **Integration role:** Verifies both direct library build and consumer subproject embedding path.
- **Risks:** Pinned old base image (Fedora 30) may age out; environment drift vs modern toolchains.
- **Study notes:** Double `meson test` suggests prior flakiness/regression guard.

## `sources/desktop/flatpak/subprojects/libglnx/COPYING`
- **Purpose:** Licensing pointer file (REUSE model).
- **Important symbols/configuration:** Defers to per-file SPDX headers and `LICENSES/*.txt`.
- **Dependencies:** REUSE tooling conventions.
- **Integration role:** Minimal legal entrypoint compatible with automated license checks.
- **Risks:** If file-level SPDX tags are wrong/missing, this file alone does not protect correctness.
- **Study notes:** Treat as policy pointer, not full license text.

## `sources/desktop/flatpak/subprojects/libglnx/Makefile-libglnx.am`
- **Purpose:** Autotools build definition (parallel to Meson).
- **Important symbols/configuration:** `libglnx_la_SOURCES`, `libglnx-config.h` generation, export-symbol regex `^glnx_`, test binaries list.
- **Dependencies:** Automake/libtool, GLib/GIO CFLAGS/LIBS injected by parent build.
- **Integration role:** Enables inclusion in autotools-based parent projects and standalone test builds.
- **Risks:** Meson/autotools source list drift can create feature skew.
- **Study notes:** Useful map of core modules and tests by capability (`xattrs`, `fdio`, `errors`, etc.).

## `sources/desktop/flatpak/subprojects/libglnx/README.md`
- **Purpose:** Project intent, feature overview, and integration instructions.
- **Important symbols/configuration:** Submodule/subtree setup; Meson `subproject('libglnx').get_variable('libglnx_dep')`.
- **Dependencies:** GLib + Linux focus; consumers like Flatpak/ostree/NetworkManager.
- **Integration role:** Defines expected consumption model as vendored code.
- **Risks:** Could lag behind current APIs (not guaranteed to document newest additions like `glnx_chase*` details).
- **Study notes:** Emphasizes fd-relative APIs and compatibility/backport rationale.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backport-autocleanups.h`
- **Purpose:** Backport GLib auto-cleanup registrations for older GLib versions.
- **Important symbols/configuration:** Many `G_DEFINE_AUTOPTR_CLEANUP_FUNC` mappings; version gates `!GLIB_CHECK_VERSION(...)`.
- **Dependencies:** `glnx-backport-autoptr.h`, GLib/GIO type universe.
- **Integration role:** Lets downstream code use `g_autoptr`, `g_auto`, `g_autofree` uniformly.
- **Risks:** Type coverage gaps for newer types; subtle ABI/behavior differences across GLib versions.
- **Study notes:** Check version guards first when debugging cleanup macro availability.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backport-autoptr.h`
- **Purpose:** Provides cleanup macro infrastructure and `g_steal_pointer` for old GLib.
- **Important symbols/configuration:** Macro definitions for `G_DEFINE_*_CLEANUP_FUNC`, `g_autoptr`, `g_auto`, inline `(g_steal_pointer)`.
- **Dependencies:** GCC/clang `cleanup` attribute behavior; GLib base headers.
- **Integration role:** Foundational compatibility layer used by most other headers.
- **Risks:** Macro-heavy code can produce hard-to-read compile errors; compiler compatibility assumptions.
- **Study notes:** Includes type-safety wrapper macro around `g_steal_pointer`.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backport-testutils.c`
- **Purpose:** Runtime backports for missing GLib test helpers.
- **Important symbols/configuration:** `_glnx_assertion_message_cmpstrv`, `_glnx_test_message_safe`, `_glnx_test_fail_printf`, `_glnx_test_disable_crash_reporting`.
- **Dependencies:** GLib test API, Linux `prctl`, `setrlimit`.
- **Integration role:** Stabilizes test semantics/diagnostics across GLib versions.
- **Risks:** Version-conditional behavior differences can hide portability bugs.
- **Study notes:** Newline-safe message splitting addresses old GLib stdout corruption edge case.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backport-testutils.h`
- **Purpose:** Macro/decl backports for GLib assertions and test APIs.
- **Important symbols/configuration:** `g_assert_*`, `g_assert_cmpmem`, `g_assert_cmpstrv`, `g_test_*_printf` aliases under version guards.
- **Dependencies:** GLib feature-version detection and `glnx-backports.h`.
- **Integration role:** Single include to normalize test code across old/new GLib.
- **Risks:** Macro replacements are “close enough” in places, not always exact behavior.
- **Study notes:** Useful compatibility matrix by GLib version in comments.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backports.c`
- **Purpose:** Function backports/polyfills for newer GLib/file-descriptor APIs.
- **Important symbols/configuration:** `glnx_strv_contains`, `glnx_set_object`, `_glnx_close`, `_glnx_closefrom`, `_glnx_fdwalk_set_cloexec`, async-signal-safe fd walking.
- **Dependencies:** libc/syscalls (`close_range`, `fcntl`, `/proc/self/fd`, platform-specific codepaths), `glnx-missing.h`.
- **Integration role:** Critical runtime portability for process-spawn/fd hygiene and utility APIs.
- **Risks:** Complex per-OS branches; async-signal-safety constraints; fallback loops can be slow.
- **Study notes:** Read together with `glnx-backports.h` to see which symbol names are redefined for callers.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-backports.h`
- **Purpose:** Public compatibility shim layer mapping missing GLib APIs/constants.
- **Important symbols/configuration:** `g_clear_pointer`, `_glnx_close`, `g_strv_contains`, `g_set_object`, `g_memdup2`, `g_steal_fd`, `g_closefrom`, enum default flag macros.
- **Dependencies:** GLib version macros and implementations in `glnx-backports.c`.
- **Integration role:** Compile-time API normalization used by nearly all libglnx modules.
- **Risks:** Name remapping can mask true platform/library capabilities during debugging.
- **Study notes:** Header defines behavior contract; `.c` provides fallback bodies only when needed.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-chase.c`
- **Purpose:** Secure-ish path resolution helper around `openat2/open_tree/openat` with policy flags.
- **Important symbols/configuration:** `glnx_chaseat`, `glnx_chase_and_statxat`, `GLNX_CHASE_*` handling, manual segment walker, `GLNX_CHASE_MAX`, statx-based inode/mount checks.
- **Dependencies:** Linux syscalls/features (`openat2`, `open_tree`, `statx`, `fstatfs`, autofs magic), error/fd helpers.
- **Integration role:** High-value primitive for controlled path traversal in security-sensitive file operations.
- **Risks:** Complex logic with fallback paths; race windows still possible; Linux-specific assumptions; debug flags are internal/test-oriented.
- **Study notes:** Manual resolver enforces `RESOLVE_*` semantics when kernel support is absent/blocked.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-chase.h`
- **Purpose:** Public API/flags for chase path resolution.
- **Important symbols/configuration:** `GlnxChaseFlags` enum, `GLNX_CHASE_MAX`, prototypes for `glnx_chaseat` and `glnx_chase_and_statxat`.
- **Dependencies:** `glib.h` plus `struct glnx_statx` visibility via other includes.
- **Integration role:** Consumer-facing contract for path policy selection.
- **Risks:** Flag combinations can be subtle (mutually exclusive `MUST_BE_*` enforced at runtime).
- **Study notes:** Read this before `glnx-chase.c` to understand intended semantics.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-console.c`
- **Purpose:** TTY-aware progress/text output helper with minimal redraw behavior.
- **Important symbols/configuration:** `glnx_console_lock/unlock`, `glnx_console_progress_*`, SIGWINCH caching, max update rates.
- **Dependencies:** stdio, ioctl `TIOCGWINSZ`, GLib timing/once init.
- **Integration role:** Shared UX layer for CLI progress in libglnx consumers.
- **Risks:** Global static `locked` state is process-global and non-reentrant/thread-sensitive.
- **Study notes:** Non-TTY mode intentionally degrades to line-based logs.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-console.h`
- **Purpose:** Public console/progress API and cleanup support.
- **Important symbols/configuration:** `GLnxConsoleRef`, lock/text/progress APIs, `glnx_console_ref_cleanup`.
- **Dependencies:** Autocleanup macros.
- **Integration role:** Exposes scoped lock/unlock lifecycle to callers.
- **Risks:** Callers must honor lock discipline; misuse trips runtime assertions.
- **Study notes:** Autocleanup helps avoid leaving terminal in partially-updated state.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-dirfd.c`
- **Purpose:** fd-relative directory operations, iterators, and temp-dir lifecycle utilities.
- **Important symbols/configuration:** `glnx_opendirat*`, `GLnxDirFdIterator` methods, `glnx_mkdtempat`, `GLnxTmpDir` cleanup/delete/unset.
- **Dependencies:** POSIX dir APIs (`openat`, `fdopendir`, `readdir`, `mkdirat`), shutil removal helper.
- **Integration role:** Core filesystem traversal/building block for other modules (`shutil`, `fdio`).
- **Risks:** Documented TOCTTOU in temp dir creation/open sequence; caller must manage parent fd lifetime.
- **Study notes:** Iterator skips `.` and `..`; `ensure_dtype` pays extra `fstatat` cost when needed.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-dirfd.h`
- **Purpose:** Public declarations for fd-relative directory and temp-dir helpers.
- **Important symbols/configuration:** `glnx_dirfd_canonicalize`, iterator struct/API, inline `glnx_ensure_dir`, `GLnxTmpDir`.
- **Dependencies:** GLib + POSIX headers + error helpers.
- **Integration role:** Stable facade for directory-centric operations in consumers.
- **Risks:** Public struct layout implies ABI sensitivity.
- **Study notes:** `-1` is normalized to `AT_FDCWD`, a recurring libglnx convention.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-errors.c`
- **Purpose:** Error construction/prefixing helpers around `GError`.
- **Important symbols/configuration:** `glnx_throw`, `glnx_prefix_error`, `glnx_throw_errno_prefix`, internal VA helpers.
- **Dependencies:** GLib error APIs and `errno`.
- **Integration role:** Standardized, terse error-path style used across the codebase.
- **Risks:** If callers pass non-NULL pre-set `GError*` incorrectly, behavior follows GLib conventions (must be respected).
- **Study notes:** Functions intentionally return `FALSE` for one-line `return` patterns.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-errors.h`
- **Purpose:** Public error helper API and convenience macros.
- **Important symbols/configuration:** `glnx_fd_throw*`, `glnx_null_throw*`, `GLNX_AUTO_PREFIX_ERROR`, inline `glnx_throw_errno`.
- **Dependencies:** GLib, variadic macros, cleanup infrastructure.
- **Integration role:** Central error idiom library-wide.
- **Risks:** Macro-based return helpers can obscure control flow if overused.
- **Study notes:** `GLNX_AUTO_PREFIX_ERROR` is useful for scoped contextual error stacking.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-fdio.c`
- **Purpose:** File-descriptor I/O primitives: temp files, atomic replace/copy/link, read helpers, reopen, rename fallbacks.
- **Important symbols/configuration:** `GLnxTmpfile` lifecycle, `glnx_link_tmpfile_at`, `glnx_file_copy_at`, `glnx_file_replace_contents_*`, `glnx_regfile_copy_bytes`, `glnx_fd_reopen`, `glnx_renameat2_*`.
- **Dependencies:** Linux/POSIX syscalls (`renameat2`, `copy_file_range`, `sendfile`, `ioctl(FICLONE)`, `O_TMPFILE`), xattr module.
- **Integration role:** High-traffic utility layer for robust filesystem writes/copies in consumers.
- **Risks:** Fallback paths can be non-atomic/racy on older kernels; relies on `/proc/self/fd` in several flows.
- **Study notes:** Distinguishes linkable tmpfiles vs truly anonymous temp storage.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-fdio.h`
- **Purpose:** Public declarations and inline wrappers for fd/file operations.
- **Important symbols/configuration:** replace/copy flags enums, `glnx_try_fallocate`, stat wrappers, `glnx_statx` wrapper, temp file APIs.
- **Dependencies:** `glnx-missing.h` for syscall defs, GLib types.
- **Integration role:** Main header consumed by clients doing low-level file manipulation.
- **Risks:** Some inline wrappers preserve/set `errno` semantics that callers must understand.
- **Study notes:** Wrapper API is fd-relative and EINTR-resilient by design.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-local-alloc.c`
- **Purpose:** Documentation-only translation unit for local allocation cleanup macros.
- **Important symbols/configuration:** GTK-doc `SECTION:glnxlocalalloc`.
- **Dependencies:** Header definitions in `glnx-local-alloc.h`.
- **Integration role:** Provides generated docs context; no runtime logic.
- **Risks:** None operational; stale docs possible.
- **Study notes:** Explains rationale and patterns for cleanup-attribute usage.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-local-alloc.h`
- **Purpose:** Cleanup attribute helpers for objects and file descriptors.
- **Important symbols/configuration:** `glnx_unref_object`, `glnx_close_fd`, `glnx_autofd`, `glnx_fd_close` (deprecated alias).
- **Dependencies:** GLib object model and backported `g_steal_fd`.
- **Integration role:** Core ergonomic/safety layer to reduce resource leaks.
- **Risks:** GCC cleanup attribute is compiler-specific extension.
- **Study notes:** `glnx_close_fd` asserts on `EBADF`, turning fd misuse into hard failures.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-lockfile.c`
- **Purpose:** Lock-file acquire/release wrapper using OFD locks when available, flock fallback otherwise.
- **Important symbols/configuration:** `glnx_make_lock_file`, `glnx_release_lock_file`, operation flags (`LOCK_EX/LOCK_SH/LOCK_NB`).
- **Dependencies:** `fcntl` OFD lock support (`F_OFD_SETLK`), `flock`, fd wrappers.
- **Integration role:** Interprocess coordination primitive for callers requiring lock files.
- **Risks:** NFS semantics differ; fallback behavior platform-dependent; unlink-on-release strategy must match caller expectations.
- **Study notes:** Rechecks `st_nlink` after lock acquisition to avoid stale-unlinked lockfile race.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-lockfile.h`
- **Purpose:** Public lock file struct/API.
- **Important symbols/configuration:** `GLnxLockFile` fields and cleanup registration.
- **Dependencies:** Backport autoptr infrastructure and GLib types.
- **Integration role:** Exposes lock lifecycle state to users.
- **Risks:** Public struct means ABI/layout coupling.
- **Study notes:** Caller allocates struct; cleanup macro simplifies release.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-macros.h`
- **Purpose:** Misc C helper macros (retry, string concat on stack, set-membership, hash-table iteration helpers).
- **Important symbols/configuration:** `TEMP_FAILURE_RETRY`, `glnx_strjoina`, `G_IN_SET` fallback, `GLNX_HASH_TABLE_FOREACH*`.
- **Dependencies:** GNU C extensions (`alloca`, statement expressions), GLib containers/macros.
- **Integration role:** Utility substrate used across modules for concise low-level code.
- **Risks:** Heavy macro metaprogramming can hurt readability and portability.
- **Study notes:** `G_IN_SET` implementation copied from systemd and capped by case-macro arity.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-missing-syscall.h`
- **Purpose:** Provides missing syscall/function declarations and constants across architectures/libc versions.
- **Important symbols/configuration:** inline fallbacks for `renameat2`, `memfd_create`, `copy_file_range`, `close_range`, `statx`, `open_tree`, `openat2`; `struct glnx_statx`.
- **Dependencies:** Arch-specific syscall numbers, `syscall()` ABI.
- **Integration role:** Enables modern kernel features without requiring latest libc headers.
- **Risks:** Arch mapping drift or wrong syscall numbers can cause hard runtime failures.
- **Study notes:** Also defines fallback constants (`RESOLVE_*`, `OPEN_TREE_*`) used by chase/fdio code.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-missing.h`
- **Purpose:** Umbrella for missing Linux constants and inclusion of syscall fallback header.
- **Important symbols/configuration:** `O_TMPFILE` derivation, `RENAME_*`, seal constants, close_range flags.
- **Dependencies:** Linux kernel/libc constants and `glnx-missing-syscall.h`.
- **Integration role:** Common include for modules needing modern Linux flags/features.
- **Risks:** Macro redefinitions can conflict with system headers if assumptions break.
- **Study notes:** Designed to keep source portable across old userspace against newer kernels.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-shutil.c`
- **Purpose:** Python-shutil-like recursive remove and mkdir -p equivalents for fd-relative paths.
- **Important symbols/configuration:** `glnx_shutil_rm_rf_at`, `glnx_shutil_mkdir_p_at`, `glnx_shutil_mkdir_p_at_open`.
- **Dependencies:** Dir iterator APIs, unlink/stat/mkdir syscalls, error wrappers.
- **Integration role:** Higher-level filesystem operations used by tmpdir cleanup and callers.
- **Risks:** Recursive deletion must trust traversal semantics; open+unlink races still possible in hostile dirs.
- **Study notes:** Handles `ENOENT` as non-failure to match rm -f style semantics.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-shutil.h`
- **Purpose:** Public declarations for recursive remove and mkdir helpers.
- **Important symbols/configuration:** Prototypes for `rm_rf_at`, `mkdir_p_at`, `mkdir_p_at_open`.
- **Dependencies:** `glnx-dirfd.h`.
- **Integration role:** Consumer-visible convenience layer above lower-level fd helpers.
- **Risks:** Semantics depend on underlying dirfd correctness.
- **Study notes:** Pair with `glnx-dirfd` for complete directory management patterns.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-xattrs.c`
- **Purpose:** Read/set extended attributes on files/fd-relative paths with canonical ordering.
- **Important symbols/configuration:** `glnx_fd_get_all_xattrs`, `glnx_dfd_name_get_all_xattrs`, set counterparts, single-attr get/set helpers.
- **Dependencies:** `llistxattr/lgetxattr/lsetxattr/f*xattr`, GVariant/GBytes, `/proc/self/fd` workaround.
- **Integration role:** Used by file copy/replace code to preserve metadata.
- **Risks:** Relies on `/proc/self/fd` for some fd-relative operations; xattr support varies by FS.
- **Study notes:** Canonical sorting makes xattr snapshots deterministic for comparisons/serialization.

## `sources/desktop/flatpak/subprojects/libglnx/glnx-xattrs.h`
- **Purpose:** Public xattr API declarations.
- **Important symbols/configuration:** bulk get/set and per-attribute interfaces.
- **Dependencies:** GLib types and `sys/xattr.h`.
- **Integration role:** Metadata-preservation API surface for consumers and internal fdio flows.
- **Risks:** Caller must handle unsupported xattrs and permission constraints.
- **Study notes:** Bulk API uses `GVariant a(ayay)` representation.

## `sources/desktop/flatpak/subprojects/libglnx/libglnx.doap`
- **Purpose:** Project metadata (DOAP) for ecosystem indexing.
- **Important symbols/configuration:** project description, license URI, maintainer info, support forum.
- **Dependencies:** DOAP/RDF schema.
- **Integration role:** Non-code metadata for GNOME/project directories.
- **Risks:** Informational staleness (maintainer/forum changes).
- **Study notes:** Confirms intended positioning as GLib+Linux infrastructure copylib.

## `sources/desktop/flatpak/subprojects/libglnx/libglnx.h`
- **Purpose:** Umbrella public include aggregating libglnx modules.
- **Important symbols/configuration:** Includes macros, missing defs, backports, chase/lock/errors/dirfd/shutil/xattrs/console/fdio.
- **Dependencies:** All exported headers plus `gio/gio.h`.
- **Integration role:** Primary consumer entrypoint for integrating libglnx.
- **Risks:** Broad include surface can increase compile coupling.
- **Study notes:** Good starting include when exploring API breadth quickly.

## `sources/desktop/flatpak/subprojects/libglnx/libglnx.m4`
- **Purpose:** Autoconf macro for feature detection and compatibility options.
- **Important symbols/configuration:** checks for declarations/functions; `--disable-otmpfile`; `--enable-wrpseudo-compat`; defines `DISABLE_OTMPFILE` / `ENABLE_WRPSEUDO_COMPAT`.
- **Dependencies:** Autoconf toolchain and Linux headers.
- **Integration role:** Controls compile-time behavior in autotools builds.
- **Risks:** Option divergence from Meson options can create behavioral mismatch.
- **Study notes:** `wrpseudo-compat` intentionally suppresses certain syscall usage for pseudo environments.

## `sources/desktop/flatpak/subprojects/libglnx/meson.build`
- **Purpose:** Meson build definition for library and tests.
- **Important symbols/configuration:** project options (`gnu99`, warnings), compile probes for missing declarations/functions, generated `libglnx-config.h`, static library target, dependency export `libglnx_dep`, `subdir('tests')`.
- **Dependencies:** GLib/GIO deps and Meson compiler checks.
- **Integration role:** Main modern build path, including subproject consumption.
- **Risks:** Compile-probe assumptions may vary across cross-toolchains; must stay aligned with autotools macro behavior.
- **Study notes:** Library is static and `install: false`, reinforcing vendored-subproject usage.

## `sources/desktop/flatpak/subprojects/libglnx/meson_options.txt`
- **Purpose:** Declares Meson option for tests.
- **Important symbols/configuration:** boolean `tests`, default `true`.
- **Dependencies:** Meson options system.
- **Integration role:** Allows parent projects/CI to disable tests when embedding.
- **Risks:** If consumers disable tests routinely, regressions can slip.
- **Study notes:** Only one option here; build behavior otherwise fixed by `meson.build`.

