# Research: sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/static-prototypes

Source group: `group-001539-d63840210f95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/copyright`

- **Purpose:** Rewrites the file header text in `tdb.c` to describe a standalone trivial DB library and updates copyright attributions/year ranges.
- **Important symbols/config:** No code symbols changed; comment/legal metadata only.
- **Dependencies:** None at compile/link level.
- **Integration role:** Establishes provenance/licensing context for the vendored standalone TDB copy used by `ext2fs`.
- **Risks:** Legal/documentation drift if this attribution does not exactly match the imported upstream snapshot.
- **Study notes:** Verify against the exact upstream commit/version used for import to confirm attribution and license block consistency.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/ext2tdb-rename`

- **Purpose:** Namespaces TDB public API via macros (`tdb_*` -> `ext2fs_tdb_*`) in `tdb.h`.
- **Important symbols/config:** Large macro map for open/fetch/store/lock/transaction/traverse/etc.; affects nearly all public entry points.
- **Dependencies:** Requires all users to include this patched header; assumes matching renamed definitions in compiled objects.
- **Integration role:** Prevents symbol collisions with system/libtdb when e2fsprogs ships an embedded TDB.
- **Risks:** Macro renaming can complicate debugging and stack traces; partial rename coverage could leave collision gaps.
- **Study notes:** Check final exported symbol table (`nm`) for only `ext2fs_tdb_*` API names.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/replace-includes`

- **Purpose:** Removes Samba portability wrappers and replaces them with direct libc/sys includes for standalone build.
- **Important symbols/config:** `CONFIG_STAND_ALONE` block defines `HAVE_*`; `_XOPEN_SOURCE 500`; fallbacks for `MAP_FILE`, `MAP_FAILED`; local `rep_strdup`; `PRINTF_ATTRIBUTE`; `typedef int bool`.
- **Dependencies:** Platform headers (`unistd.h`, `sys/mman.h`, `sys/select.h`, etc.) and compiler feature macros.
- **Integration role:** Decouples `tdb.c` from Samba’s `replace.h`/`system/*` layers so e2fsprogs can build TDB independently.
- **Risks:** `rep_strdup` shows a likely bug (`length` used before initialization); feature-test macro changes can alter libc prototypes/behavior globally; custom `bool` typedef may conflict in some build contexts.
- **Study notes:** Prioritize validating/fixing `rep_strdup`; review whether `_XOPEN_SOURCE` placement affects other translation units.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/series`

- **Purpose:** Declares patch application order: `copyright` -> `replace-includes` -> `static-prototypes` -> `static-functions` -> `tdbtool-includes` -> `ext2tdb-rename`.
- **Important symbols/config:** Patch stack sequencing only.
- **Dependencies:** Later patches assume earlier textual/context changes.
- **Integration role:** Canonical quilt ordering for reproducible patch application in packaging/build.
- **Risks:** Reordering can cause patch failures or semantic mismatches.
- **Study notes:** Keep sequence synchronized with actual patch content after any rebases.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/static-functions`

- **Purpose:** Marks `tdb_rec_free_read` definition as `static`.
- **Important symbols/config:** `tdb_rec_free_read` linkage changed from external to internal TU scope.
- **Dependencies:** Must match prototype linkage in `static-prototypes` patch.
- **Integration role:** Reduces unnecessary exported/internal symbol visibility.
- **Risks:** Breaks any external reference (if one existed), though file-local design suggests none intended.
- **Study notes:** Confirm no cross-object references rely on this symbol.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/static-prototypes`

- **Purpose:** Converts many internal forward declarations in `tdb.c` to `static`.
- **Important symbols/config:** Internal ops like lock/unlock, alloc/free, parse, expand, mmap helpers, and hash lookup are all changed to internal linkage.
- **Dependencies:** Assumes single-translation-unit implementation of these helpers.
- **Integration role:** Tightens encapsulation and avoids leaking internal helper symbols into library symbol space.
- **Risks:** If any helper is actually shared across C files, build/link will fail; duplicate declarations remain (e.g., `tdb_ofs_read/write`) and may trigger stricter warning policies.
- **Study notes:** Check compile logs under `-Wredundant-decls`/`-Wmissing-prototypes` and inspect for any remaining non-static internal helpers.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/patches/tdbtool-includes`

- **Purpose:** Replaces Samba portability headers in `tdbtool.c` with direct standard/POSIX includes.
- **Important symbols/config:** Adds headers for errno/stdio/stdlib/fcntl/unistd/string/time/mman/stat/time/ctype/signal/stdarg; includes `fcntl.h` twice.
- **Dependencies:** Relies on host POSIX/libc header availability.
- **Integration role:** Makes the standalone `tdbtool` utility buildable without Samba `replace.h` layer.
- **Risks:** Behavior differences from removed Samba wrappers (locale/time/filesystem abstractions); duplicate include is harmless but indicates low patch hygiene.
- **Study notes:** Validate that locale/time behavior expected by original tool is still preserved without `system/locale.h` wrappers.

